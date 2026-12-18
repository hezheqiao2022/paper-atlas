<p align="center">
  <img src="dist/paper-atlas.png" width="720" alt="Paper Atlas — Read the landscape. Find what matters. 读懂研究全景，找到值得精读的工作。">
</p>

<p align="center">
  <img alt="Python 3.9+" src="https://img.shields.io/badge/Python-3.9%2B-087F80?style=flat-square">
  <img alt="Storage: SQLite" src="https://img.shields.io/badge/Storage-SQLite-155565?style=flat-square">
  <img alt="Export: JSON and SVG" src="https://img.shields.io/badge/Export-JSON%20%2B%20SVG-087F80?style=flat-square">
  <img alt="Languages: English and Chinese" src="https://img.shields.io/badge/Language-EN%20%2F%20ZH-155565?style=flat-square">
</p>

<p align="center">
  <a href="#english">English</a> · <a href="#visual-walkthrough">Demo</a> · <a href="#quick-start">Quick start</a> · <a href="#milestones">Milestones</a> · <a href="TECHNICAL_REPORT.pdf">Technical report (PDF)</a><br>
  <a href="#中文">中文</a> · <a href="#界面示意">界面示意</a> · <a href="#快速开始">快速开始</a> · <a href="#版本演进">版本演进</a> · <a href="TECHNICAL_REPORT.zh-CN.pdf">技术报告（PDF）</a>
</p>

## English

**Which paper should you read first?** Paper Atlas compares the methods in your PDF library, suggests a starting point for each group and shows the passages behind each paper’s claimed contributions.

| Research question | Where to look | What you can check |
| --- | --- | --- |
| Which papers use a similar approach? | **Innovation map** | Shared mechanisms and the papers in each group |
| What does each paper change? | **Overview** | Method differences, a representative paper and reasons to read or skim |
| Does the paper support this claim? | **Contributions & evidence** | The quoted passage, its page number and a link to the original PDF |

Start with an empty library and upload PDFs in batches. **Library & jobs** tracks progress, skips duplicate files by SHA-256 and lets you retry failures. Search by topic or mechanism, filter by category, then export the analysis as JSON or the filtered overview as SVG.

> [!IMPORTANT]
> PDFs and results stay on your computer. Analysis sends extracted text to your configured model provider. Check its data policy before uploading unpublished work. API usage is billed separately from a ChatGPT subscription.

Use **English / 中文** in the sidebar to switch languages. Your browser remembers the setting. New uploads, retries and manual overview refreshes use the selected language. Switching alone makes no model calls and leaves existing results and original quotations unchanged.

### Visual walkthrough

These mockups follow ten papers on hallucination detection from the library to a close comparison. The groupings and reading suggestions are illustrative. Select any image to view it at full size.

**01 · Paper library** — Scan each paper’s main contribution and see which PDF pages to check.

[![Ten papers on hallucination detection with research themes, contributions and source pages](docs/demo/01-paper-library.en.png)](docs/demo/01-paper-library.en.png)

**02 · Innovation map** — Explore five research themes. Lines connect papers in the same group without implying a timeline or dependency.

[![Five groups covering consistency, internal signals, evidence verification, supervised RAG detection and evaluation datasets](docs/demo/02-innovation-map.en.png)](docs/demo/02-innovation-map.en.png)

**03 · Comparing related methods** — See how SelfCheckGPT, Semantic Entropy and InterrogateLLM use different signals to detect inconsistency, then decide which paper to read first.

[![Side-by-side comparison of three methods, their limitations and a suggested reading order](docs/demo/03-similar-innovations.en.png)](docs/demo/03-similar-innovations.en.png)

### Papers in the demo

- SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models
- Detecting hallucinations in large language models using semantic entropy
- INSIDE: LLMs’ Internal States Retain the Power of Hallucination Detection
- LLM-Check: Investigating Detection of Hallucinations in Large Language Models
- Fine-grained Hallucination Detection and Editing for Language Models
- Knowledge-Centric Hallucination Detection
- RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models
- HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models
- LettuceDetect: A Hallucination Detection Framework for RAG Applications
- InterrogateLLM: Zero-Resource Hallucination Detection in LLM-Generated Answers

### Milestones

These four milestones trace the commits from December 18, 2026. Select a number to inspect the change.

