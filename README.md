<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Sunny Raghvendra Singh. 16 years in tech. Helping build a safer web. Open to remote work." src="assets/hero-light.svg">
</picture>

<p align="center">
  <a href="https://scholar.google.com/citations?user=VpPnlZ8AAAAJ"><img src="assets/scholar.svg" alt="Google Scholar"></a>
  <a href="https://orcid.org/0009-0000-2794-9388"><img src="assets/orcid.svg" alt="ORCID"></a>
  <a href="https://beartester34.github.io"><img src="assets/about.svg" alt="About me"></a>
  <a href="https://sunny.firstlightdog.com/contact/"><img src="assets/contact.svg" alt="Contact"></a>
</p>

<p align="center">
  <a href="https://github.com/beartester34/security-fixes"><img src="https://img.shields.io/badge/security%20fixes-5%20credited-9A6200" alt="5 credited security fixes"></a>
  <a href="CONTRIBUTIONS.md"><img src="https://img.shields.io/badge/open%20source-80%20PRs%20%C2%B7%2072%20bug%20reports%20%C2%B7%2054%20projects-0F2536" alt="80 PRs and 72 bug reports across 54 projects"></a>
  <a href="https://doi.org/10.5281/zenodo.24705488"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24705488.svg" alt="Honeynet DOI"></a>
</p>

## Security advisories

