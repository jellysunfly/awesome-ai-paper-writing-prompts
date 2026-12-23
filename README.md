# Awesome AI Paper Writing Prompts

**[English prompts](paper-writing-en/references/PROMPTS.md)** · **[한국어 프롬프트](paper-writing-ko/references/PROMPTS.md)** · [Bilingual index](paper-writing-en/references/PROMPTS.md#prompt-index) · [한국어 안내](README.ko.md)

**63 prompts in English and Korean** for researchers preparing papers for CVPR, ICCV, AAAI, NeurIPS, ICLR and ICML. Each ID has the same task, inputs and sources in both editions. Choose the language for feedback. Both editions can suggest English manuscript text when requested and permitted.

For an agent, use the [English skill](paper-writing-en/SKILL.md) or [Korean skill](paper-writing-ko/SKILL.md) together with its own `references/` folder.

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

## Try one prompt

Copy [P0](paper-writing-en/references/PROMPTS.md#p0-ground-rules) and one task into a chat, then fill in the braces. Or use Python 3.9+ to print both blocks locally. No API key is needed.

```bash
python3 tools/manage.py list --lang en
python3 tools/manage.py prompt D12 --lang en
python3 tools/manage.py prompt D12 --lang ko
```

Omitting `--lang` keeps the original Korean default. For a second block, use `python3 tools/manage.py prompt D4 --lang en --block 2` and follow the instructions in D4.

Try these fictional results with D12. Both methods used the same evaluation protocol.

| Method | Clean accuracy | Corrupted accuracy | Drop |
|---|---:|---:|---:|
| A | 90% | 70% | 20 pp |
| B | 95% | 72% | 23 pp |

B gains **2 percentage points** on corrupted inputs. Its clean accuracy rises by 5 points, so its drop grows by 3 points. A claim that B reduces the drop would contradict the table.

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