| Milestone | Focus | What changed |
| :-- | :-- | :-- |
| [04](https://github.com/hezheqiao2022/paper-atlas/commit/c9998d6cba0f190b9f3eb8aa6452344e4cd43db6) | **Technical reports** | Published the architecture, test scope and model call estimates in both languages. |
| [03](https://github.com/hezheqiao2022/paper-atlas/commit/a0c0d8f04a1003d6a3c8d6cd348bd54dce269c3c) | **Bilingual guide** | Added complete English and Chinese setup and recovery guides. |
| [02](https://github.com/hezheqiao2022/paper-atlas/commit/7adb169f0eb9ded9c906299dd2196fe858a2b4aa) | **Visual identity** | Added the bilingual logo to the app and project page. |
| [01](https://github.com/hezheqiao2022/paper-atlas/commit/6deffd27a2cda8e500b33b63ec1aa78f19a21d73) | **Research library** | Introduced batch PDF analysis, page-level evidence checks, mechanism grouping and the bilingual interface. |

### Roadmap

Two proposed experiments from the [technical report (PDF)](TECHNICAL_REPORT.pdf) guide future work.

- **Evaluate evidence and grouping.** Ask two reviewers to assess whether quotations support claims and whether pairs of papers share a mechanism. Measure claim support and pairwise precision and recall.
- **Test incremental grouping.** Compare the cost and quality of updating affected groups against recomputing the full overview after each batch.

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

<details>
<summary><strong>Limits and recovery</strong></summary>

- **PDFs** must contain extractable text. Each file is limited to 30 MB, 500 pages and 500,000 extracted characters. Decrypt password-protected files first. Any page with fewer than 30 extracted characters can trigger an OCR request, including sparse covers and figure pages.
- **Extraction** uses `pypdf`. Multi-column reading order may vary. There is no built-in OCR, image or equation interpretation, or layout reconstruction.
- **Model inputs** are capped at 16,000 characters per text segment and 150,000 characters each for evidence synthesis and library grouping. Your provider may impose smaller limits.
- **Backups** should include the entire `data/` directory while the server is stopped. Restore it to the same location or set `PAPER_ATLAS_DATA` to an absolute path. JSON exports omit PDFs and cannot be imported. For older browser-only libraries, export your previous records and upload the original PDFs again.
- **Restarts** return interrupted jobs to the queue and may repeat paid calls. Retry failed jobs in **Library & jobs** or select **Refresh overview** to repeat the comparison.
- **Local use only.** The single-user server binds to `127.0.0.1` and has no account authentication. Keep the service and data directory private.

</details>

<details>
<summary><strong>Development</strong></summary>

[`server.py`](server.py) handles the HTTP API, SQLite storage, queue, PDF extraction and model calls. [`dist/index.html`](dist/index.html) contains the browser interface. [`test_server.py`](test_server.py) uses temporary records and mocked model responses.

```sh
python -m unittest discover -v
```

To check a live integration, upload a text-based PDF, compare the cited passages with the original and upload a second batch to verify regrouping.

[OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart) · [Structured Outputs and JSON mode](https://developers.openai.com/api/docs/guides/structured-outputs)

</details>

---

## 中文

**一批论文，先读哪篇？** Paper Atlas 帮你比较论文采用的方法，为每组推荐一篇适合先读的代表作，并把作者声称的贡献对应到具体页码和原文摘录。

| 想弄清的问题 | 查看位置 | 可以核对的内容 |
| --- | --- | --- |
| 哪些论文思路相近？ | **创新地图** | 每组的共同机制和组内论文 |
| 每篇论文具体改了什么？ | **相似创新概览** | 方法差异、代表作，以及精读或略读的理由 |
| 原文能支持这项主张吗？ | **创新点与证据** | 逐条摘录、页码和原始 PDF 链接 |

论文库初始为空，可以分批追加 PDF。系统通过 SHA-256 跳过重复文件。在 **论文库与任务** 中可以查看进度、重试失败任务。按主题或机制搜索、按类别筛选后，可以将分析结果导出为 JSON，或将筛选后的概览导出为 SVG。

> [!IMPORTANT]
> PDF 和分析结果保存在本机。分析时，系统会把提取的文字发送给你配置的模型服务商。上传未公开稿件前，请确认服务商的数据使用条款。API 费用与 ChatGPT 订阅分开计算。

点击侧栏的 **English / 中文** 即可切换语言，浏览器会记住选择。新上传、重试分析和手动更新概览时会使用当前语言。单纯切换界面不会调用模型，也不会改写已有分析或翻译原文引文。

### 界面示意

以 10 篇幻觉检测论文为例，从浏览论文库到对比同组方法。图中的分组和阅读建议仅用于演示，并非系统实际运行结果。点击图片可查看原图。

**01 · 论文库**　浏览每篇论文的主要贡献，找到可回查的 PDF 页码。

[![论文库列出 10 篇幻觉检测论文的研究方向、主要贡献和原文页码](docs/demo/01-paper-library.png)](docs/demo/01-paper-library.png)

**02 · 创新地图**　沿着 5 条研究脉络找到相关论文。连线仅表示同组关系，不代表发表顺序或方法依赖。

[![创新地图展示多次生成的一致性、内部状态信号、证据核验、RAG 监督检测和数据集与评测五组研究](docs/demo/02-innovation-map.png)](docs/demo/02-innovation-map.png)

**03 · 相似创新概览**　对比 SelfCheckGPT、Semantic Entropy 和 InterrogateLLM 分别用什么信号判断不一致，再决定先精读哪篇。

[![三种方法的比较对象、检测信号、主要贡献、局限及建议阅读顺序](docs/demo/03-similar-innovations.png)](docs/demo/03-similar-innovations.png)

### 演示所用论文

- SelfCheckGPT: Zero-Resource Black-Box Hallucination Detection for Generative Large Language Models
- Detecting hallucinations in large language models using semantic entropy
- INSIDE: LLMs’ Internal States Retain the Power of Hallucination Detection
- LLM-Check: Investigating Detection of Hallucinations in Large Language Models
- Fine-grained Hallucination Detection and Editing for Language Models
- Knowledge-Centric Hallucination Detection
- RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models
- HaluEval: A Large-Scale Hallucination Evaluation Benchmark for Large Language Models
- LettuceDetect: A Hallucination Detection Framework for RAG Applications
- InterrogateLLM: Zero-Resource Hallucination Detection in LLM-Generated Answers

### 版本演进

以下四个节点对应 2026 年 12 月 18 日的实际提交。点击编号可查看代码变更，编号仅表示迭代顺序。

| 迭代 | 主题 | 主要变化 |
| :-- | :-- | :-- |
| [04](https://github.com/hezheqiao2022/paper-atlas/commit/c9998d6cba0f190b9f3eb8aa6452344e4cd43db6) | **技术报告** | 中英文报告说明系统架构、测试范围和模型调用次数。 |
| [03](https://github.com/hezheqiao2022/paper-atlas/commit/a0c0d8f04a1003d6a3c8d6cd348bd54dce269c3c) | **双语指南** | 补齐英文与中文的安装、使用和数据恢复说明。 |
| [02](https://github.com/hezheqiao2022/paper-atlas/commit/7adb169f0eb9ded9c906299dd2196fe858a2b4aa) | **视觉设计** | 应用首页和项目主页采用统一的双语标识。 |
| [01](https://github.com/hezheqiao2022/paper-atlas/commit/6deffd27a2cda8e500b33b63ec1aa78f19a21d73) | **论文库** | 支持批量分析 PDF、按页核查引文、按机制归组和双语界面切换。 |

### 后续计划

[技术报告（PDF）](TECHNICAL_REPORT.zh-CN.pdf) 提出了两个待验证的方向。

- **评估引文和分组质量。** 由两位研究者独立判断引文是否支持主张、论文对是否共享核心机制，再统计证据支持率和分组的成对精确率、召回率。
- **尝试增量分组。** 对比只更新受影响的分组与每批上传后重新计算全库概览，衡量两种方案的调用成本和分组质量。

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

<details>
<summary><strong>使用限制与数据恢复</strong></summary>

- **PDF 要求** 每个文件最多 30 MB、500 页、50 万个可提取字符。请先解除密码保护。任何一页提取出的文字少于 30 个字符，都可能触发 OCR 提示，包括文字较少的封面和插图页。
- **文字提取** 使用 `pypdf`，多栏排版的阅读顺序可能有误。当前不内置 OCR，不解读图片或公式，也不还原版面。
- **模型输入** 每个文字片段最多 1.6 万字符，证据整合和全库分组各自最多 15 万字符。模型服务商可能有更低的上限。
- **备份与恢复** 请先停止服务，再备份整个 `data/` 目录。恢复时放回原路径，或通过 `PAPER_ATLAS_DATA` 指定绝对路径。JSON 导出不含 PDF，暂不支持重新导入。旧版纯浏览器用户请先导出原记录，再重新上传 PDF。
- **任务恢复** 重启后，中断的任务会重新排队，可能重复产生 API 费用。单篇失败可在 **论文库与任务** 中重试，分组失败可点击 **更新创新概览**。
- **仅限本机使用。** 单用户服务监听 `127.0.0.1`，没有账号认证。请勿将服务或数据目录公开到互联网。

</details>

<details>
<summary><strong>开发与测试</strong></summary>

[`server.py`](server.py) 负责 HTTP 接口、SQLite 存储、任务队列、PDF 解析和模型调用。[`dist/index.html`](dist/index.html) 包含浏览器界面。[`test_server.py`](test_server.py) 使用临时数据和模拟模型响应。

```sh
python -m unittest discover -v
```

如需验证真实模型，请先上传一篇文字版 PDF，逐条核对引文和原文，再上传第二批论文，检查分组是否更新。

[OpenAI API 快速入门](https://developers.openai.com/api/docs/quickstart) · [结构化输出与 JSON 模式](https://developers.openai.com/api/docs/guides/structured-outputs)

</details>

[English](#english) · [返回中文介绍](#中文)
