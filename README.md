![Sunny Raghvendra Singh — Freelance Full-Stack Web Developer, 16 years, Applied AI & LLM Evaluation, India](assets/terminal.svg)

<p align="center">
  <a href="https://github.com/beartester34/bearbuilds-honeynet"><img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=20&duration=3200&pause=900&color=0E9F6E&center=true&vCenter=true&width=640&lines=I+find+bugs+in+LLM-evaluation+tools.;I+run+a+honeypot+and+publish+the+data.;9.8M+attack+events%2C+open+under+CC+BY+4.0.;Open+to+remote+AI-evaluation+roles." alt="I find bugs in LLM-evaluation tools. I run a honeypot and publish the data. 9.8M attack events, open under CC BY 4.0. Open to remote AI-evaluation roles."></a>
</p>

<p align="center">
  <a href="https://scholar.google.com/citations?user=VpPnlZ8AAAAJ"><img src="assets/scholar.svg" alt="Google Scholar"></a>
  <a href="https://orcid.org/0009-0000-2794-9388"><img src="assets/orcid.svg" alt="ORCID"></a>
  <a href="https://beartester34.github.io"><img src="assets/about.svg" alt="About me"></a>
  <a href="https://sunny.firstlightdog.com/contact/"><img src="assets/contact.svg" alt="Contact"></a>
</p>

<p align="center">
  <a href="CONTRIBUTIONS.md"><img src="https://img.shields.io/badge/open%20source-80%20PRs%20%C2%B7%2072%20bug%20reports%20%C2%B7%2054%20projects-0072B2" alt="80 PRs and 72 bug reports across 54 projects"></a>
  <a href="https://doi.org/10.5281/zenodo.24705488"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24705488.svg" alt="Honeynet DOI"></a>
</p>

I'm Sunny Raghvendra Singh. I find and fix bugs in LLM-evaluation tools, and I run a honeypot whose data I publish in the open.

## 🚀 Start here

