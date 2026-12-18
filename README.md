<p align="center">
  <img src="dist/paper-atlas.png" width="720" alt="Paper Atlas — Read the landscape. Find what matters. 读懂研究全景，找到值得精读的工作。">
</p>

上传 PDF → 自动阅读全文文字 → 提取带页码证据的创新点 → 与现有论文比较归组 → 生成创新地图和阅读概览。

**这是需要启动 Python 后台的本地应用，不再是双击即可独立分析的 HTML。** 请按下面步骤安装依赖、在终端设置模型密钥和模型名称，然后启动。首次使用论文库为空；以后批量上传会追加到同一数据库。不含示例论文，也无需手动填写创新点。


A local, single-user research library for continual PDF uploads, evidence-grounded contribution extraction, and mechanism-level comparisons. Use the sidebar to switch between Chinese and English. Your browser remembers the selection. New analyses, retries and overview refreshes use the selected language. Existing results and verbatim quotes stay unchanged when you switch. The library starts empty. No sample papers, private API keys, user data, or hosting identities are included in the release archive.

侧栏点击 **English / 中文** 即可切换，浏览器会记住选择。新上传和重试的论文按当前语言分析。切换本身不调用模型，也不会翻译已有结果。如需英文分组，可切换后点击 **Refresh overview**，这会调用模型重新生成概览。

## Run

Requires Python 3.9+ and network access to install `pypdf` and call your chosen model service.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Set environment variables **in your own terminal**, then start the server. `.env.example` documents names; `.env` is not automatically loaded.

```sh
export OPENAI_API_KEY='YOUR_API_KEY'
export OPENAI_MODEL='YOUR_MODEL_ID'
# Optional: an OpenAI-compatible endpoint that supports Chat Completions JSON mode.
# export OPENAI_BASE_URL='https://your-provider.example/v1'
python server.py
```

Open **http://127.0.0.1:8765**. Model selection is explicit: no hard-coded model or automatic paid fallback. Standard OpenAI and compatible Chat Completions endpoints must support `response_format: {type: "json_object"}`. Not every compatible provider/model supports it; an incompatible response produces a visible failure. Never commit keys. API usage is charged by your provider, separately from any ChatGPT subscription.

## Workflow

1. Select multiple PDFs. Each upload is saved under `data/pdfs/` and SHA-256 deduplicated against the existing library.
2. A background worker extracts text **from every page**, segments all extracted text with page provenance, and asks the configured model to identify contribution/mechanism/experiment/limitation evidence.
3. Evidence quotations are checked against the supplied page text (whitespace normalized). Invalid citations fail the job instead of becoming accepted analysis.
4. A synthesis call produces the research question, mechanism, author-claimed contributions, limitations and page-linked evidence. These evidence quotations are checked again against the PDF text.
5. When the queued batch completes, a model compares all completed paper analyses. It creates innovation families, shared mechanisms, paper-level differences, representative reading choices, and reasons for deep reading or skimming.
6. New uploads follow the same process and update the existing library. Model grouping must include every completed paper exactly once. A bad or failed update preserves the previous overview and shows an error.

There are no manual innovation/classification fields. Click “创新点与证据” to inspect the extracted evidence. Classification and recommendations are model interpretations; quote matching does **not** prove that a scientific conclusion or originality claim is correct. Grouping is paper-level based on its overall contributions; a paper is currently assigned to one primary group, even if it has multiple contributions.

## Storage and recovery

- PDFs, tasks and analyses persist in the server's `data/` directory, independent of browser storage. Uploads and queues survive restarts; interrupted analyses are queued again. Restarted analyses may repeat paid calls already made before interruption.
- Back up the entire `data/` directory **while the server is stopped**. JSON export includes analyses and overview, not PDF binaries. Restore by putting the complete backup at the same configured data path. JSON reimport is not currently implemented.
- Set `PAPER_ATLAS_DATA` to select another absolute data directory. Keep it private and out of Git.
- Failed paper jobs expose a retry button. An overview failure has a separate retry button. There are no automatic repeated paid retries.
- Existing standalone HTML browser-local data is not automatically migrated. Export your previous records before changing versions; reupload source PDFs to the new server for automatic analysis. This server never deletes browser IndexedDB or localStorage.

## Supported scope and limits

- Text-based PDFs only, up to 30 MB, 500 pages, and 500,000 extracted characters per file. Encrypted documents require an empty password or must be decrypted first.
- Pages with fewer than 30 extracted characters are rejected with an OCR request, to avoid silently analyzing incomplete documents. This can reject text-light cover/figure pages as well. No built-in OCR, image analysis, equation understanding, or layout reconstruction. Two-column extraction order depends on `pypdf`.
- Each text segment is at most 16,000 characters. Full evidence synthesis and full-library grouping each have a 150,000-character payload cap. Larger collections need a hierarchical clustering/index layer; this release stops explicitly instead of silently dropping papers or evidence. Provider context limits may be lower and surface as failures.
- Full regrouping occurs after each completed upload batch; costs grow with the size of the library. Group labels can change with new papers and model nondeterminism. This release does not promise persistent group IDs.
- Single-user **local service only**, bound to 127.0.0.1 with Host/Origin checks. It is not a multi-user authenticated web deployment. Do not expose it through a public proxy without adding authentication, authorization, quotas, and isolated storage.
- The server sends extracted paper text to your configured provider. It does not send the PDF binary. Use a provider appropriate for the documents you upload.

## Test

```sh
python -m unittest discover -v
```

Unit tests mock model responses and verify text coverage, quote grounding, grouping membership, upload deduplication, persistence, and restart behavior. They do not validate live model quality. To validate the real integration, configure an API key/model, upload a real text-based PDF, inspect extracted contributions and original-page evidence, then upload another batch and check the updated groups.

## Release validation in this environment

Python unit tests and frontend JavaScript syntax checks have passed. Installation of `pypdf` was blocked by the current execution environment's package/network access; a live model key/model was not configured. Actual generated-PDF text extraction and quote matching were verified using an existing local copy of pypdf. Paid model calls, browser interaction, and hosted deployment remain unverified. The source includes these implementations, not simulated successful model outputs.

## Structure

- `server.py`: local HTTP API, SQLite library, persistent task queue, PDF parsing, model calls, evidence and group validation.
- `dist/index.html`: dependency-free browser interface, batch upload, task progress, groups, map and SVG/JSON export.
- `test_server.py`: isolated unit tests; their temporary records never populate the library.
- `.env.example`: environment variable names only.

## Open-source preparation

The release ZIP intentionally excludes `.git/`, `.openai/`, `.venv/`, `data/`, caches and credentials. No repository has been published. A license has not been chosen yet; add the license you intend to grant before publishing. No paper PDFs are redistributed.

## API documentation references

- https://developers.openai.com/api/docs/quickstart
- https://developers.openai.com/api/docs/guides/structured-outputs (JSON formatting is not a substitute for evidence validation.)
