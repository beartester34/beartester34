![Sunny Raghvendra Singh — Freelance Full-Stack Web Developer, 16 years, Applied AI & LLM Evaluation, India](assets/terminal.svg)

[![Google Scholar](assets/scholar.svg)](https://scholar.google.com/citations?user=VpPnlZ8AAAAJ) [![ORCID](assets/orcid.svg)](https://orcid.org/0009-0000-2794-9388) [![About me](assets/about.svg)](https://sunny.firstlightdog.com) [![Contact](assets/contact.svg)](https://sunny.firstlightdog.com/contact/)

I'm Sunny Raghvendra Singh. I find and fix bugs in LLM-evaluation tools, and I run a honeypot whose data I publish in the open.

**Merged fixes in [UK AISI Inspect](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834) and [Opik](https://github.com/comet-ml/opik/pull/9777)** · 33 pull requests and 43 bug reports across 25 projects · [All contributions →](CONTRIBUTIONS.md)

## Start here

| Project | What it is | Links |
|---|---|---|
| [Bear Builds Honeynet](https://github.com/beartester34/bearbuilds-honeynet) | A year of real attack traffic to one decoy VPS: 9.8 million events, plus four weeks of requests to fake AI and developer tools. Open data, CC BY 4.0. | [Hugging Face](https://huggingface.co/datasets/firstlightdog/bearbuilds-honeynet) · [DOI](https://doi.org/10.5281/zenodo.24705488) |
| [New VPS? Do this.](https://github.com/beartester34/new-vps-do-this) | Step-by-step hardening for a fresh Ubuntu, Debian or Rocky/Alma VPS, based on what the honeypot saw. | |
| [My first preprint](https://doi.org/10.5281/zenodo.24439010) | Can a language model tell which dog owner reported doing what? | Zenodo |
| [First Light Dog](https://firstlightdog.com/) | Guides for owners of diabetic dogs in India. | |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-dark.svg">
  <img alt="Daily requests to four emulated AI and developer services from 31 Oct to 28 Nov 2026: Ollama 24,333, Kubernetes API 12,161, Docker Engine API 5,268, MCP server 369." src="https://raw.githubusercontent.com/beartester34/bearbuilds-honeynet/main/assets/hero-ai-traps-light.svg">
</picture>
<sub>From the honeynet: daily requests to four of the fake AI and developer tools, 31 Oct to 28 Nov 2026.</sub>

## Recent fixes

- **[Inspect #6834](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834)** (merged) — model grading with custom instructions counted "GRADE: Cannot determine" as correct.
- **[Opik #9777](https://github.com/comet-ml/opik/pull/9777)** (merged) — G-Eval failed to read its reason when the JSON came wrapped.
- **[control-arena #970](https://github.com/UKGovernmentBEIS/control-arena/pull/970)** (open) — a score ratio was read as its denominator, so 11/10 was recorded as 10.
- **[lm-evaluation-harness #4684](https://github.com/EleutherAI/lm-evaluation-harness/pull/4684)** (open) — GSM8K majority votes split "1,000" and "1000".

[All 33 pull requests and the bug reports →](CONTRIBUTIONS.md) · [CV (JSON)](resume.json)

## Work with me

**I'm open to remote roles and contracts** in AI evaluation, verifying AI-written code, full-stack web development, technical SEO and data engineering. I also welcome research collaborations on LLM evaluation and threat analysis. [Get in touch →](https://sunny.firstlightdog.com/contact/)

### How Cooper led me into AI research

When my Labrador, Cooper, was diagnosed with diabetes, I built [First Light Dog](https://firstlightdog.com/) for other owners in India. Reading their discussions led to my [first preprint](https://doi.org/10.5281/zenodo.24439010), where I tested whether a language model could tell which owner reported doing what.

<p align="center">
  <img src="cooper.png" alt="Sunny with his Labrador, Cooper" width="240"><br>
  <sub>With Cooper, the reason I started First Light Dog.</sub>
</p>