| Project | What it is | Links |
|---|---|---|
| 🍯 [**Bear Builds Honeynet**](https://github.com/beartester34/bearbuilds-honeynet) | A year of real attack traffic to one decoy VPS: 9.8 million events, plus four weeks of requests to fake AI and developer tools. Open data, CC BY 4.0. | [Hugging Face](https://huggingface.co/datasets/firstlightdog/bearbuilds-honeynet) · [DOI](https://doi.org/10.5281/zenodo.24705488) |
| 🛡️ [**New VPS? Do this.**](https://github.com/beartester34/new-vps-do-this) | Step-by-step hardening for a fresh Ubuntu, Debian or Rocky/Alma VPS, based on what the honeypot saw. | |
| 📄 [**My first preprint**](https://doi.org/10.5281/zenodo.24439010) | Can a language model tell which dog owner reported doing what? | Zenodo |
| 🐶 [**First Light Dog**](https://firstlightdog.com/) | Guides for owners of diabetic dogs in India. | |

🔐 **[My security fixes](https://github.com/beartester34/security-fixes):** write-ups of security bugs I reported, published once the fix ships. So far: [Upstash Context7 ctx7 `--project` symlinks](https://github.com/beartester34/security-fixes/blob/main/2026/context7-ctx7-project-symlinks.md), [Apache Struts cookie values in logs](https://github.com/beartester34/security-fixes/blob/main/2026/struts-cookieinterceptor-logged-cookie-values.md) and [bunny.net Terraform provider credentials in logs](https://github.com/beartester34/security-fixes/blob/main/2026/bunny-terraform-provider-credentials-in-logs.md).

📌 **Listed in [awesome-mcp-security](https://github.com/Puliczek/awesome-mcp-security):** my write-up [A year of running a honeypot, five weeks of MCP](https://github.com/beartester34/bearbuilds-honeynet/blob/main/docs/articles/mcp-traffic.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-dark.svg">
  <img alt="Daily requests to four emulated AI and developer services from 31 Oct to 28 Nov 2026: Ollama 24,333, Kubernetes API 12,161, Docker Engine API 5,268, MCP server 369." src="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-light.svg">
</picture>
<sub>From the honeynet: daily requests to four of the fake AI and developer tools, 31 Oct to 28 Nov 2026.</sub>

## ✅ Merged fixes

- 🔐 **[Upstash Context7 — ctx7 0.13.2](https://github.com/upstash/context7/releases/tag/ctx7%400.13.2)** — security fix credited to me: `--project` setup/remove could write or delete files outside the project (reported privately, fixed and retested).
- **[NASA F Prime #6477](https://github.com/nasa/fprime/pull/6477)** — the CFDP manager didn't answer a Class 2 cancel (EOF) with a FIN.
- 🔐 **[Apache Struts #2222](https://github.com/apache/struts/pull/2222)** — rejected cookies were logged with their value, so session and login tokens could land in application logs. Reported privately to the Struts security team first; they filed it as [WW-5906](https://issues.apache.org/jira/browse/WW-5906) with me as reporter, and the Struts PMC reviewed and merged my fix ([write-up](https://github.com/beartester34/security-fixes/blob/main/2026/struts-cookieinterceptor-logged-cookie-values.md)).
- 🔐 **[bunny.net Terraform provider v0.21.0](https://github.com/BunnyWay/terraform-provider-bunnynet/blob/main/CHANGELOG.md#0210---2026-12-01)** — security fix credited to me: with Terraform logging at INFO, DEBUG or TRACE, the provider wrote credentials (storage zone and sub-user passwords, pull zone secrets, registry tokens) to its logs. Reported privately; fixed and released 4 days later ([write-up](https://github.com/beartester34/security-fixes/blob/main/2026/bunny-terraform-provider-credentials-in-logs.md)).
- **[sbi #2226](https://github.com/sbi-dev/sbi/pull/2226)** — z-scoring broke for MultipleIndependent priors whose parts are all unbounded (simulation-based inference library).
- **[ModelScope EvalScope #2327](https://github.com/modelscope/evalscope/pull/2327)** — DROP, VQAv2 and SLAKE missed answers written as a bold `Answer:` line, so correct rows lost credit.
- **[ModelScope EvalScope #2329](https://github.com/modelscope/evalscope/pull/2329)** — perf runs where every request failed still fed the SLA percentile and TPOT numbers, skewing the results.
- **[Inspect #6834](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834)** — model grading with custom instructions counted "GRADE: Cannot determine" as correct.
- **[Opik #9777](https://github.com/comet-ml/opik/pull/9777)** — G-Eval failed to read its reason when the JSON came wrapped.
- **[Opik #9890](https://github.com/comet-ml/opik/pull/9890)** — streamed Azure OpenAI traces lost their model, id and created.
- **[TruLens #3105](https://github.com/truera/trulens/pull/3105)** — the agreement grade was read on the wrong scale.
- **[TruLens #3111](https://github.com/truera/trulens/pull/3111)** — the agreement check asked for its reference answer without the question.
- **[TruLens #3121](https://github.com/truera/trulens/pull/3121)** — few-shot examples were dropped when the default system prompt was used.
- **[TruLens #3114](https://github.com/truera/trulens/pull/3114)** — groundedness dropped an answer that was just a number.
  <sub>All four TruLens fixes are in the [TruLens 2.17.0 release notes](https://github.com/truera/trulens/pull/3089), where I'm listed as a new contributor.</sub>
- **[DeepEval #3825](https://github.com/confident-ai/deepeval/pull/3825)** — multi-turn metrics couldn't find the user's task when the assistant spoke first.
- **[bunny.net Terraform provider #108](https://github.com/BunnyWay/terraform-provider-bunnynet/pull/108)** — secret attributes weren't marked sensitive (a separate public fix, shipped in the same v0.21.0 release).

## 🟡 Under review

- **[control-arena #970](https://github.com/UKGovernmentBEIS/control-arena/pull/970)** — a score ratio was read as its denominator, so 11/10 was recorded as 10.
- **[lm-evaluation-harness #4684](https://github.com/EleutherAI/lm-evaluation-harness/pull/4684)** — GSM8K majority votes split "1,000" and "1000".
- **[pip #14486](https://github.com/pypa/pip/issues/14486)** — hashes given on several lines for one package are checked inconsistently; the result depends on line order. Under discussion with the pip maintainers.

<details>
<summary><b>More open fixes</b></summary>

- **[DeepEval #3773](https://github.com/confident-ai/deepeval/pull/3773)** — strict-mode judge accepted off-scale scores.
- **[Ragas #3151](https://github.com/vibrantlabsai/ragas/pull/3151)** — numeric and ranking metrics accepted judge scores outside the allowed range.
- **[TruLens #3107](https://github.com/truera/trulens/pull/3107)** — agreement prompt sent unfilled; empty answers scored 1.0.
- **[Hugging Face lighteval #1547](https://github.com/huggingface/lighteval/pull/1547)** — judges misread integer and multi-digit verdicts.
- **[CrewAI #9971](https://github.com/crewAIInc/crewAI/pull/9971)** — ReAct prompts showed optional tool arguments as required.

[All 33 pull requests and the bug reports →](CONTRIBUTIONS.md)
</details>

## 🧰 What I work with

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,js,astro,wordpress,docker,cloudflare,linux,ubuntu,bash,githubactions&perline=10" alt="Python, JavaScript, Astro, WordPress, Docker, Cloudflare, Linux, Ubuntu, Bash, GitHub Actions">
</p>

## 📈 Activity

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=beartester34&hide_border=true&theme=github-dark-blue">
    <img alt="Contribution streak for beartester34" src="https://streak-stats.demolab.com?user=beartester34&hide_border=true">
  </picture>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beartester34/beartester34/output/snake-dark.svg">
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/beartester34/beartester34/output/snake.svg">
</picture>

## 🤝 Work with me

**I'm open to remote roles and contracts** in AI evaluation, verifying AI-written code, full-stack web development, technical SEO and data engineering. I also welcome research collaborations on LLM evaluation and threat analysis. [Get in touch →](https://sunny.firstlightdog.com/contact/) · [CV (JSON)](resume.json)

### 🐾 How Cooper led me into AI research

When my Labrador, Cooper, was diagnosed with diabetes, I built [First Light Dog](https://firstlightdog.com/) for other owners in India. Reading their discussions led to my [first preprint](https://doi.org/10.5281/zenodo.24439010), where I tested whether a language model could tell which owner reported doing what.

<p align="center">
  <img src="cooper.png" alt="Sunny with his Labrador, Cooper" width="240"><br>
  <sub>With Cooper, the reason I started First Light Dog.</sub>
</p>
