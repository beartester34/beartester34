# Open-source contributions

Bugs I found and fixes I sent to LLM-evaluation, AI-safety, research and infrastructure projects. Most fixes start with an issue that shows the bug; code fixes come with a test.

**93 pull requests and 80 bug reports across 64 projects.**

## Pull requests

| Project | Area | What was wrong | Pull request | Status |
|---|---|---|---|---|
| UK AI Security Institute, control-arena | AI safety | A ratio's denominator was read as the score (11/10 recorded as 10) | [#970](https://github.com/UKGovernmentBEIS/control-arena/pull/970) | Under review |
| UK AI Security Institute, control-arena | AI safety | git_diff_monitor crashed on "8/10" and accepted out-of-range scores | [#971](https://github.com/UKGovernmentBEIS/control-arena/pull/971) | Under review |
| DeepEval | LLM evaluation | Strict-mode judge accepted off-scale scores | [#3773](https://github.com/confident-ai/deepeval/pull/3773) | Under review |
| DeepEval | LLM evaluation | User task not found when the assistant speaks first | [#3825](https://github.com/confident-ai/deepeval/pull/3825) | Merged |
| Ragas | LLM evaluation | Numeric and ranking metrics accepted judge scores outside the allowed range | [#3151](https://github.com/vibrantlabsai/ragas/pull/3151) | Under review |
| Ragas | LLM evaluation | Concurrent judge calls sent each other's number of completions | [#3167](https://github.com/vibrantlabsai/ragas/pull/3167) | Under review |
| Ragas | Test-set generation | Single-hop questions all came from the first document | [#3166](https://github.com/vibrantlabsai/ragas/pull/3166) | Under review |
| Ragas | Test-set generation | Email extractor regex slowed down badly on long input | [#3170](https://github.com/vibrantlabsai/ragas/pull/3170) | Under review |
| TruLens | LLM evaluation | Agreement grade read on the wrong scale | [#3105](https://github.com/truera/trulens/pull/3105) | Merged |
| TruLens | LLM evaluation | Agreement prompt sent unfilled; empty answers scored 1.0 | [#3107](https://github.com/truera/trulens/pull/3107) | Under review |
| TruLens | LLM evaluation | Agreement check asked for its reference answer without the question | [#3111](https://github.com/truera/trulens/pull/3111) | Merged |
| TruLens | LLM evaluation | Groundedness dropped an answer that was just a number | [#3114](https://github.com/truera/trulens/pull/3114) | Merged |
| Opik | LLM evaluation | G-Eval reason parsing failed on wrapped JSON | [#9777](https://github.com/comet-ml/opik/pull/9777) | Merged |
| LangChain openevals | LLM evaluation | JSON-match rubric schema missing required fields | [#330](https://github.com/langchain-ai/openevals/pull/330) | Under review |
| Braintrust autoevals | LLM evaluation | ExactMatch docs gave the wrong key-order result | [#285](https://github.com/braintrustdata/autoevals/pull/285) | Under review |
| W&B Weave | ML tooling | Summarisation scorer crashed on empty output | [#8115](https://github.com/wandb/weave/pull/8115) | Under review |
| Haystack | LLM evaluation | Faithfulness evaluator didn't validate statement scores | [#13978](https://github.com/deepset-ai/haystack/pull/13978) | Closed |
| LiteLLM | AI gateway | Azure server errors skipped the configured retries | [#54864](https://github.com/BerriAI/litellm/pull/54864) | Under review |
| bunny.net Token Authentication | CDN tooling | Node.js signer sorted parameters differently from the other signers | [#25](https://github.com/BunnyWay/BunnyCDN.TokenAuthentication/pull/25) | Under review |
| bunny.net Token Authentication | CDN tooling | README had the signing message order wrong | [#26](https://github.com/BunnyWay/BunnyCDN.TokenAuthentication/pull/26) | Under review |
| bunny.net Terraform provider | Infrastructure | Secret attributes not marked sensitive | [#108](https://github.com/BunnyWay/terraform-provider-bunnynet/pull/108) | Merged |
| sbi | Statistics | z-scoring bug with independent priors | [#2226](https://github.com/sbi-dev/sbi/pull/2226) | Merged |
| UK AI Security Institute, Inspect | AI safety | Model grading with custom instructions scored non-grade verdicts like "GRADE: Cannot determine" as correct | [#6834](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6834) | Merged |
| Evidently | LLM evaluation | ContextRelevance put scores on the wrong rows when the index was unsorted or had duplicates | [#2008](https://github.com/evidentlyai/evidently/pull/2008) | Under review |
| TruLens | LLM evaluation | Few-shot examples were dropped when the default system prompt was used | [#3121](https://github.com/truera/trulens/pull/3121) | Merged |
| CrewAI | AI agents | ReAct prompts showed optional tool arguments as required | [#9971](https://github.com/crewAIInc/crewAI/pull/9971) | Under review |
| EleutherAI lm-evaluation-harness | LLM evaluation | GSM8K self-consistency voted on raw answers ("1,000" vs "1000"); adds normalized variants | [#4684](https://github.com/EleutherAI/lm-evaluation-harness/pull/4684) | Under review |
| Opik | LLM evaluation | Streamed Azure OpenAI traces lost their model, id and created | [#9890](https://github.com/comet-ml/opik/pull/9890) | Merged |
| Giskard | LLM evaluation | SemanticSimilarity check didn't return ERROR for collection inputs | [#3013](https://github.com/Giskard-AI/giskard-oss/pull/3013) | Under review |
| CrewAI | AI agents | A bare None in ReAct tool input reached the tool as the text "None" | [#9990](https://github.com/crewAIInc/crewAI/pull/9990) | Under review |
| Hugging Face lighteval | LLM evaluation | Swiss legal and MixEval judges misread integer and multi-digit verdicts | [#1547](https://github.com/huggingface/lighteval/pull/1547) | Under review |
| Ragas | LLM evaluation | DataCompyScore failed with datacompy 1.0 and later | [#3185](https://github.com/vibrantlabsai/ragas/pull/3185) | Under review |
| Snowflake Snowpark | Data tooling | Local testing overflowed integers for ShortType and ByteType | [#4570](https://github.com/snowflakedb/snowpark-python/pull/4570) | Under review |
| awesome-honeypots | — | Add Bear Builds Honeynet dataset under Data Tools | [#187](https://github.com/paralax/awesome-honeypots/pull/187) | Under review |
| awesome-threat-intelligence | — | Add Bear Builds Honeynet to Sources | [#530](https://github.com/hslatman/awesome-threat-intelligence/pull/530) | Under review |
| apd-core | — | Add Bear Builds Honeynet under CyberSecurity | [#1295](https://github.com/awesomedata/apd-core/pull/1295) | Under review |
| awesome-mcp-security | — | Add Bear Builds Honeynet (MCP honeypot data) to Other Useful Resources | [#493](https://github.com/Puliczek/awesome-mcp-security/pull/493) | Closed |
| awesome-security-hardening | — | Add New VPS? Do this. under GNU/Linux | [#230](https://github.com/decalage2/awesome-security-hardening/pull/230) | Under review |
| control-arena | — | fix(bigcodebench): stop submitted code forging scorer results | [#990](https://github.com/UKGovernmentBEIS/control-arena/pull/990) | Under review |
| trulens | — | fix(feedback): strip echoed '0 or 1' and bracketed scales from ratings | [#3126](https://github.com/truera/trulens/pull/3126) | Under review |
| trulens | — | fix(feedback): keep literal braces in custom criteria and instructions | [#3128](https://github.com/truera/trulens/pull/3128) | Under review |
| trulens | — | fix(feedback): keep COT markers in user text out of the template swap | [#3130](https://github.com/truera/trulens/pull/3130) | Under review |
| trulens | — | fix(feedback): pair list arguments by position under ZIP in OTEL feedback calls | [#3132](https://github.com/truera/trulens/pull/3132) | Under review |
| trulens | — | fix(litellm): keep non-JSON replies whole in LiteLLM reasoning sanitizer | [#3134](https://github.com/truera/trulens/pull/3134) | Merged |
| trulens | — | fix(benchmark): keep chunk scores in chunk order and confidences aligned | [#3136](https://github.com/truera/trulens/pull/3136) | Merged |
| trulens | — | fix(cortex): drop the reasoning_effort argument Cortex does not accept | [#3138](https://github.com/truera/trulens/pull/3138) | Merged |
| trulens | — | fix(dashboard): compare only each metric's own columns when metric names share a prefix | [#3140](https://github.com/truera/trulens/pull/3140) | Under review |
| falcon-mcp | — | fix(modules/discover): group caller filter inside the entity_type scope | [#607](https://github.com/CrowdStrike/falcon-mcp/pull/607) | Under review |
| mcp-neo4j | — | cypher: reject LOAD CSV in read-only mode | [#309](https://github.com/neo4j-contrib/mcp-neo4j/pull/309) | Under review |
| securedrop-workstation | — | Keep sd-workstation catch-all denies during the 2.0.0 upgrade | [#2033](https://github.com/freedomofpress/securedrop-workstation/pull/2033) | Merged |
| trulens | — | fix(dashboard): compare filter columns directly instead of with eval() | [#3150](https://github.com/truera/trulens/pull/3150) | Merged |
| dangerzone | — | Keep the original document when archiving it and writing the safe PDF to the same path | [#1628](https://github.com/freedomofpress/dangerzone/pull/1628) | Under review |
| promptfoo | LLM evaluation | Portable Gemini OpenAI tool definitions were rejected when they set function.strict | [#12806](https://github.com/promptfoo/promptfoo/pull/12806) | Merged |
| promptfoo | — | fix(providers): pass custom nunjucks filters in simulated-user | [#12808](https://github.com/promptfoo/promptfoo/pull/12808) | Under review |
| promptfoo | — | fix(security): redact ElevenLabs xi_api_key in debug logs | [#12809](https://github.com/promptfoo/promptfoo/pull/12809) | Merged |
| evalscope | — | fix(benchmarks): read bold ANSWER lines in DROP, VQAv2 and SLAKE | [#2327](https://github.com/modelscope/evalscope/pull/2327) | Merged |
| evalscope | — | fix(perf): exclude fully failed runs from SLA percentile and TPOT metrics | [#2329](https://github.com/modelscope/evalscope/pull/2329) | Merged |
| evalscope | — | fix(air-bench): read only a standalone choice letter after "answer" | [#2331](https://github.com/modelscope/evalscope/pull/2331) | Closed |
| promptfoo | — | fix(providers): scope xAI video download headers | [#12812](https://github.com/promptfoo/promptfoo/pull/12812) | Under review |
| nginx | — | HTTP/3: reject empty header field names | [#2090](https://github.com/nginx/nginx/pull/2090) | Under review |
| nginx-tests | — | Tests: added HTTP/3 test for empty header name | [#215](https://github.com/nginx/nginx-tests/pull/215) | Under review |
| arcade-mcp | — | fix(arcade-core): pass a tool argument named `context` to the tool instead of failing the call | [#1070](https://github.com/ArcadeAI/arcade-mcp/pull/1070) | Under review |
| arcade-mcp | — | fix(arcade-tdk): read a Unix-time `x-ratelimit-reset` as the time left until the reset | [#1072](https://github.com/ArcadeAI/arcade-mcp/pull/1072) | Under review |
| .github | — | SECURITY.md lists a mailbox that no longer accepts reports | [#121](https://github.com/cloudflare/.github/pull/121) | Under review |
| OSWorld | — | fix(agents): parse accessibility-tree geometry without eval() | [#737](https://github.com/xlang-ai/OSWorld/pull/737) | Merged |
| OSWorld | — | fix(metrics): reject unsafe tar members in compare_archive | [#738](https://github.com/xlang-ai/OSWorld/pull/738) | Merged |
| weave | — | fix(weave): keep model output and other scores when one scorer raises | [#8128](https://github.com/wandb/weave/pull/8128) | Under review |
| adk-python | — | fix(artifacts): keep GcsArtifactService scopes separate when ids contain '/' | [#8538](https://github.com/google/adk-python/pull/8538) | Under review |
| awesome-mcp-security | — | Add MCP honeypot write-up (A year of running a honeypot, five weeks of MCP) | [#525](https://github.com/Puliczek/awesome-mcp-security/pull/525) | Merged |
| PrestaShop | — | Enforce virtual product download limits atomically | [#43781](https://github.com/PrestaShop/PrestaShop/pull/43781) | Under review |
| httpd | — | mod_rewrite: Compare RewriteCond integers of any magnitude | [#1196](https://github.com/apache/httpd/pull/1196) | Under review |
| fprime | — | CfdpManager: answer a Class 2 EOF (cancel) with a FIN | [#6477](https://github.com/nasa/fprime/pull/6477) | Merged |
| zstd | — | Cap hashLog and ldmHashLog on 32-bit so table sizes fit in size_t | [#5136](https://github.com/meta/zstd/pull/5136) | Under review |
| ghidra | — | YAFFS2: read each data page of a file from its own offset | [#10421](https://github.com/NationalSecurityAgency/ghidra/pull/10421) | Merged |
| ghidra | — | CompLzss: probe for 'comp' then 'lzss', the order the header uses | [#10422](https://github.com/NationalSecurityAgency/ghidra/pull/10422) | Merged |
| ghidra | — | CramFS: keep all 26 bits of the inode offset field | [#10423](https://github.com/NationalSecurityAgency/ghidra/pull/10423) | Merged |
| ghidra | — | MzLoader: e_cblp of 0 means the last page is full | [#10424](https://github.com/NationalSecurityAgency/ghidra/pull/10424) | Merged |
| ghidra | — | YAFFS2: shift file_size_high into the upper 32 bits of the file size | [#10425](https://github.com/NationalSecurityAgency/ghidra/pull/10425) | Merged |
| Apache Struts | Web framework | Rejected cookies and JSON values were logged with their value, so session and login tokens could reach application logs (WW-5906) | [#2222](https://github.com/apache/struts/pull/2222) | Merged |
| numbat | — | fix(hook): map Kiro v3 read_file to file.read | [#122](https://github.com/perplexityai/numbat/pull/122) | Under review |
| inspect_swe | — | fix: MCP server credentials readable by the agent in claude_code, gemini_cli, kimi_code and opencode | [#318](https://github.com/meridianlabs-ai/inspect_swe/pull/318) | Under review |
| router | — | fix(proxy): refuse Codex image requests when openai is excluded | [#2933](https://github.com/weave-os/router/pull/2933) | Under review |
| github-mcp-server | — | fix: limit resource completions to enabled resource templates | [#4071](https://github.com/github/github-mcp-server/pull/4071) | Under review |
| inspect_ai | — | fix: keep MCP server credentials passed to a task, solver or scorer out of eval logs | [#7302](https://github.com/UKGovernmentBEIS/inspect_ai/pull/7302) | Under review |
| legacy2mcp | — | Fix Oracle table tools failing at startup with ORA-01745 | [#227](https://github.com/OWASP/legacy2mcp/pull/227) | Merged |
| mcp | — | fix(mssql-mcp-server): wrap driver error text in the untrusted-data boundary | [#5301](https://github.com/awslabs/mcp/pull/5301) | Under review |
| mcp | — | fix(oracle-mcp-server): wrap driver error text in the untrusted-data boundary | [#5302](https://github.com/awslabs/mcp/pull/5302) | Under review |
| mcp | — | fix(dynamodb-mcp-server): reject key delimiter in generated key field values | [#5303](https://github.com/awslabs/mcp/pull/5303) | Under review |
| mcp | — | fix(aws-api-mcp-server): refuse calls when the security policy file fails to load | [#5307](https://github.com/awslabs/mcp/pull/5307) | Under review |
| mcp | — | fix(billing-cost-management-mcp-server): store session database in a private per-user directory | [#5312](https://github.com/awslabs/mcp/pull/5312) | Under review |
| .github | — | SECURITY.md: say that email reports are forwarded to HackerOne | [#20](https://github.com/vercel/.github/pull/20) | Under review |
| orca | — | fix(mcp-servers): answer a shared MCP session only to the relay owner that opened it | [#69788](https://github.com/stablyai/orca/pull/69788) | Closed |
| securedrop-workstation | — | Move qubes.USB denies to 60- so they sort after usb-proxy's 50- allows | [#2077](https://github.com/freedomofpress/securedrop-workstation/pull/2077) | Under review |

## Bugs reported (selected)

| Project | Area | What was wrong | Issue |
|---|---|---|---|
| pip | Python packaging | Hashes given on several lines for one package are checked inconsistently; the result depends on line order (under discussion) | [#14486](https://github.com/pypa/pip/issues/14486) |
| UK AI Security Institute, Inspect | AI safety | model_graded_qa with custom instructions read "GRADE: Cannot determine" as correct | [#6819](https://github.com/UKGovernmentBEIS/inspect_ai/issues/6819) |
| Giskard | LLM evaluation | FnCheck / from_fn raised TypeError when a check returned a NumPy boolean | [#3005](https://github.com/Giskard-AI/giskard-oss/issues/3005) |
| EleutherAI lm-evaluation-harness | LLM evaluation | gsm8k majority vote counted invalid answers and split "1,000" from "1000" | [#4678](https://github.com/EleutherAI/lm-evaluation-harness/issues/4678) |
| CrewAI | AI agents | A `None` tool argument reached the tool as the text "None" | [#9879](https://github.com/crewAIInc/crewAI/issues/9879) |
| CrewAI | AI agents | Tool instructions showed optional arguments as required | [#9882](https://github.com/crewAIInc/crewAI/issues/9882) |
| Snowflake Snowpark | Data tooling | Local testing gave wrong results for DATEDIFF, MOD, SMALLINT and decimals | [#4561](https://github.com/snowflakedb/snowpark-python/issues/4561), [#4562](https://github.com/snowflakedb/snowpark-python/issues/4562), [#4563](https://github.com/snowflakedb/snowpark-python/issues/4563), [#4564](https://github.com/snowflakedb/snowpark-python/issues/4564) |
| Cloudflare workers-sdk | Developer tooling | `wrangler dev` ignored edits to `.dev.vars` while running | [#17157](https://github.com/cloudflare/workers-sdk/issues/17157) |

## Bugs other contributors also fixed

After I reported these, maintainers or other contributors opened their own fixes too. Three have been merged; the rest are still under review alongside mine.

- **Snowflake Snowpark** [#4562](https://github.com/snowflakedb/snowpark-python/issues/4562): MOD/`%` in local testing now matches Snowflake's truncated remainder for negative numbers. Fixed in [#4612](https://github.com/snowflakedb/snowpark-python/pull/4612) by a Snowflake engineer (merged 8 Dec 2026).
- **Snowflake Snowpark** [#4561](https://github.com/snowflakedb/snowpark-python/issues/4561): DATEDIFF in local testing counted elapsed time instead of date/time boundaries (e.g. 59 instead of 60 minutes). Fix in [#4616](https://github.com/snowflakedb/snowpark-python/pull/4616) by another contributor, using the boundary-based calculation I proposed (credited in the PR).
- **Giskard** [#3005](https://github.com/Giskard-AI/giskard-oss/issues/3005): fixed in [#3006](https://github.com/Giskard-AI/giskard-oss/pull/3006) by another contributor (merged).
- **Giskard** [#3002](https://github.com/Giskard-AI/giskard-oss/issues/3002): another fix in [#3003](https://github.com/Giskard-AI/giskard-oss/pull/3003); mine is [#3013](https://github.com/Giskard-AI/giskard-oss/pull/3013).
- **Ragas** [#3184](https://github.com/vibrantlabsai/ragas/issues/3184): another fix in [#3187](https://github.com/vibrantlabsai/ragas/pull/3187); mine is [#3185](https://github.com/vibrantlabsai/ragas/pull/3185).
- **Hugging Face lighteval** [#1543](https://github.com/huggingface/lighteval/issues/1543): another fix in [#1544](https://github.com/huggingface/lighteval/pull/1544); mine is [#1547](https://github.com/huggingface/lighteval/pull/1547).
- **EleutherAI lm-evaluation-harness** [#4678](https://github.com/EleutherAI/lm-evaluation-harness/issues/4678): another fix in [#4679](https://github.com/EleutherAI/lm-evaluation-harness/pull/4679); mine is [#4684](https://github.com/EleutherAI/lm-evaluation-harness/pull/4684).
- **DeepEval** [#3822](https://github.com/confident-ai/deepeval/issues/3822): another contributor also opened [#3826](https://github.com/confident-ai/deepeval/pull/3826); mine, [#3825](https://github.com/confident-ai/deepeval/pull/3825), was the one merged and closed the issue.
- **CrewAI** [#9882](https://github.com/crewAIInc/crewAI/issues/9882): another fix in [#9887](https://github.com/crewAIInc/crewAI/pull/9887); mine is [#9971](https://github.com/crewAIInc/crewAI/pull/9971).
- **CrewAI** [#9879](https://github.com/crewAIInc/crewAI/issues/9879): another fix in [#9889](https://github.com/crewAIInc/crewAI/pull/9889); mine is [#9990](https://github.com/crewAIInc/crewAI/pull/9990).
- **LiteLLM** [#54860](https://github.com/BerriAI/litellm/issues/54860): another fix in [#54863](https://github.com/BerriAI/litellm/pull/54863); mine is [#54864](https://github.com/BerriAI/litellm/pull/54864).
- **TruLens** [#3119](https://github.com/truera/trulens/issues/3119): fix in [#3120](https://github.com/truera/trulens/pull/3120) by another contributor (merged); my [#3121](https://github.com/truera/trulens/pull/3121) fixes a related bug on the template path (also merged).
- **W&B Weave** [#8116](https://github.com/wandb/weave/issues/8116): fix in [#8117](https://github.com/wandb/weave/pull/8117) by another contributor.

Security research: responsible vulnerability disclosures through HackerOne and directly to vendor security teams. No details are shared while fixes are pending.

Credited disclosures (write-ups in [My security fixes](https://github.com/beartester34/security-fixes)):

- **TruLens** (LLM evaluation): reported privately that the groundedness trivial-statement filter ran the LLM judge's reply through `eval()`, so a reply from an untrusted judge endpoint could run code on the evaluating machine. Fixed in TruLens 2.17.2 ([#3197](https://github.com/truera/trulens/pull/3197)) and credited in the [release notes](https://github.com/truera/trulens/releases/tag/trulens-2.17.2). [Write-up](https://github.com/beartester34/security-fixes/blob/main/2026/trulens-groundedness-judge-reply-eval.md).
- **Upstash Context7** (ctx7 CLI): reported privately that `setup`/`remove --project` could write or delete files outside the project. Fixed in ctx7 0.13.2 and credited in the [release notes](https://github.com/upstash/context7/releases/tag/ctx7%400.13.2). [Write-up](https://github.com/beartester34/security-fixes/blob/main/2026/context7-ctx7-project-symlinks.md).

Last updated: 16 December 2026.