Reported privately, fixed by the maintainers, credited to me. Full write-ups in **[My security fixes](https://github.com/beartester34/security-fixes)**.

| Project | What the bug did | Advisory | CVE | Write-up |
|---|---|---|---|---|
| **TruLens** (LLM evaluation) | Groundedness ran the LLM judge's reply through `eval()`, so an untrusted judge endpoint could run code on the evaluating machine | [TruLens 2.17.2](https://github.com/truera/trulens/releases/tag/trulens-2.17.2) · [#3197](https://github.com/truera/trulens/pull/3197) | — | [Read](https://github.com/beartester34/security-fixes/blob/main/2026/trulens-groundedness-judge-reply-eval.md) |
| **Obot** (MCP gateway) | Users of a shared vMCP could call tools an admin hadn't granted them | [GHSA-j4vr-8r3p-jmp9](https://github.com/obot-platform/obot/security/advisories/GHSA-j4vr-8r3p-jmp9) · High 8.1 | Awaited | [Read](https://github.com/beartester34/security-fixes/blob/main/2026/obot-vmcp-tool-grant-bypass.md) |
| **Upstash Context7** (`ctx7`) | `--project` setup/remove could write or delete files outside the project | [ctx7 0.13.2](https://github.com/upstash/context7/releases/tag/ctx7%400.13.2) | — | [Read](https://github.com/beartester34/security-fixes/blob/main/2026/context7-ctx7-project-symlinks.md) |
| **Apache Struts** | Rejected cookies were logged with their value, leaking session tokens to logs | [WW-5906](https://issues.apache.org/jira/browse/WW-5906) · [#2222](https://github.com/apache/struts/pull/2222) | — | [Read](https://github.com/beartester34/security-fixes/blob/main/2026/struts-cookieinterceptor-logged-cookie-values.md) |
| **bunny.net Terraform provider** | Wrote storage passwords, pull zone secrets and registry tokens to its logs | [v0.21.0](https://github.com/BunnyWay/terraform-provider-bunnynet/blob/main/CHANGELOG.md#0210---2026-12-01) | — | [Read](https://github.com/beartester34/security-fixes/blob/main/2026/bunny-terraform-provider-credentials-in-logs.md) |

## Projects

| Project | What it is |
|---|---|
| 🍯 [**Bear Builds Honeynet**](https://github.com/beartester34/bearbuilds-honeynet) | A year of real attack traffic to one decoy VPS: 9.8M events, plus four weeks of hits on fake AI and developer tools. Open data, CC BY 4.0 · [Hugging Face](https://huggingface.co/datasets/firstlightdog/bearbuilds-honeynet) · [DOI](https://doi.org/10.5281/zenodo.24705488) |
| 🛡️ [**New VPS? Do this.**](https://github.com/beartester34/new-vps-do-this) | Step-by-step hardening for a fresh Ubuntu, Debian or Rocky/Alma VPS, based on what the honeypot saw. |
| 📄 [**My first preprint**](https://doi.org/10.5281/zenodo.24439010) | Can a language model tell which dog owner reported doing what? |
| 🐶 [**First Light Dog**](https://firstlightdog.com/) | Guides for owners of diabetic dogs in India. |

📌 Listed in [awesome-mcp-security](https://github.com/Puliczek/awesome-mcp-security) for my write-up [A year of running a honeypot, five weeks of MCP](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/mcp-traffic.md).

📌 The dataset is listed in [awesome-honeypots](https://github.com/paralax/awesome-honeypots#data-tools) under Data Tools → Datasets.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-dark.svg">
  <img alt="Daily requests to four emulated AI and developer services from 31 Oct to 28 Nov 2026: Ollama 24,333, Kubernetes API 12,161, Docker Engine API 5,268, MCP server 369." src="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-light.svg">
</picture>
<sub>From the honeynet: daily requests to four of the fake AI and developer tools, 31 Oct to 28 Nov 2026.</sub>

## Merged open-source fixes

- **[NASA F Prime #6477](https://github.com/nasa/fprime/pull/6477)**: the CFDP manager didn't answer a Class 2 cancel (EOF) with a FIN.
- **[NSA Ghidra](https://github.com/NationalSecurityAgency/ghidra/pull/10421)**: five file-format parsing fixes (YAFFS2, CramFS, CompLzss, MZ loader) merged into the NSA's reverse-engineering framework.
- **[Inspect #6834](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834)** (UK AISI): model grading with custom instructions counted "GRADE: Cannot determine" as correct.
- **[TruLens](https://github.com/truera/trulens/pull/3089)**: four scoring fixes in the 2.17.0 release, where I'm listed as a new contributor.
- **[DeepEval #3825](https://github.com/confident-ai/deepeval/pull/3825)**: multi-turn metrics couldn't find the user's task when the assistant spoke first.

<details>
<summary><b>All merged fixes</b></summary>

- 🔐 **[TruLens 2.17.2](https://github.com/truera/trulens/releases/tag/trulens-2.17.2)**: groundedness ran the LLM judge's reply through `eval()`; now parsed as data only (credited as reporter).
- 🔐 **[Upstash Context7 — ctx7 0.13.2](https://github.com/upstash/context7/releases/tag/ctx7%400.13.2)**: `--project` setup/remove could write or delete files outside the project.
- **[NASA F Prime #6477](https://github.com/nasa/fprime/pull/6477)**: the CFDP manager didn't answer a Class 2 cancel (EOF) with a FIN.
- **[NSA Ghidra #10421](https://github.com/NationalSecurityAgency/ghidra/pull/10421)**: YAFFS2 extraction read every data page of a file from the wrong offset.
- **[NSA Ghidra #10425](https://github.com/NationalSecurityAgency/ghidra/pull/10425)**: YAFFS2 dropped the high 32 bits of large file sizes.
- **[NSA Ghidra #10423](https://github.com/NationalSecurityAgency/ghidra/pull/10423)**: CramFS cut the 26-bit inode offset field short.
- **[NSA Ghidra #10422](https://github.com/NationalSecurityAgency/ghidra/pull/10422)**: CompLzss probed for its header magic in the wrong order.
- **[NSA Ghidra #10424](https://github.com/NationalSecurityAgency/ghidra/pull/10424)**: the MZ loader treated e_cblp of 0 as an empty last page instead of a full one.
- 🔐 **[Apache Struts #2222](https://github.com/apache/struts/pull/2222)**: rejected cookies were logged with their value ([WW-5906](https://issues.apache.org/jira/browse/WW-5906)).
- 🔐 **[bunny.net Terraform provider v0.21.0](https://github.com/BunnyWay/terraform-provider-bunnynet/blob/main/CHANGELOG.md#0210---2026-12-01)**: the provider wrote credentials to its logs.
- **[bunny.net Terraform provider #108](https://github.com/BunnyWay/terraform-provider-bunnynet/pull/108)**: secret attributes weren't marked sensitive.
- **[sbi #2226](https://github.com/sbi-dev/sbi/pull/2226)**: z-scoring broke for MultipleIndependent priors whose parts are all unbounded.
- **[promptfoo #12806](https://github.com/promptfoo/promptfoo/pull/12806)**: portable Gemini OpenAI tool definitions were rejected when they set `function.strict`.
- **[ModelScope EvalScope #2327](https://github.com/modelscope/evalscope/pull/2327)**: DROP, VQAv2 and SLAKE missed answers written as a bold `Answer:` line.
- **[ModelScope EvalScope #2329](https://github.com/modelscope/evalscope/pull/2329)**: perf runs where every request failed still fed the SLA percentile and TPOT numbers.
- **[Inspect #6834](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834)**: model grading with custom instructions counted "GRADE: Cannot determine" as correct.
- **[Opik #9777](https://github.com/comet-ml/opik/pull/9777)**: G-Eval failed to read its reason when the JSON came wrapped.
- **[Opik #9890](https://github.com/comet-ml/opik/pull/9890)**: streamed Azure OpenAI traces lost their model, id and created.
- **[TruLens #3105](https://github.com/truera/trulens/pull/3105)**: the agreement grade was read on the wrong scale.
- **[TruLens #3111](https://github.com/truera/trulens/pull/3111)**: the agreement check asked for its reference answer without the question.
- **[TruLens #3121](https://github.com/truera/trulens/pull/3121)**: few-shot examples were dropped when the default system prompt was used.
- **[TruLens #3114](https://github.com/truera/trulens/pull/3114)**: groundedness dropped an answer that was just a number.
- **[TruLens #3150](https://github.com/truera/trulens/pull/3150)**: the dashboard's compare page ran filter values through `eval()`.
- **[TruLens #3134](https://github.com/truera/trulens/pull/3134)**: the LiteLLM reasoning sanitizer broke non-JSON judge replies.
- **[TruLens #3136](https://github.com/truera/trulens/pull/3136)**: benchmark chunk scores came back out of order, misaligned with their confidences.
- **[TruLens #3138](https://github.com/truera/trulens/pull/3138)**: Cortex feedback calls crashed on a `reasoning_effort` argument Cortex doesn't accept.
- **[DeepEval #3825](https://github.com/confident-ai/deepeval/pull/3825)**: multi-turn metrics couldn't find the user's task when the assistant spoke first.

</details>

<details>
<summary><b>Under review</b></summary>

- **[control-arena #970](https://github.com/UKGovernmentBEIS/control-arena/pull/970)**: a score ratio was read as its denominator, so 11/10 was recorded as 10.
- **[lm-evaluation-harness #4684](https://github.com/EleutherAI/lm-evaluation-harness/pull/4684)**: GSM8K majority votes split "1,000" and "1000".
- **[pip #14486](https://github.com/pypa/pip/issues/14486)**: hashes given on several lines for one package are checked inconsistently. Under discussion with the pip maintainers.
- **[DeepEval #3773](https://github.com/confident-ai/deepeval/pull/3773)**: strict-mode judge accepted off-scale scores.
- **[Ragas #3151](https://github.com/vibrantlabsai/ragas/pull/3151)**: numeric and ranking metrics accepted judge scores outside the allowed range.
- **[TruLens #3107](https://github.com/truera/trulens/pull/3107)**: agreement prompt sent unfilled; empty answers scored 1.0.
- **[Hugging Face lighteval #1547](https://github.com/huggingface/lighteval/pull/1547)**: judges misread integer and multi-digit verdicts.
- **[CrewAI #9971](https://github.com/crewAIInc/crewAI/pull/9971)**: ReAct prompts showed optional tool arguments as required.

</details>

[Every pull request and bug report →](CONTRIBUTIONS.md)

## What I work with

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,js,astro,wordpress,docker,cloudflare,linux,ubuntu,bash,githubactions&perline=10" alt="Python, JavaScript, Astro, WordPress, Docker, Cloudflare, Linux, Ubuntu, Bash, GitHub Actions">
</p>

## Work with me

**Open to remote roles and contracts** in security research, AI evaluation, verifying AI-written code, full-stack web development and technical SEO. Also open to research collaborations on LLM evaluation and threat analysis. [Get in touch →](https://sunny.firstlightdog.com/contact/) · [CV (JSON)](resume.json)

### 🐾 How Cooper led me into AI research

When my Labrador, Cooper, was diagnosed with diabetes, I built [First Light Dog](https://firstlightdog.com/) for other owners in India. Reading their discussions led to my [first preprint](https://doi.org/10.5281/zenodo.24439010), where I tested whether a language model could tell which owner reported doing what.

<p align="center">
  <img src="cooper.png" alt="Sunny with his Labrador, Cooper" width="240"><br>
  <sub>With Cooper, the reason I started First Light Dog.</sub>
</p>
