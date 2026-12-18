import json
import io
import types
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import server


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.saved_data = server.DATA
        server.DATA = Path(self.tmp.name)
        server.init_db()

    def tearDown(self):
        server.DATA = self.saved_data
        self.tmp.cleanup()

    def test_all_text_is_chunked_with_page_provenance(self):
        pages = [{'page': 1, 'text': 'a' * 33000}, {'page': 2, 'text': 'b' * 9000}]
        result = server.chunks(pages)
        self.assertEqual(''.join(p['text'] for ch in result for p in ch if p['page'] == 1), pages[0]['text'])
        self.assertEqual(''.join(p['text'] for ch in result for p in ch if p['page'] == 2), pages[1]['text'])
        self.assertTrue(all(sum(len(p['text']) for p in ch) <= 16000 for ch in result))

    def test_fabricated_quote_and_wrong_page_rejected(self):
        pages = [{'page': 1, 'text': 'We verify candidate failures with retrieved evidence.'}]
        server.verify_evidence([{'page': 1, 'quote': 'candidate failures with retrieved evidence'}], pages)
        for evidence in [[{'page': 2, 'quote': 'candidate failures with retrieved evidence'}],
                         [{'page': 1, 'quote': 'We outperform all competitors by 99 percent.'}], []]:
            with self.assertRaises(ValueError):
                server.verify_evidence(evidence, pages)

    def test_missing_and_duplicate_group_members_rejected(self):
        def group(members, representative='a'):
            return {'name': 'verification', 'common': 'verify hypotheses', 'overview': 'same idea',
                    'representative_reason': 'detailed evidence', 'representative': representative,
                    'members': [{'id': m, 'difference': 'p.1 verification', 'reason': 'inspect evidence', 'read': 'uncertain'} for m in members]}
        server.validate_groups({'groups': [group(['a', 'b'])]}, ['a', 'b'])
        for value in [{'groups': [group(['a'])]}, {'groups': [group(['a', 'a', 'b'])]},
                      {'groups': [group(['a', 'c'])]}, {'groups': [group(['a', 'b'], 'c')]}]:
            with self.assertRaises(ValueError):
                server.validate_groups(value, ['a', 'b'])

    def test_extraction_to_analysis_and_grouping_with_mock_model(self):
        # Test data only. No fixtures or example records are shipped in the user library.
        quote = 'We verify candidate failures with retrieved evidence.'
        with server.connect() as db:
            db.execute('INSERT INTO papers VALUES (?,?,?,?,?,?,?,?)', ('a', 'hash', 'paper.pdf', 'analyzing', '', '', None, 1))
        analysis = {'title': 'Test paper', 'category': 'Reliability', 'problem': 'Localize failure',
                    'mechanism': 'Evidence verification', 'contributions': [{'claim': 'verification', 'evidence': [{'page': 1, 'quote': quote}]}],
                    'limitations': 'Only supplied evidence', 'takeaway': 'Verifies hypotheses'}
        with patch.object(server, 'model_json', side_effect=[{'notes': [{'claim': 'verification', 'kind': 'contribution', 'page': 1, 'quote': quote}]}, analysis]) as model:
            result = server.analyze('a', [{'page': 1, 'text': quote}], language='en')
            self.assertEqual([call.args[2] for call in model.call_args_list], ['en', 'en'])
        self.assertEqual(result['coverage']['pages'], 1)
        server.update('a', status='ready', analysis=json.dumps(result))
        group = {'name': 'verification', 'common': 'verification', 'overview': 'limited evidence',
                 'representative_reason': 'only paper', 'representative': 'a',
                 'members': [{'id': 'a', 'difference': 'singleton p.1', 'read': 'uncertain', 'reason': 'needs evaluation'}]}
        with patch.object(server, 'model_json', return_value={'groups': [group]}) as model:
            server.rebuild_groups(language='en')
            self.assertEqual(model.call_args.args[2], 'en')
        self.assertEqual(server.state('overview')['paper_ids'], ['a'])
        previous = server.state('overview')
        with patch.object(server, 'model_json', return_value={'groups': []}):
            with self.assertRaises(ValueError):
                server.rebuild_groups()
        self.assertEqual(server.state('overview'), previous)

    def test_persistence_and_restart_recovery(self):
        with server.connect() as db:
            db.execute('INSERT INTO papers VALUES (?,?,?,?,?,?,?,?)', ('a', 'h', 'a.pdf', 'analyzing', '', '', None, 1))
        server.init_db()
        self.assertEqual(server.all_papers()[0]['status'], 'queued')

    def test_upload_deduplicates_without_network_socket(self):
        raw = b'%PDF-1.4 test binary'
        def upload(origin='http://127.0.0.1:8765', host='127.0.0.1:8765'):
            handler = server.Handler.__new__(server.Handler)
            handler.path = '/api/upload'
            handler.server = types.SimpleNamespace(server_port=8765)
            handler.headers = {'Host': host, 'Origin': origin,
                               'Content-Length': str(len(raw)), 'X-Paper-Name': 'paper.pdf'}
            handler.rfile = io.BytesIO(raw)
            output = []
            handler.reply = lambda status, body: output.append((status, body))
            handler.do_POST()
            return output[0]
        first = upload()
        second = upload()
        self.assertEqual(first[0], 202)
        self.assertFalse(first[1]['duplicate'])
        self.assertTrue(second[1]['duplicate'])
        self.assertEqual(first[1]['id'], second[1]['id'])
        self.assertEqual(len(server.all_papers()), 1)
        self.assertEqual(len(list((server.DATA / 'pdfs').glob('*.pdf'))), 1)
        self.assertEqual(upload(origin='https://untrusted.example')[0], 403)
        self.assertEqual(upload(host='untrusted.example:8765')[0], 403)

    def test_pdf_page_extraction_and_scanned_page_failure(self):
        def reader(raw):
            return types.SimpleNamespace(is_encrypted=False, pages=[
                types.SimpleNamespace(extract_text=lambda: 'This is the full textual content of the first paper page.'),
                types.SimpleNamespace(extract_text=lambda: 'This is the full textual content of the second paper page.')])
        with patch.dict('sys.modules', {'pypdf': types.SimpleNamespace(PdfReader=reader)}):
            pages = server.extract_pages(b'pdf')
            self.assertEqual([p['page'] for p in pages], [1, 2])
        def scanned(raw):
            return types.SimpleNamespace(is_encrypted=False, pages=[types.SimpleNamespace(extract_text=lambda: '')])
        with patch.dict('sys.modules', {'pypdf': types.SimpleNamespace(PdfReader=scanned)}):
            with self.assertRaisesRegex(ValueError, 'OCR'):
                server.extract_pages(b'pdf')

    def test_missing_configuration_does_not_call_api(self):
        with patch.dict('os.environ', {'OPENAI_API_KEY': '', 'OPENAI_MODEL': ''}), patch.object(server, 'urlopen') as network:
            with self.assertRaises(ValueError):
                server.model_json('task', {})
            network.assert_not_called()


if __name__ == '__main__':
    unittest.main()
