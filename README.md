# Awesome AI Paper Writing Prompts

**[English prompts](paper-writing-en/references/PROMPTS.md)** · **[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · [Bilingual index](paper-writing-en/references/PROMPTS.md#prompt-index) · [한국어 안내](README.ko.md)

**63 prompts in English and Korean** for researchers preparing papers for CVPR, ICCV, AAAI, NeurIPS, ICLR and ICML. Each ID has the same task, inputs and sources in both editions. Choose the language for feedback. Both editions can suggest English manuscript text when requested and permitted.

**[Install and use skills in Claude Code or Codex CLI](#install-and-use-skills)** · [Copy prompts manually](#copy-prompts-manually)

**[Model recommendations](#chatgpt-model-recommendations)** · [Research findings](#what-the-studies-measured)

## Pick a task

| What you have | Start here | What to check |
|---|---|---|
| A short list of related papers | [A9 · Prior work](paper-writing-en/references/PROMPTS.md#a9-verify-what-prior-work-actually-did) | Did the authors mention a method, implement it or isolate its effect? |
| Baseline results from different papers | [A10 · Fair comparisons](paper-writing-en/references/PROMPTS.md#a10-check-baseline-comparisons-and-checkpoint-selection) | Which rows share a split, training budget and checkpoint selection rule? |
| A figure and an abstract | [B15 · Figure-first reading](paper-writing-en/references/PROMPTS.md#b15-check-what-readers-learn-from-the-figures-alone) | What can a reader infer from the figure and caption alone? |
| A coauthor’s draft | [C8 · Editing](paper-writing-en/references/PROMPTS.md#c8-separate-grammar-errors-from-venue-requirements) | Which changes are required by the venue, and which are matters of style? |
| A robustness table | [D12 · Accuracy and performance drop](paper-writing-en/references/PROMPTS.md#d12-compare-accuracy-under-corruption-and-the-drop-from-clean-accuracy) | Does higher accuracy on corrupted inputs also mean a smaller drop? |
| Paired measurements | [B6 · Analyze results](paper-writing-en/references/PROMPTS.md#b6-analyze-experimental-results) | Does omitting any single pair reverse the mean difference? |
| An updated experiment | [D15 · Trace each number](paper-writing-en/references/PROMPTS.md#d15-build-a-table-to-trace-and-recalculate-reported-numbers) | Which cells, captions and claims need rechecking even where the number never appears? |
| Reviewer questions on your paper | [E9 · Rebuttal evidence](paper-writing-en/references/PROMPTS.md#e9-check-which-evidence-the-rebuttal-may-include) | What evidence does the venue allow at this stage? |

## Install and use skills

Each language is one skill with all 63 prompt IDs. The examples use [paper-writing-en](paper-writing-en/SKILL.md) for English feedback. For Korean, replace `paper-writing-en` with [paper-writing-ko](paper-writing-ko/SKILL.md) in the installation and invocation commands. You can install both. Keep `SKILL.md` and `references/PROMPTS.md` together inside each skill folder.

### Choose where to install

Use the personal directory to work on multiple papers or the project directory to limit the skill to one manuscript repository. Pick one scope per language and tool to avoid duplicates.

| Local tool | All your projects | One project, relative to its root | Type in the agent chat |
|---|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | `/paper-writing-en` |
| [Codex CLI](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `.agents/skills/` | `$paper-writing-en` |

**macOS, Linux or WSL · personal install**

With Git and your chosen tool installed, run this once in a terminal. If you already have a clone, use its absolute path in the commands below.

```bash
git clone https://github.com/jellysunfly/awesome-ai-paper-writing-prompts.git "$HOME/awesome-ai-paper-writing-prompts"
```

For **Claude Code**, link the skill folder.

```bash
mkdir -p "$HOME/.claude/skills"
ln -s "$HOME/awesome-ai-paper-writing-prompts/paper-writing-en" "$HOME/.claude/skills/"
```

For **Codex CLI**, link it here.

```bash
mkdir -p "$HOME/.agents/skills"
ln -s "$HOME/awesome-ai-paper-writing-prompts/paper-writing-en" "$HOME/.agents/skills/"
```

**Windows or a project-only install · copy the folder**

Clone the repository or extract its GitHub ZIP. Create the destination from the table and copy the entire `paper-writing-en` folder directly into it. In Windows Explorer, use `%USERPROFILE%\.claude\skills\` or `%USERPROFILE%\.agents\skills\` for a personal install. For example, a project install for Codex puts `SKILL.md` at `.agents/skills/paper-writing-en/SKILL.md` in your manuscript repository. For a CLI running in WSL, use the Linux paths above.

### Run a skill

Open your manuscript folder in a terminal and start `claude` or `codex`. Enter `/skills` in the agent to check that `paper-writing-en` appears. **Paste the following examples into the agent chat**, where `/` or `$` selects the skill and the ID selects a task. The skill reads P0 automatically.

**Claude Code** — try this without any files.

```text
/paper-writing-en D12 Diagnose this claim under identical evaluation conditions. Clean and corrupted accuracy (%) are A=(90,70) and B=(95,72). Did B improve corrupted accuracy and reduce the drop?
```

**Codex CLI** — try the same check.

```text
$paper-writing-en D12 Diagnose this claim under identical evaluation conditions. Clean and corrupted accuracy (%) are A=(90,70) and B=(95,72). Did B improve corrupted accuracy and reduce the drop?
```

| Method | Clean accuracy | Corrupted accuracy | Drop |
|---|---:|---:|---:|
| A | 90% | 70% | 20 pp |
| B | 95% | 72% | 23 pp |

Accuracy on corrupted inputs rose by **2 percentage points**. The drop grew from **20 to 23 percentage points**, so the second claim is false.

**With your own files** — replace the paths with files the agent is allowed to read. Check the venue’s AI and confidentiality rules first.

```text
/paper-writing-en C8 Review the abstract in main.tex. Separate grammar errors from ambiguous claims. Preserve LaTeX and show suggested edits only. Leave files unchanged.
```

```text
$paper-writing-en D15 Trace the numbers in Table 2 of main.tex to results.csv. Flag mismatched denominators and unverified claims. Leave files unchanged.
```

### Update or troubleshoot

The four-day repository check does not update your local machine. For the linked setup above, keep the clone in place and run this in a terminal to fetch updates.

```bash
git -C "$HOME/awesome-ai-paper-writing-prompts" pull --ff-only
```

For a copied installation, back up local edits and copy the updated skill folder again. If the skill is missing, check that the language folder sits directly under `skills/` and contains both files. Run `/reload-skills` in Claude Code or restart Codex, then check `/skills` again.

## Copy prompts manually

Copy [P0](paper-writing-en/references/PROMPTS.md#p0-ground-rules) and one task into a chat, then fill in the braces. Or run these commands at the root of the cloned collection with Python 3.9+ to print the prompts locally. No API key is needed.

```bash
python3 tools/manage.py list --lang en
python3 tools/manage.py prompt D12 --lang en
python3 tools/manage.py prompt D12 --lang ko
```

Omitting `--lang` keeps the original Korean default. For a second block, use `python3 tools/manage.py prompt D4 --lang en --block 2` and follow the instructions in D4.

## ChatGPT model recommendations

**Practical recommendations · 2026-12-31**

Start with **GPT-6.3 Astra on High** for a full draft and **GPT-6.2 Sol on Medium** for a language edit. We favor Astra for comparing several sources and Sol for quick edits with a narrow scope. The [studies below](#what-the-studies-measured) did not compare these settings or test our prompts.

| Task | Suggested model | Reasoning level | Prompts |
|---|---|---|---|
| Screen ideas and check novelty | GPT-6.3 Astra | Extra High | [A5](paper-writing-en/references/PROMPTS.md#a5-screen-a-research-idea) · [A6](paper-writing-en/references/PROMPTS.md#a6-test-a-novelty-claim) |
| Design experiments and compare baselines | GPT-6.3 Astra | Extra High | [A3](paper-writing-en/references/PROMPTS.md#a3-audit-the-experiment-plan) · [A10](paper-writing-en/references/PROMPTS.md#a10-check-baseline-comparisons-and-checkpoint-selection) |
| Organize claims and outline the paper | GPT-6.3 Astra | High | [A1](paper-writing-en/references/PROMPTS.md#a1-build-the-argument-and-claim-table) · [A8](paper-writing-en/references/PROMPTS.md#a8-outline-the-paper-and-budget-pages) |
| Draft the abstract and introduction | GPT-6.3 Astra | High | [B2](paper-writing-en/references/PROMPTS.md#b2-draft-the-abstract) · [B3](paper-writing-en/references/PROMPTS.md#b3-write-the-introduction) |
| Synthesize related work | GPT-6.3 Astra | High | [B4](paper-writing-en/references/PROMPTS.md#b4-synthesize-related-work) |
| Check methods, equations and proofs | GPT-6.3 Astra | Extra High | [B5](paper-writing-en/references/PROMPTS.md#b5-write-or-review-the-method-section) · [D11](paper-writing-en/references/PROMPTS.md#d11-check-proofs) |
| Translate Korean into English | GPT-6.2 Sol | Medium | [C1](paper-writing-en/references/PROMPTS.md#c1-translate-a-korean-draft-into-english) |
| Polish English and flag ambiguities | GPT-6.2 Sol | Medium | [C2](paper-writing-en/references/PROMPTS.md#c2-polish-english-prose) · [C8](paper-writing-en/references/PROMPTS.md#c8-separate-grammar-errors-from-venue-requirements) |
| Interpret results and robustness | GPT-6.3 Astra | Extra High | [B6](paper-writing-en/references/PROMPTS.md#b6-analyze-experimental-results) · [D12](paper-writing-en/references/PROMPTS.md#d12-compare-accuracy-under-corruption-and-the-drop-from-clean-accuracy) |
| Review your draft and verify revisions (D5 block 2) | GPT-6.3 Astra | Highest available (Pro where offered) | [D5](paper-writing-en/references/PROMPTS.md#d5-run-a-mock-peer-review) · [D6](paper-writing-en/references/PROMPTS.md#d6-test-the-strongest-case-for-rejection) |
| Audit numbers, citations, contemporaneous work (D4 block 2) and claims | GPT-6.3 Astra | Extra High | [D3](paper-writing-en/references/PROMPTS.md#d3-audit-numbers-and-comparative-claims) · [D4](paper-writing-en/references/PROMPTS.md#d4-audit-citations-and-find-missing-references) · [D13](paper-writing-en/references/PROMPTS.md#d13-find-overclaims-in-the-abstract-and-conclusion) · [D15](paper-writing-en/references/PROMPTS.md#d15-build-a-table-to-trace-and-recalculate-reported-numbers) |
| Plan and draft a rebuttal | GPT-6.3 Astra | Extra High | [E1](paper-writing-en/references/PROMPTS.md#e1-analyze-the-reviews) · [E9](paper-writing-en/references/PROMPTS.md#e9-check-which-evidence-the-rebuttal-may-include) · [E2](paper-writing-en/references/PROMPTS.md#e2-write-a-rebuttal) |

### How to choose a setting

According to the [OpenAI model guide](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt) and [release notes](https://help.openai.com/en/articles/6825453-chatgpt-release-notes), options vary by plan and workspace. Select the model by name, then check the reasoning level. Moving the default slider can switch models. With separate Chat and Work tabs, look for GPT-6.3 Astra in Work. In the combined picker on ChatGPT Pro, the Default slider’s **Pro** level selects GPT-6.3 Astra at its highest effort. **6 Pro** in a separate Chat tab selects GPT-6 Pro. If a suggested level is missing, use the closest one offered for your model.

**Official product information · checked 2026-12-31.** OpenAI announced GPT-6.3 Astra for eligible Plus, Pro, Business, Enterprise and Edu accounts on December 11. Check the selection in the message box for the current conversation. With separate tabs, the Plus Work default may show only Light or Medium for Astra. Select the model by name to check for High or Extra High. Workspace roles can limit the choices. Free and Go offer per-message thinking controls. The top setting labeled Pro on ChatGPT Pro is called Ultra in Codex. [API release notes](https://help.openai.com/en/articles/9624314-model-release-notes) cover a separate interface. Record the model, level, interface and date you actually used.

The December 23 [retirement notice](https://help.openai.com/en/articles/6825453-chatgpt-release-notes) covers GPT-5.6 Sol in Chat and GPT-5.6 Sol and Terra in Work for affected paid accounts, with exceptions. Check the model again in reopened conversations. This change did not retire the API models.

### Practical cautions by model

- **GPT-6.3 Astra** — Give it the relevant tables, protocol and source passages. Ask for the exact row or equation behind each concern. After a rerun, use D15 to check claims such as “always wins” against each condition. For a mock review, start a fresh chat and request a diagnosis before any rewrite. Compare the original and revised evidence before inspecting score changes. Check citations against the original papers and avoid treating a mock score as an acceptance probability.
- **GPT-6.2 Sol** — For translation or polishing, supply a glossary and ask for edits that preserve claim strength. Separate polishing from mock review. Flag missing qualifications and newly asserted experiments. Compare numbers, units, negations, LaTeX and citation keys with the original. If the text leaves a unit ambiguous, have the model ask whether the author means a relative change of 2% or an absolute gain of 2 percentage points.

Before drafting or translating, check the [venue rules for your year and track](paper-writing-en/references/PROMPTS.md#venue-policies). Use only material you have permission to share.

## What the studies measured

**Research findings · checked 2026-12-31**

The results below apply to the named model versions and test conditions. We found no independent head-to-head test of GPT-6.3 Astra and GPT-6.2 Sol on the same AI conference manuscripts at the recommended reasoning levels.

| Study and setting | Reported result | Limit of the comparison |
|---|---|---|
| **Writing** · Miyai et al., [PaperRecon](https://arxiv.org/html/2604.01128v2), ICLR 2027, v2, Table 4. Codex reconstructed 72 papers from supplied materials. | With a more detailed research overview, GPT-5.6-terra’s content coverage rose from **3.54 to 3.71** on a 5-point scale. Contradictory claims fell from **1.9 to 1.5** per paper. | This comparison varied the input brief for a fixed model. Scores came from automated evaluation of reconstructed papers. |
| **Revising dependent claims** · Garvin Kruthof, [EditPropBench](https://arxiv.org/html/2605.02083v2), preprint v2, §5.1 and Appendix D. The hard subset covered 461 implicit or free-form cases in 89 synthetic manuscripts. | For the system labeled `opus`, the fraction of required downstream updates made correctly (ERA) was **0.705** for direct editing and **0.555** for planning then editing. | Appendix G identifies the direct run as `claude-opus-4-7`. The AI disclosure names Opus 4.6. Treat the version as unresolved. Scoring included an LLM judge and did not credit 17 deletion cases. D15 was not tested. |
| **Editing** · Junchi Liao, [Defensive Writing in GPT Models](https://arxiv.org/html/2610.11355v2), preprint v2, Table 2 (last full check 2026-12-27, latest version unconfirmed). The authors sampled 77 paragraphs from 20 computer science papers. | After one pass, GPT-6-astra explicitly retracted **0.2%** of original claims when polishing alone and **25.3%** when asked to review the paragraph before revising it. GPT-5.6-sol recorded **0.2%** and **18.3%**, respectively. | An LLM classified changes to the authors’ claims. A retraction alone does not establish a factual error. |
| **Error detection** · Zubeldia et al., [Auditing AI peer reviewers](https://arxiv.org/html/2611.17052v1), NeurIPS 2026, v1, Table 2. The authors inserted 180 errors into 15 ML preprints. | GPT-5.5 detected **63.9%** with a one-sentence prompt and **81.1%** with detailed instructions. With those instructions it caught **57.8%** of citation errors and **91.1%** each of numerical and mathematical errors. | These are detection rates for deliberately inserted errors. They do not measure how often a flagged issue is valid. |
| **Mock review after rewriting** · Jie Ying, [AIRBench](https://arxiv.org/html/2612.41229v1), v1, §§3–4, Table 1. The author reports AAAI 2027 acceptance. DeepSeek-V4-Flash-Preview-0423 rewrote 117 archived ICLR 2022 papers. DeepSeek-V4-Pro, GLM-5.2, Kimi-K2.6, MiniMax-M3 and Qwen3.5-397B scored versions separately. | Against the source, neutral edits scored **53.4%** and rewrites deliberately allowed to change scientific content **55.9%** in matched wins (585 pairs per comparison, ties count 0.5). The gap between those rates had p=0.088. | Selected main-text TeX, automated content audit, no ChatGPT reviewer. Scores cannot validate changed facts or predict acceptance. |
| **Mock scores** · Yang et al., [Can We Believe AI Peer Review?](https://arxiv.org/abs/2610.19339), preprint (last full check 2026-12-26, latest version unconfirmed), §4.1, Table 1. Each model scored 200 public submissions to ICLR 2025 and 2026, 10 times per paper. | Spearman correlation with human scores was **0.409** for GPT-6-Sol, **0.378** for GPT-5.6-Sol and **0.346** for GPT-6-Luna. Acceptance AUROCs in the same order were 0.7138, 0.7134 and 0.6484. | Both metrics describe performance across papers. Neither estimates the acceptance probability of an individual manuscript. |

We check model availability, task recommendations, cautions and the cited studies every four days. We publish substantive changes in both languages together.

## Sources and checks

- [Browse the evidence](paper-writing-en/references/PROMPTS.md#sources) or [filter the CSV](sources/catalog.csv). The catalog separates repository stars, Reddit scores and X views. Counts indicate attention. We select material for the specific problem it helps solve.
- [Review the test cases](examples/CHECKS.en.md). These small synthetic examples illustrate expected behavior. They do not measure acceptance rates or rank language models.
- [Check the venue policy](paper-writing-en/references/PROMPTS.md#venue-policies) before using generated text. Consult the current official instructions for your track and protect confidential submissions.
- See the [change history](paper-writing-en/references/PROMPTS.md#changes) and [maintenance guide in Korean](GUIDE.md). We check for updates every four days and publish verified prompt changes in both languages together.

## Updating both editions

Keep the same IDs, order, inputs, examples, source keys and number of copyable blocks. Test each change against an error case and a valid case in both languages. Update the two skill guides and READMEs as needed. The source data and metrics are shared. Keep the detailed source tables in the Korean collection and run the following commands to rebuild the bilingual index, reference links and CSV.

```bash
python3 tools/manage.py build
python3 tools/export_catalog.py
python3 tools/manage.py check
```

Review the meaning and numerical constraints in both languages before committing. The offline checks verify structure and links.

Each entry credits its sources and distinguishes adapted ideas from original checks. Refer to the linked projects for their respective licenses.
