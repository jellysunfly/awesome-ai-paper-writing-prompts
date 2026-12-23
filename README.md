# Awesome AI Paper Writing Prompts

**[English prompts](paper-writing-en/references/PROMPTS.md)** · **[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · [Bilingual index](paper-writing-en/references/PROMPTS.md#prompt-index) · [한국어 안내](README.ko.md)

**63 prompts in English and Korean** for researchers preparing papers for CVPR, ICCV, AAAI, NeurIPS, ICLR and ICML. Each ID has the same task, inputs and sources in both editions. Choose the language for feedback. Both editions can suggest English manuscript text when requested and permitted.

**[Install and use skills in Claude Code or Codex CLI](#install-and-use-skills)** · [Copy prompts manually](#copy-prompts-manually)

## Pick a task

| What you have | Start here | What to check |
|---|---|---|
| A short list of related papers | [A9 · Prior work](paper-writing-en/references/PROMPTS.md#a9-verify-what-prior-work-actually-did) | Did the authors mention a method, implement it or isolate its effect? |
| Baseline results from different papers | [A10 · Fair comparisons](paper-writing-en/references/PROMPTS.md#a10-check-baseline-comparisons-and-checkpoint-selection) | Which rows share a split, training budget and checkpoint selection rule? |
| A figure and an abstract | [B15 · Figure-first reading](paper-writing-en/references/PROMPTS.md#b15-check-what-readers-learn-from-the-figures-alone) | What can a reader infer from the figure and caption alone? |
| A coauthor’s draft | [C8 · Editing](paper-writing-en/references/PROMPTS.md#c8-separate-grammar-errors-from-venue-requirements) | Which changes are required by the venue, and which are matters of style? |
| A robustness table | [D12 · Accuracy and performance drop](paper-writing-en/references/PROMPTS.md#d12-compare-accuracy-under-corruption-and-the-drop-from-clean-accuracy) | Does higher accuracy on corrupted inputs also mean a smaller drop? |
| An updated experiment | [D15 · Trace each number](paper-writing-en/references/PROMPTS.md#d15-build-a-table-to-trace-and-recalculate-reported-numbers) | Which cells, captions and claims need to be checked again? |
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
