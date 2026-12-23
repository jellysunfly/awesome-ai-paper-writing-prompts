# Awesome AI Paper Writing Prompts

[한국어 안내](README.ko.md) · [프롬프트 전체 보기](paper-writing-ko/references/PROMPTS.md) · [Source catalog](sources/catalog.csv) · [Agent skill](paper-writing-ko/SKILL.md)

A collection of **63 Korean-language prompts** for researchers preparing papers for CVPR, ICCV, AAAI, NeurIPS, ICLR and ICML. Use them to compare prior work, trace a number back to an experiment, edit a draft or prepare an author response. The prompts give feedback in Korean and can suggest English manuscript text when requested and permitted.

## Pick a task

| What you have | Start here | What to check |
|---|---|---|
| A short list of related papers | [A9 · Prior work](paper-writing-ko/references/PROMPTS.md#a9-선행-연구가-실제로-한-일-판별) | Did the authors mention a method, implement it or isolate its effect? |
| Baseline results from different papers | [A10 · Fair comparisons](paper-writing-ko/references/PROMPTS.md#a10-비교-실험과-체크포인트-선택-근거) | Which rows share a split, training budget and checkpoint selection rule? |
| A figure and an abstract | [B15 · Figure-first reading](paper-writing-ko/references/PROMPTS.md#b15-그림만-읽은-독자의-결론-확인) | What can a reader infer from the figure and caption alone? |
| A coauthor’s draft | [C8 · Editing](paper-writing-ko/references/PROMPTS.md#c8-문법-오류와-학회-규정-구분) | Which changes are required by the venue, and which are matters of style? |
| A robustness table | [D12 · Accuracy and performance drop](paper-writing-ko/references/PROMPTS.md#d12-열화-조건의-절대-성능과-하락폭) | Does higher accuracy on corrupted inputs also mean a smaller drop? |
| An updated experiment | [D15 · Trace each number](paper-writing-ko/references/PROMPTS.md#d15-논문-수치를-다시-계산하는-추적표) | Which cells, captions and claims need to be checked again? |
| Reviewer questions on your paper | [E9 · Rebuttal evidence](paper-writing-ko/references/PROMPTS.md#e9-답변에-넣을-수-있는-근거-선별) | What evidence does the venue allow at this stage? |

## Try one prompt

Copy [P0](paper-writing-ko/references/PROMPTS.md#p0-공통-규칙) and one task into a chat, then fill in the braces. Or use Python 3.9+ to print both blocks locally. No API key is needed.

```bash
python3 tools/manage.py list
python3 tools/manage.py prompt D12
```

Try these fictional results with D12. Both methods used the same evaluation protocol.

| Method | Clean accuracy | Corrupted accuracy | Drop |
|---|---:|---:|---:|
| A | 90% | 70% | 20 pp |
| B | 95% | 72% | 23 pp |

B gains **2 percentage points** on corrupted inputs. Its clean accuracy rises by 5 points, so its drop grows by 3 points. A claim that B reduces the drop would contradict the table.

## Sources and checks

- [Browse the evidence](paper-writing-ko/references/PROMPTS.md#출처) or [filter the CSV](sources/catalog.csv). The catalog separates repository stars, Reddit scores and X views. Counts indicate attention. We select material for the specific problem it helps solve.
- [Review the test cases](examples/CHECKS.md). These small synthetic examples illustrate expected behavior. They do not measure acceptance rates or rank language models.
- [Check the venue policy](paper-writing-ko/references/PROMPTS.md#학회별-ai-사용-규정) before using generated text. Consult the current official instructions for your track and protect confidential submissions.
- [Read the maintenance guide](GUIDE.md) and [change history](paper-writing-ko/references/PROMPTS.md#변경-기록). The collection is checked every four days. Updates are published when there is a verified change.

Each entry credits its sources and distinguishes adapted ideas from original checks. Refer to the linked projects for their respective licenses.
