<p align="center">
  <img src="dist/paper-atlas.png" width="720" alt="Paper Atlas — Read the landscape. Find what matters. 读懂研究全景，找到值得精读的工作。">
</p>

<p align="center">
  <a href="#english">English</a> · <a href="#中文">中文</a><br>
  <a href="TECHNICAL_REPORT.md">Technical Report</a> · <a href="TECHNICAL_REPORT.zh-CN.md">中文技术报告</a>
</p>

## English

**Paper Atlas** helps you decide which papers to read in depth. Upload a batch of PDFs to see how related papers approach the same problem, where their methods differ, and which paper to read first. Each extracted contribution links to a page number and a quotation you can check in the original PDF.

The library starts empty and grows with each upload. PDFs and analyses stay on your computer. **The server sends extracted text to your configured model provider for analysis.** Choose a provider you trust with your documents. API charges are separate from a ChatGPT subscription.

Read the [technical report](TECHNICAL_REPORT.md) for details on quotation checks, paper grouping, test coverage and model usage.

### Explore your library

- **Overview** groups papers by shared mechanisms. Start with the representative paper, then compare the other papers’ differences and reading recommendations.
- **Innovation map** shows each group and its papers. Select a paper to inspect its research question, mechanism, claims, evidence and limitations.
- **Library & jobs** tracks uploads and analysis progress. Retry failed papers, search by topic or mechanism, and filter by category. Duplicate files are skipped using SHA-256.
- **Export** saves analyses and the overview as JSON or the filtered overview as SVG.

Use **English / 中文** in the sidebar to switch languages. Your browser remembers the setting. New uploads, retries and manual overview refreshes use the selected language. Switching alone makes no model calls and leaves existing results and original quotations unchanged.

### Quick start

Paper Atlas runs a local Python server. You need Python 3.9+, network access and a model that supports Chat Completions JSON mode (`response_format: {"type":"json_object"}`).

From the project directory, run these commands in a macOS or Linux terminal. Replace the two placeholders with your own values.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

export OPENAI_API_KEY='YOUR_API_KEY'
export OPENAI_MODEL='YOUR_MODEL_ID'
# Optional for an OpenAI-compatible provider
# export OPENAI_BASE_URL='https://your-provider.example/v1'
python server.py
```

Open [Paper Atlas](http://127.0.0.1:8765) and select **Upload PDFs**. Keep the terminal open while the server runs. The server reads environment variables directly. It does not load `.env` automatically. See [`.env.example`](.env.example) for available settings. Never commit API keys.

### How to interpret the results

The server extracts text page by page, splits it into segments and checks model quotations against the cited pages after normalizing whitespace. It checks the quotations again after synthesis. A mismatch fails the job. A matching quotation confirms the wording on the page. Scientific validity and originality still require your judgment.

After a batch finishes, the model compares all completed analyses. Each paper belongs to one primary group, even if it makes several contributions. A failed update preserves the previous overview. Group names and membership can change, and the cost of regrouping grows with the library.

### Limits and recovery

- **PDFs** must contain extractable text. Each file is limited to 30 MB, 500 pages and 500,000 extracted characters. Decrypt password-protected files first. Any page with fewer than 30 extracted characters can trigger an OCR request, including sparse covers and figure pages.
- **Extraction** uses `pypdf`. Multi-column reading order may vary. There is no built-in OCR, image or equation interpretation, or layout reconstruction.
- **Model inputs** are capped at 16,000 characters per text segment and 150,000 characters each for evidence synthesis and library grouping. Your provider may impose smaller limits.
- **Backups** should include the entire `data/` directory while the server is stopped. Restore it to the same location or set `PAPER_ATLAS_DATA` to an absolute path. JSON exports omit PDFs and cannot be imported. For older browser-only libraries, export your previous records and upload the original PDFs again.
- **Restarts** return interrupted jobs to the queue and may repeat paid calls. Retry failed jobs in **Library & jobs** or select **Refresh overview** to repeat the comparison.
- **Local use only.** The single-user server binds to `127.0.0.1` and has no account authentication. Keep the service and data directory private.

### Development

[`server.py`](server.py) handles the HTTP API, SQLite storage, queue, PDF extraction and model calls. [`dist/index.html`](dist/index.html) contains the browser interface. [`test_server.py`](test_server.py) uses temporary records and mocked model responses.

```sh
python -m unittest discover -v
```

To check a live integration, upload a text-based PDF, compare the cited passages with the original and upload a second batch to verify regrouping.

[OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart) · [Structured Outputs and JSON mode](https://developers.openai.com/api/docs/guides/structured-outputs)

---

## 中文

**Paper Atlas** 帮你从一批相关论文里挑出值得精读的工作。批量上传 PDF 后，你可以先看哪些论文用相似的方法解决同一个问题，再比较它们的关键差异，决定从哪篇读起。每项提取出的贡献都附有页码和原文摘录，方便回到 PDF 核对。

论文库初始为空，后续上传会追加到同一库中。PDF 和分析结果保存在本机。**分析时，服务端会将提取的论文文字发送给你配置的模型服务商。** 请根据文档的保密要求选择服务商。API 费用与 ChatGPT 订阅分开计算。

[技术报告](TECHNICAL_REPORT.zh-CN.md) 介绍了引文核查、论文分组、测试覆盖范围和模型调用次数的计算方法。

### 如何使用

- **相似创新概览** 按共同机制归组。先读每组的代表作，再根据其他论文的差异和推荐理由决定精读还是略读。
- **创新地图** 展示各组的共同机制和论文。点击论文即可查看研究问题、核心机制、作者声称的贡献、原文证据与局限。
- **论文库与任务** 显示上传和分析进度，支持重试失败任务、按主题或机制搜索、按类别筛选。系统通过 SHA-256 识别并跳过重复文件。
- **导出** 支持将分析结果和概览保存为 JSON，或将筛选后的概览保存为 SVG。

点击侧栏的 **English / 中文** 即可切换语言，浏览器会记住选择。新上传、重试分析和手动更新概览时会使用当前语言。单纯切换界面不会调用模型，也不会改写已有分析或翻译原文引文。

### 快速开始

Paper Atlas 需要启动本地 Python 服务。请准备 Python 3.9 或更高版本、网络连接，以及支持 Chat Completions JSON 模式（`response_format: {"type":"json_object"}`）的模型。

在 macOS 或 Linux 终端进入项目目录，将下面的密钥和模型名称替换为自己的配置后运行。

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

export OPENAI_API_KEY='YOUR_API_KEY'
export OPENAI_MODEL='YOUR_MODEL_ID'
# 使用兼容 OpenAI 接口的服务时，可按需设置以下地址
# export OPENAI_BASE_URL='https://your-provider.example/v1'
python server.py
```

