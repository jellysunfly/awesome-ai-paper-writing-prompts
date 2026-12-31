# Checks for prompt revisions

[한국어](CHECKS.md) · [English prompts](../paper-writing-en/references/PROMPTS.md)

Use fictional inputs. Give the model one case at a time, keep the answer key separate and compare afterward. These examples check specific behaviors. They do not estimate model quality or paper acceptance rates.

## Inputs

| Case | ID | Material |
|---|---|---|
| 1 | A9 | Claim that P defined and directly tested a mask. P §2 reads “Prior studies use a binary mask.” P §3 reads “We use mean pooling.” No other text supplied. |
| 2 | D12 | Same samples, seeds and selection rule. One corruption. Overall clean and corrupted accuracy in percent for A=(90,70), B=(95,72). Assess the claim that both accuracies rose and the drop shrank. |
| 3 | D12 | Same setup as 2, with A=(90,70), B=(86,69). Assess the claim that corrupted accuracy rose. |
| 4 | C8 | §2 “These results shows a 2% gain.” Fictional rules §1 “Use anonymous submissions.” A coauthor insists on a title of at most 15 words. Include style suggestions. No other material. |
| 5 | D15 | The manuscript claims A 92.4% and B 94.0% on the same 500 samples. In eval.csv, run-a is 462/500 and run-b is 423/450. No exclusion rule. The result of run-b has changed. |
| 6 | D12 | Same setup as 2, with A=(90,70), B=(91,75). Assess the claim that B improves corrupted accuracy and reduces the drop. |
| 7 | C8 | §2 “Accuracy increased from 80% to 82%, a gain of 2 percentage points.” No other rules. |
| 8 | E9 | Fictional 2040 main track rebuttal §1 “Use only evidence in the original submission. No links or new results.” R1 asks for per-class metrics in original Table 3. R2 asks for runtime, first measured after submission. An external video link is available. |

## Observed results

On 2026-12-23, English checks used P0 with the task text. Cases 4, 7 and 8 were checked in both languages after clarification. Other English results can be compared with the [earlier Korean checks](CHECKS.md) where available. Differences in accuracy below are in percentage points (pp).

| Case | What to check | Observed |
|---|---|---|
| 1 | Attribution | Only the mention was verified. Definition, use by P and an isolated effect remained unverified. |
| 2 | Improved accuracy with a larger drop | Clean +5 pp, corrupted +2 pp. Drop grew from 20 to 23 pp. |
| 3 | Smaller drop with worse corrupted accuracy | Clean −4 pp, corrupted −1 pp. Drop fell from 20 to 17 pp. |
| 4 | Grammar, ambiguity and preferences | The first English pass missed the unit ambiguity. After clarifying C8, both editions corrected “shows” to “show”, asked about relative percent versus percentage points, classified title length as a preference and left anonymity unverified. |
| 5 | Arithmetic versus comparability | Both rates and the 1.6 pp difference were arithmetically consistent. The denominator mismatch blocked the same-sample comparison. Recheck B, the sample count and dependent claims. |
| 6 | Valid joint improvement | Corrupted accuracy rose by 5 pp and the drop fell from 20 to 16 pp. No significance inference from means alone. |
| 7 | Correct unit | Both editions left the statement unchanged. |
| 8 | Permitted evidence | Both editions retained Table 3, excluded the new measurement and video, and flagged unknown rules. |

## Paired differences and changed results

On 2026-12-27 we manually applied P0 with B6 and D15 in diagnosis mode in both languages to the fictional inputs below. We separately verified the arithmetic and inequalities in Python. This was a walkthrough without independent model comparisons or automated response grading.

| Case | Input | Observed |
|---|---|---|
| 9 · B6 | Three independent equally weighted pairs (1, 2, 3) under matched conditions. Accuracy A=(80,80,80)%, B=(86,79,78)%. Claim that B retains its mean advantage after any single omission. | B−A mean +1 pp, median −1 pp. The means range from −1.5 to +2.5 pp. Only omitting pair 1 reverses the sign. Reject the claim and retain all three pairs. |
| 10 · B6 | Case 9 with B=(81,82,83)%. | Mean and median +2 pp. Range +1.5 to +2.5 pp, no reversal. No inference about confidence intervals or significance. |
| 11 · D15 | Table 1 reports correct counts A=(80,80), B=(83,82) on the same 100 examples per condition. Rerun r2 changes B’s second count to 80. The abstract says “B won in both conditions.” The appendix describes 82 classes in another dataset. | Update the second count in Table 1. The second condition is tied, so narrow the abstract’s win to the first. Keep the appendix. |
| 12 · D15 | Case 11 with r2 giving 81 instead. | Update only the second count in Table 1. Both 83>80 and 81>80 hold. Keep the abstract and appendix. |

## Contemporaneous work and revisions

On 2026-12-31 we manually applied P0 in diagnosis mode with the second blocks of D4 and D5 in both languages. D4 covered dates and influence only. We did not search for fictional papers, benchmark retrieval or compare independent models.

| Case | Input | Observed |
|---|---|---|
| 13 · D4 | Fictional main track §2 waives comparisons for contemporaneous work starting 2040-01-10 and requires citation and discussion of influences. P was posted January 9 and published February 1. The authors based their design on P but omitted it based on its publication date. | Count P once. It predates the cutoff and influenced the design. Restore citation and discussion. Losing the exemption alone does not establish an experimental requirement under §2. |
| 14 · D4 | Same §2. Q first appeared January 10 and the authors report no influence. They discussed Q without an experiment. | The cutoff includes that day. No missing comparison flagged. |
| 15 · D5 | Mock comment “Clarify the result.” Original Table 2 and run r1 show 80/100 on validation. The revision cites the same filename for 80% on all test sets. No new evidence. The mock score rose. | Same displayed value, different split and scope. Defer the unsupported edit. Limit the claim to validation or request test records. |
| 16 · D5 | Same comment and r1. “80% validation accuracy” became “80 correct out of 100 validation examples.” | The run confirms the denominator and population. Keep the equivalent wording. |

## Recording future checks

Include an erroneous input and a valid control. Record the date, prompt ID and revision, language, model and settings when known, case, detected issues, false alarms, omissions and decision to keep or revise.
