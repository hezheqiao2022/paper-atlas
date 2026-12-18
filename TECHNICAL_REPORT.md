# Paper Atlas Technical Report

[中文版](TECHNICAL_REPORT.zh-CN.md) · **Revision** `a0c0d8f` · **Evaluated** December 18, 2026

## Abstract

Paper Atlas helps researchers compare the methods used in related papers and decide which papers to read first. It extracts contributions claimed by the authors, links each claim to a quotation and page number, and groups papers by the mechanisms their methods share. Readers can check the source passages behind each claim. Eight automated tests passed, but the quality of the groups and reading recommendations remains unmeasured on real research collections.

## 1. System architecture

A browser interface handles batch uploads, search, progress tracking and the innovation map. A local Python server listens on the loopback interface and stores jobs and analyses in SQLite. A background worker processes one paper at a time. When the server restarts, it returns interrupted jobs to the queue.

The server stores PDFs locally and uses SHA-256 hashes to detect duplicate files. During analysis, it sends extracted text, selected passages and paper summaries to the configured language model provider. Researchers handling unpublished manuscripts should review the provider’s data policies before uploading them.

## 2. From PDF text to an innovation map

| Stage | Processing | Validation |
| --- | --- | --- |
| Text extraction | `pypdf` extracts text page by page. The server retains page numbers and divides the text into segments of up to 16,000 characters. | If any page yields fewer than 30 characters, processing stops and the interface prompts the user to run OCR. |
| Evidence extraction | The model selects passages about contributions, mechanisms, experiments and limitations. | The server looks for each quotation on the cited page within the current segment. |
| Paper synthesis | The model uses the checked passages to summarize the research question, method, contributions and limitations. | The server checks each contribution’s quotations again against the corresponding full pages. |
| Cross-paper comparison | The model compares research questions, supervision signals, information flow, objectives and inference procedures. It selects a representative paper for each group and recommends a reading order. | Each completed paper must appear exactly once, and each representative must belong to its group. If validation fails, the previous overview remains available. |

Both quotation checks normalize whitespace and require a contiguous text match. For example, if the model attributes a result from page 5 to page 4 and the passage is absent from page 4, the server rejects the analysis.

**A matching quotation establishes where the wording appears.** Whether the passage supports the model’s interpretation is a separate question. A model could quote a result accurately while overlooking experimental conditions that limit the finding to a particular dataset.

## 3. Validation and model usage

All eight tests passed with `python3 -m unittest discover -v`. They cover text segmentation and page tracking, a simulated analysis pipeline, fabricated and misattributed quotations, missing or duplicate group members, missing configuration, scanned pages, restart recovery and upload deduplication.

The tests use mocked model responses. They provide no estimate of contribution extraction accuracy, grouping consistency or time saved by readers.

For a successful batch, the system makes one model call per text segment, one synthesis call per paper and one comparison call for the entire library. For example, five new papers with three segments each require **21 calls** in the absence of retries.

| Operation | Calls |
| --- | ---: |
| Extract evidence from 5 × 3 segments | 15 |
| Synthesize 5 papers | 5 |
| Compare all completed analyses | 1 |
| **Total** | **21** |

The final call includes all completed analyses, even when a batch adds only one paper. Its input cost therefore grows with the library.

## 4. Limitations and next steps

The current design suits small collections of text-based PDFs. It can miss evidence in figures and equations, and sparse cover pages can trigger the OCR warning. Paper synthesis and library grouping each have a 150,000-character input limit. Assigning each paper to a single group can obscure contributions that span several research areas.

A useful first evaluation would ask two researchers to annotate the same papers independently. For each extracted claim, they would judge whether its quotation supports it. For each pair of papers, they would judge whether the methods share a core mechanism. The first task would yield the proportion of claims supported by their evidence. The second would allow measurement of pairwise precision and recall for grouping. These baselines would help assess whether incremental grouping can reduce costs while preserving quality.

---

[Project overview](README.md) · [Server](server.py) · [Browser interface](dist/index.html) · [Tests](test_server.py)
