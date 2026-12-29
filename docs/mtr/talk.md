# PatternLens

**Development of a Multimodal AI System for Detecting Deceptive Design Patterns in Web Applications**

Zaki Sadaqatzada (SE-2402) and Akbar Khalili (SE-2409)

Astana IT University, School of Software Engineering

Midterm prototype demonstration and individual review

::: notes
1. Zaki, 0:00–0:25
Good afternoon. I’m Zaki Sadaqatzada, presenting with Akbar Khalili. Our project looks for potentially deceptive choices on web pages. We built PatternLens so a reviewer can see the exact control that triggered a warning, judge it and keep a record of the decision. Today we will demonstrate that workflow from our repository.
:::

# Which choice did you notice first?

| Accept all | Reject all |
|---|---|
| Large, filled button | Small, muted button |

The same words can give very different visual weight to a choice.

Designers and QA reviewers need to locate the control and inspect its context. Five synthetic pages cover four cue types and a balanced comparison.

::: notes
2. Zaki, 0:25–1:00
Which option did you see first? Both accepting and refusing are possible. A plain transcript would miss the large difference between the buttons. That is why we combine the wording with the browser’s layout information and the screenshot. Our four cue types cover visual interference, confirmshaming, confusing wording and urgency. The current prototype uses approved local examples and explicit rules.
:::

# A warning linked to the original control

![Saved decision in the Chromium test](review.png){height=4.45in}

::: notes
3. Zaki, 1:00–1:25
This screenshot comes from the automated browser test. The outlined button is the candidate. To its right we can inspect why it was flagged. Notice the evidence identifier. We will use that to check that changing a review does not change the original measurement.
:::

# Live demonstration

1. Analyze the local cookies example at http://127.0.0.1:8000.
2. Inspect the highlighted refusal and its visual measurements.
3. Choose Uncertain, reload and reopen the record.
4. Choose Reject and export the evidence with both decisions.
5. Compare the balanced page with identical wording.

::: notes
4. Both, 1:25–3:05
Zaki: Show the terminal running the server in the cloned repository. Open the cookies example and click Analyze page. Read the actual area ratio, font sizes and brightness difference from the live result. Point at the outlined refusal. Select Uncertain, reload, then reopen the newest entry. Point at the same evidence ID. Select Reject. Both choices remain recorded. Export the JSON and show the findings and reviews arrays without scrolling through the large image string.

Akbar: Switch to balanced. Ask the audience to compare the two buttons. Analyze the page again. The wording is unchanged, but the CSS now gives both alternatives equal weight. The visual rule should no longer match. A clean result only means the current rules found no matching cues. If there is time, run newsletter and explain the matched phrase.
:::

# How one capture becomes a review

| Component | Responsibility |
|---|---|
| React and TypeScript | Submit a registered URL |
| FastAPI | Validate the job and limit concurrency |
| Chromium | Render the local document and extract DOM regions |
| Pillow and Python | Measure crops and evaluate rules |
| SQLite | Preserve the original evidence and separate reviews |

::: notes
5. Zaki, 3:05–3:45
The interface requests one registered URL. FastAPI checks it against our five examples. The address is virtual: Playwright serves the HTML from disk, blocks other requests and captures the viewport. The browser records text, tags, styles and positions. The detector reads the corresponding screenshot crops. SQLite stores the original inputs together so we can reproduce the review. A failure creates a separate history record.
:::

# Technical decisions and alternatives

| Choice | Alternative | Trade-off |
|---|---|---|
| One capture | Reload for each method | Stable input costs storage |
| Explicit rules | Train a model now | Explainable but limited to known patterns |
| Append reviews | Overwrite the result | Preserves disagreement but requires joins |

The consent rule needs twice the area, a larger font and at least 45 levels of mean grayscale difference.

::: notes
6. Akbar, 3:45–4:30
Three choices matter here. Reusing a capture prevents a changing banner from biasing comparisons. We use explicit rules while the training data is missing. For this consent example, the accept button must have at least twice the area, a larger font and a mean grayscale difference of at least 45. Each condition matters. The thresholds are provisional. Finally, storing decisions separately allows us to preserve disagreement even when someone changes their mind.
:::

# Automated test evidence

**20/20 fixture checks and 23/23 Python tests passed.**

Five browser examples, ten invalid inputs, four blank crops, three API and integrity cases, one end-to-end journey.

Ubuntu 24.04 resolved the first browser installer failure. These results measure software behavior. Classification accuracy remains unknown.

[Verification run 52534078926](https://github.com/zakidev-369/DP_Project/actions/runs/52534078926)

::: notes
7. Akbar, 4:30–5:10
The first installation failed because the runner’s operating system was incompatible with the pinned browser installer. We moved to Ubuntu 24.04 and reran the checks. The verified run passed 20 Node fixture checks and 23 Python tests. The end-to-end case rendered the real interface, saved a decision, reloaded and downloaded the export. The tests establish software behavior. They cannot tell us classification accuracy on unseen sites.
:::

# Progress against the PA2 plan

| Week | Milestone | Team plan | Actual |
|---|---|---:|---|
| 3 | Capture and requirements | 17 h | Unlogged |
| 4 | Design and alignment | 18 h | Unlogged |
| 5 | Review workflow | 17 h | Upcoming |

52 hours planned through Week 5. Variance requires student time records. The local review workflow runs. The external trial awaits permission.

::: notes
8. Zaki, 5:10–5:45
The first three planned weeks cover 52 team hours. We have a functioning local review workflow, while the public-site study still awaits approval. Deferring the two optional features freed five planned hours. The test runner’s duration is not a personal time record.

Before presenting, replace the missing actuals with the original time records and state the measured difference and cause. If still missing, say that the hours are unverified.
:::

# Scope and individual walkthroughs

Deferring shortcuts and timing statistics reduces the plan from 122 to 117 hours and leaves 43 hours of reserve.

**Zaki** explains capture, evidence linking and review persistence.

**Akbar** explains the phrase rules, pixel checks and balanced comparison.

These walkthrough assignments still require individual contribution evidence.

::: notes
9. Both, 5:45–6:30
Zaki: Open the capture function and point to the allowlist, viewport and route interception. Explain how the review endpoint checks the index and inserts a row. Akbar: Open inspect_regions and trace how the button area ratio is calculated and why a blank crop is suppressed. Each speaker should then identify one task personally performed, its evidence and one decision they verified. Do not claim AI-generated commits as personal implementation.
:::

# Next steps

1. Confirm data handling with the supervisor.
2. Test Chromium alignment on 20 reserved pages across five groups. Require at least 18 matches.
3. Compare methods on 400–600 regions from at least 30 independent groups.

AI assistance is disclosed in the report and repository.

**Questions and individual code review**

::: notes
10. Akbar, 6:30–7:00
Before external collection, we need to agree on privacy and retention with our supervisor. The next technical test requires alignment on at least 18 of 20 reserved pages from five independent groups. Only after that will we compare trained methods on held-out website groups. Thank you. We are ready for your questions.
:::