打开 [Paper Atlas](http://127.0.0.1:8765)，点击 **批量上传 PDF**。使用期间请保持终端运行。服务直接读取环境变量，不会自动加载 `.env` 文件。可用设置见 [`.env.example`](.env.example)。请勿将密钥提交到 Git。

### 如何理解分析结果

服务会逐页提取文字并分段处理，统一空白字符后，将模型给出的引文与对应页的文字比对。整合分析结果后，系统会再次核对引文。引文不匹配时，任务会报错。匹配成功只能确认该页出现过这段文字，研究结论是否成立、贡献是否原创，仍需读者判断。

每批任务完成后，模型会重新比较全库已完成的分析。即使一篇论文有多项贡献，也只会归入一个主要分组。更新失败时会保留上一版概览。组名和成员可能随分析变化，重新分组的费用也会随论文库扩大而增加。

### 使用限制与数据恢复

- **PDF 要求** 每个文件最多 30 MB、500 页、50 万个可提取字符。请先解除密码保护。任何一页提取出的文字少于 30 个字符，都可能触发 OCR 提示，包括文字较少的封面和插图页。
- **文字提取** 使用 `pypdf`，多栏排版的阅读顺序可能有误。当前不内置 OCR，不解读图片或公式，也不还原版面。
- **模型输入** 每个文字片段最多 1.6 万字符，证据整合和全库分组各自最多 15 万字符。模型服务商可能有更低的上限。
- **备份与恢复** 请先停止服务，再备份整个 `data/` 目录。恢复时放回原路径，或通过 `PAPER_ATLAS_DATA` 指定绝对路径。JSON 导出不含 PDF，暂不支持重新导入。旧版纯浏览器用户请先导出原记录，再重新上传 PDF。
- **任务恢复** 重启后，中断的任务会重新排队，可能重复产生 API 费用。单篇失败可在 **论文库与任务** 中重试，分组失败可点击 **更新创新概览**。
- **仅限本机使用。** 单用户服务监听 `127.0.0.1`，没有账号认证。请勿将服务或数据目录公开到互联网。

### 开发与测试

[`server.py`](server.py) 负责 HTTP 接口、SQLite 存储、任务队列、PDF 解析和模型调用。[`dist/index.html`](dist/index.html) 包含浏览器界面。[`test_server.py`](test_server.py) 使用临时数据和模拟模型响应。

```sh
python -m unittest discover -v
```

如需验证真实模型，请先上传一篇文字版 PDF，逐条核对引文和原文，再上传第二批论文，检查分组是否更新。

[OpenAI API 快速入门](https://developers.openai.com/api/docs/quickstart) · [结构化输出与 JSON 模式](https://developers.openai.com/api/docs/guides/structured-outputs)

[English](#english) · [返回中文介绍](#中文)
