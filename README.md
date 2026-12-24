<a href="https://nace.ai">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
    <img src="assets/hero-light.png" alt="Nace.AI Cookbook. Small models for professional work. Every open project from Nace, in one place: Drex decision models, NDI document intelligence, Kapitsa inference and the Drexcules harness." width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://console.nace.ai/dashboard"><img alt="Console" src="https://img.shields.io/badge/Console-console.nace.ai-111111"></a>
  <a href="https://console.nace.ai/docs"><img alt="Docs" src="https://img.shields.io/badge/Docs-read-555555"></a>
  <a href="https://huggingface.co/nace-ai"><img alt="Hugging Face" src="https://img.shields.io/badge/Hugging%20Face-nace--ai-yellow"></a>
  <a href="https://discord.com/invite/nace-ai"><img alt="Discord" src="https://img.shields.io/badge/Discord-join-5865F2?logo=discord&logoColor=white"></a>
  <a href="https://x.com/NaceAI"><img alt="X" src="https://img.shields.io/badge/X-@NaceAI-000000?logo=x"></a>
  <a href="https://www.linkedin.com/company/nace-ai/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-Nace.AI-0A66C2"></a>
</p>

**[Nace.AI](https://nace.ai) builds small models for professional work.** This is the map of everything we
publish: open models, fast local inference, a harness, and extensions for coding agents, frameworks and data
tools. Browse by task below or see [all public Nace repositories](https://github.com/orgs/nace-ai/repositories?type=public),
including forks and archived projects.

- **Drex** is a decision model. You send a state and typed questions (yes/no, multiple choice or a rating scale)
  and get a calibrated probability for every option back. Nothing is generated, so a decision takes under a second
  and costs a fraction of an LLM call. **Drex Max v2.5 is the #1 decision model on the
  [Artificial Analysis Decision Index](https://x.com/ArtificialAnlys/status/2136122299883389378).**
- **NDI** (Nace Document Intelligence) parses, splits, classifies and extracts any file type, with a location on
  every value.
- **Kapitsa** runs open models fast on Apple Silicon.
- **Drexcules** is a coding harness where Drex, not the LLM, owns the loop.

**Get a key.** Sign in at [console.nace.ai/dashboard](https://console.nace.ai/dashboard) and create one under
**API Keys**. New accounts get $5 in signup credit.

## Contents

- [Drex open models](#drex-open-models)
- [Fast model inference](#fast-model-inference)
- [Harness](#harness)
- [Drex Decide](#drex-decide)
- [Agent extensions built on Drex](#agent-extensions-built-on-drex)
- [MCP, skills and SDKs](#mcp-skills-and-sdks)
- [Frameworks and app builders](#frameworks-and-app-builders)
- [Data and SQL](#data-and-sql)
- [Documents](#documents)
- [Apps and utilities](#apps-and-utilities)
- [Community projects](#community-projects)
- [Contributing](#contributing)
- [Support](#support)

## Drex open models

| Project | What it does |
|---|---|
| [drex-decision-models](https://github.com/nace-ai/drex-decision-models) | The open Drex models: model pages, weights on [Hugging Face](https://huggingface.co/nace-ai), and the runtime that serves `POST /v1/systemone` locally. |
| [llama.cpp](https://github.com/nace-ai/llama.cpp) | Our llama.cpp fork that runs the Drex models as GGUF. Each model has its own branch; see drex-decision-models. |
| [ollama](https://github.com/nace-ai/ollama) | Our Ollama fork with `POST /v1/systemone` for the Drex models. |

## Fast model inference

<p><a href="https://github.com/nace-ai/kapitsa"><img src="assets/showcase/kapitsa.svg" width="100%" alt="How Kapitsa works: KFlash checks a best-first tree of draft tokens in one pass, against DFlash2's single chain, with hand-written Metal code, the Neural Engine reading long prompts beside the GPU, and conversations kept warm."></a></p>

| Project | What it does |
|---|---|
| [Kapitsa](https://github.com/nace-ai/kapitsa) | Fast Apple Silicon inference engine for Qwen and Nemotron, with OpenAI- and Anthropic-compatible APIs. Also runs Drex v2.0 and Drex Max. Install with `brew install nace-ai/tap/kapitsa`. |

## Harness

<p><a href="https://github.com/nace-ai/Drexcules"><img src="assets/showcase/drexcules.gif" width="100%" alt="A Drexcules session: you talk while it works, Drex owns the loop with 14 decisions, the LLM writes on demand with 3 calls, and the shell runs alongside."></a></p>

| Project | What it does |
|---|---|
| [Drexcules](https://github.com/nace-ai/Drexcules) | The decision-native coding harness. Drex finds and opens files, chooses checks, watches commands and decides when to stop; your LLM writes on demand. Full duplex: talk to it while it works. |
| [Drex Browser Use](https://github.com/nace-ai/drex-browser-harness-pub) | Give Drex Max a task in plain language. It clicks, types and reads pages in Chromium. Use it through MCP, the CLI or the Chrome side panel. |

## Drex Decide

`drex_decide` is a tool your coding agent calls in the middle of a task when it needs a judgment: is this risky,
which team owns it, how severe is it. Drex answers with a calibrated probability for every option, in under a
second. [drex-agent-tools](https://github.com/nace-ai/drex-agent-tools) has the shared spec and examples.

| Agent | Install | Code | Docs |
|---|---|---|---|
| [pi](https://github.com/earendil-works/pi) | `pi install npm:@nace-ai/drex-pi` | [drex-pi](https://github.com/nace-ai/drex-pi) | [Docs](https://console.nace.ai/docs/integrations/pi) |
| [OpenCode](https://opencode.ai) | `"plugin": ["@nace-ai/drex-opencode"]` in `opencode.json` | [drex-opencode](https://github.com/nace-ai/drex-opencode) | [Docs](https://console.nace.ai/docs/integrations/opencode) |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | `uvx drex-hermes install` | [drex-hermes](https://github.com/nace-ai/drex-hermes) | [Docs](https://console.nace.ai/docs/integrations/hermes) |
| [goose](https://github.com/aaif-goose/goose) | add the extension `npx -y @nace-ai/drex-goose` | [drex-goose](https://github.com/nace-ai/drex-goose) | [Docs](https://console.nace.ai/docs/integrations/goose) |
| [FreeHand](https://github.com/microsoft/FreeHand) | `uvx drex-freehand install` | [drex-freehand](https://github.com/nace-ai/drex-freehand) | [Docs](https://console.nace.ai/docs/integrations/freehand) |
| [Factory Droid](https://factory.ai) | `droid plugin marketplace add nace-ai/drex-droid`, then `droid plugin install drex@drex-droid` | [drex-droid](https://github.com/nace-ai/drex-droid) | [Docs](https://console.nace.ai/docs/integrations/droid) |
| [Antigravity CLI](https://github.com/google-antigravity/antigravity-cli) | `agy plugin install https://github.com/nace-ai/drex-antigravity` | [drex-antigravity](https://github.com/nace-ai/drex-antigravity) | [Docs](https://console.nace.ai/docs/integrations/antigravity) |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | `gemini extensions install https://github.com/nace-ai/drex-gemini-cli` | [drex-gemini-cli](https://github.com/nace-ai/drex-gemini-cli) | [Docs](https://console.nace.ai/docs/integrations/gemini-cli) |
| [Prime Agent](https://github.com/PrimeIntellect-ai/prime-agent) | `uvx drex-prime-agent install` | [drex-agent-tools](https://github.com/nace-ai/drex-agent-tools/tree/main/prime-agent) | [Docs](https://console.nace.ai/docs/integrations/prime-agent) |
| [Oh My Pi](https://github.com/can1357/oh-my-pi) | built in: set its `judge` model role to Drex | upstream | [Docs](https://console.nace.ai/docs/integrations/oh-my-pi) |

In Claude Code, Codex and Cursor, Drex decisions come through the [Nace MCP server](#mcp-skills-and-sdks).

## Agent extensions built on Drex

Each one does one job in your agent, with Drex making the calls: search, memory, compaction, guardrails.

<p><a href="https://github.com/nace-ai/drexhunt"><img src="assets/showcase/drexhunt.gif" width="100%" alt="drexhunt searching psf/requests: Drex walks the repository's tree and narrows 111 files to the 4 places your agent should read."></a></p>

<p><a href="https://github.com/nace-ai/drexpactor"><img src="assets/showcase/drexpactor.gif" width="100%" alt="Drexpactor compacting a session: Drex cuts the context instead of summarising it, and recall brings back what was cut, word for word."></a></p>

<p><a href="https://github.com/nace-ai/rings-a-bell"><img src="assets/showcase/rings-a-bell.gif" width="100%" alt="Rings a Bell: a request comes in, Drex rings a bell on the past sessions that matter, and the agent reads them itself."></a></p>

| Extension | Job | What it does | Works with |
|---|---|---|---|
| [drexhunt](https://github.com/nace-ai/drexhunt) | Code search | Ask where something happens, in words, and get the few places to read. The words need not appear in the code. [Docs](https://console.nace.ai/docs/integrations/drexhunt) | pi, OpenCode, Claude Code, Codex, Hermes Agent and 8 more |
| [drexgrep](https://github.com/nace-ai/drexgrep) | Code search | Ask a question about a repo and get the files and lines to read first. Local grep finds the candidates; Drex decides what matters. | Any agent that runs shell commands |
| [decisions-mcp](https://github.com/nace-ai/decisions-mcp) | Code search | Scan large codebases with Drex: find bugs from symptoms, classify and filter files. | Any MCP client |
| [drexpactor](https://github.com/nace-ai/drexpactor) | Compaction | The session is cut, not summarised, and what was cut comes back when the agent asks for it. [Docs](https://console.nace.ai/docs/integrations/drexpactor) | pi, OpenCode, Hermes Agent, mini-swe-agent, OpenHands SDK |
| [rings-a-bell](https://github.com/nace-ai/rings-a-bell) | Memory | Remembers where, not what: Drex finds the past sessions that matter, and your agent reads them. | pi |
| [drex-agent-skills](https://github.com/nace-ai/drex-agent-skills) | Guardrails | A command gate that blocks dangerous shell and tool calls, a done-gate that checks the task is finished before the agent stops, and a [skill scan](https://console.nace.ai/docs/integrations/skill-scan) for skills and MCP servers before you install them. Plus skills that move a repo's decisions to Drex. [Docs](https://console.nace.ai/docs/integrations/drex-skills) | Claude Code, Codex, Cursor, OpenCode, Hermes Agent and 7 more |
| [Do-Not-Ask-Me](https://github.com/nace-ai/Do-Not-Ask-Me) | Autonomy | Drex, the bouncer: each time the agent stops to ask you something, Drex decides whether you really have to answer. If not, the agent goes back to work. | pi |

## MCP, skills and SDKs

The way into all of Nace, decisions and documents, from any agent or codebase.

| Tool | Install | Docs |
|---|---|---|
| Nace MCP server ([nace-mcp-npm](https://github.com/nace-ai/nace-mcp-npm)): parse documents, extract fields with citations, ask Drex | `claude mcp add nace -- npx -y @nace-ai/mcp` | [Docs](https://console.nace.ai/docs/developer-tools/mcp) |
| Hosted MCP: the same tools, nothing to install | `https://console.nace.ai/mcp` | [Docs](https://console.nace.ai/docs/developer-tools/hosted-mcp) |
| NDI agent skill ([ndi-agent-skill](https://github.com/nace-ai/ndi-agent-skill)): connect Claude Code and Codex to NDI and Drex with one key | `npx skills add nace-ai/ndi-agent-skill --skill ndi-console -a codex -a claude-code` | [Docs](https://console.nace.ai/docs/developer-tools/agent-skill) |
| Python SDK ([nace-sdk](https://pypi.org/project/nace-sdk/)) | `pip install nace-sdk` | [Docs](https://console.nace.ai/docs/developer-tools/python) |
| TypeScript SDK ([nace-sdk](https://www.npmjs.com/package/nace-sdk)) | `npm install nace-sdk` | [Docs](https://console.nace.ai/docs/developer-tools/typescript) |
| CLI ([nace-cli](https://pypi.org/project/nace-cli/)) | `uv tool install nace-cli` | [Docs](https://console.nace.ai/docs/developer-tools/cli) |

## Frameworks and app builders

| Project | Framework | What it does |
|---|---|---|
| [langchain-nace](https://github.com/nace-ai/langchain-nace) | LangChain | Document loader for PDFs, scans and Office files, and Drex classifiers for routing, model choice and tool checks. |
| [langchain-nace-js](https://github.com/nace-ai/langchain-nace-js) | LangChain.js | Drex classifier, router and agent middleware for model routing and tool gating. |
| [llama-index-nace](https://github.com/nace-ai/llama-index-nace) | LlamaIndex | Reader for scanned PDFs and Office files, plus selectors and evaluators on Drex. |
| [nace-haystack](https://github.com/nace-ai/nace-haystack) | Haystack | Route text, classify documents and evaluate RAG answers with Drex. |
| [vercel-ai-sdk-provider](https://github.com/nace-ai/vercel-ai-sdk-provider) | Vercel AI SDK | Drex as an AI SDK provider. |
| [adk-nace](https://github.com/nace-ai/adk-nace) | Google ADK | A Drex check for ADK agents. |
| [inspect-drex](https://github.com/nace-ai/inspect-drex) | Inspect (UK AISI) | A scorer backed by Drex. |
| [n8n-nodes-nace](https://github.com/nace-ai/n8n-nodes-nace) | n8n | Community node for typed decisions with calibrated probabilities. |
| [dify-plugin-drex](https://github.com/nace-ai/dify-plugin-drex) | Dify | Drex in the Question Classifier node, and Yes / No and Choose tools for IF/ELSE. [Docs](https://console.nace.ai/docs/integrations/dify) |

## Data and SQL

Ask typed questions about your rows: labels, yes/no flags and scores with calibrated probabilities, as columns.

| Project | Where | Docs |
|---|---|---|
| [dbt-drex](https://github.com/nace-ai/dbt-drex) | dbt on Snowflake, BigQuery, Databricks, Postgres, ClickHouse and DuckDB | [Docs](https://console.nace.ai/docs/integrations/dbt) |
| [drex-snowflake](https://github.com/nace-ai/drex-snowflake) | Snowflake | [Docs](https://console.nace.ai/docs/integrations/snowflake) |
| [drex-bigquery](https://github.com/nace-ai/drex-bigquery) | BigQuery, as remote functions deployed with Terraform | [Docs](https://console.nace.ai/docs/integrations/bigquery) |
| [drex-postgres](https://github.com/nace-ai/drex-postgres) | PostgreSQL | [Docs](https://console.nace.ai/docs/integrations/postgres) |
| [drex-duckdb](https://github.com/nace-ai/drex-duckdb) | DuckDB | [Docs](https://console.nace.ai/docs/integrations/duckdb) |
| [drex-clickhouse](https://github.com/nace-ai/drex-clickhouse) | ClickHouse | [Docs](https://console.nace.ai/docs/integrations/clickhouse) |
| [drex-spark](https://github.com/nace-ai/drex-spark) | PySpark and Databricks SQL | [Docs](https://console.nace.ai/docs/integrations/spark) |

## Documents

NDI Parse in the apps you keep documents in. The LangChain and LlamaIndex packages above also load documents
through NDI.

| Project | What it does |
|---|---|
| [open-webui-nace](https://github.com/nace-ai/open-webui-nace) | Document extraction engine for Open WebUI: scanned PDFs, Office files and spreadsheets to Markdown with OCR, tables and page citations. [Docs](https://console.nace.ai/docs/integrations/open-webui) |
| [paperless-ngx-nace](https://github.com/nace-ai/paperless-ngx-nace) | Parser for Paperless-ngx: OCR for scanned PDFs, and Word, Excel, PowerPoint, HTML and email as searchable text. [Docs](https://console.nace.ai/docs/integrations/paperless-ngx) |

## Apps and utilities

| Project | What you’ll find |
|---|---|
| [Drexflex](https://github.com/nace-ai/drexflex-releases/releases) | Releases of the Drexflex Mac app. |
| [Intern](https://github.com/nace-ai/intern-releases/releases) | Downloads for the Intern desktop app on Apple Silicon. |
| [Homebrew tap](https://github.com/nace-ai/homebrew-tap) | Homebrew formulae for Kapitsa and Helium. |
| [X Campaign Analyzer](https://github.com/nace-ai/x-campaign-analyzer) | Compare creator campaigns by engagement, cost per registration and API activation. |

## Community projects

Built something with Drex or NDI? Add it here: open a pull request that adds one row. See
[CONTRIBUTING.md](CONTRIBUTING.md).

| Project | Author | What it does |
|---|---|---|
| *Yours here* | | |

## Contributing

Pull requests are welcome, for community projects and for fixes to this page. Nace projects keep their code in
their own repositories, so open issues about a project there.

## Support

For questions or support, reach out in the Nace Discord: https://discord.com/invite/nace-ai

X: https://x.com/NaceAI

LinkedIn: https://www.linkedin.com/company/nace-ai/
