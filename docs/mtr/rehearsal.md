# PatternLens · Nine-slide defense rehearsal

Use this before the assessment. Both students need to run the application, inspect the source and explain it independently. During individual questions, close this guide and all AI tools. There is no confirmed MTR duration in the supplied brief. This is a suggested seven-minute rehearsal with a separate individual review, not a claim about the exam schedule.

## Before the room opens

Follow the [Windows setup](../../README.md) in a fresh folder. Run the tests and start Uvicorn. Open http://127.0.0.1:8000. Keep the terminal, mtr/capture.py, mtr/detect.py and mtr/server.py ready. Use only the local examples. Never display a personal profile or unrelated browser tabs. Keep the downloaded review.png, results.xml and PDF slides available as supporting evidence if the display fails. A screenshot cannot replace the required live demonstration.

## Slide-by-slide speaking notes

### 1. Zaki, 0:00–0:25
Good afternoon. I’m Zaki Sadaqatzada, presenting with Akbar Khalili. Our project looks for potentially deceptive choices on web pages. We built PatternLens so a reviewer can see the exact control that triggered a warning, judge it and keep a record of the decision. Today we will demonstrate that workflow from our repository.

### 2. Zaki, 0:25–1:00
Which option did you see first? Both accepting and refusing are possible. A plain transcript would miss the large difference between the buttons. That is why we combine the wording with the browser’s layout information and the screenshot. Our four cue types cover visual interference, confirmshaming, confusing wording and urgency. The current prototype uses approved local examples and explicit rules.

### 3. Both, 1:00–3:05 · Live demonstration
This screenshot comes from the automated browser test. The outlined button is the candidate. To its right we can inspect why it was flagged. Notice the evidence identifier. We will use that to check that changing a review does not change the original measurement.

**Switch to the running repository now.**
Zaki: Show the terminal running the server in the cloned repository. Open the cookies example and click Analyze page. Read the actual area ratio, font sizes and brightness difference from the live result. Point at the outlined refusal. Select Uncertain, reload, then reopen the newest entry. Point at the same evidence ID. Select Reject. Both choices remain recorded. Export the JSON and show the findings and reviews arrays without scrolling through the large image string.

Akbar: Switch to balanced. Ask the audience to compare the two buttons. Analyze the page again. The wording is unchanged, but the CSS now gives both alternatives equal weight. The visual rule should no longer match. A clean result only means the current rules found no matching cues. If there is time, run newsletter and explain the matched phrase.

### 4. Zaki, 3:05–3:45
The interface requests one registered URL. FastAPI checks it against our five examples. The address is virtual: Playwright serves the HTML from disk, blocks other requests and captures the viewport. The browser records text, tags, styles and positions. The detector reads the corresponding screenshot crops. SQLite stores the original inputs together so we can reproduce the review. A failure creates a separate history record.

### 5. Akbar, 3:45–4:30
Three choices matter here. Reusing a capture prevents a changing banner from biasing comparisons. We use explicit rules while the training data is missing. For this consent example, the accept button must have at least twice the area, a larger font and a mean grayscale difference of at least 45. Each condition matters. The thresholds are provisional. Finally, storing decisions separately allows us to preserve disagreement even when someone changes their mind.

### 6. Akbar, 4:30–5:10
The first installation failed because the runner’s operating system was incompatible with the pinned browser installer. We moved to Ubuntu 24.04 and reran the checks. The verified run passed 20 Node fixture checks and 23 Python tests. The end-to-end case rendered the real interface, saved a decision, reloaded and downloaded the export. The tests establish software behavior. They cannot tell us classification accuracy on unseen sites.

### 7. Zaki, 5:10–5:45 · Progress
The plan allows 17, 18 and 17 team hours for Weeks 3 through 5. That totals 52. On December 30, our planning estimate is 17 plus three sevenths of 18, or 24.7 team hours. We do not have actual time records to measure variance. The review workflow runs early because synthetic pages let us test before approval for external collection.

### 8. Akbar, 5:45–6:15 · Scope
We deferred timing statistics and keyboard shortcuts. This saves five planned hours and leaves 43 hours for rework. The risk estimate consumes 40.5 of those hours. The core capture, review and export path remains in scope.

### 9. Both, 6:15–7:00 · Next steps
Zaki — We need supervisor approval before collecting real pages. The next check is correct alignment on at least 18 of 20 pages across five site groups.
Akbar — We will compare text, screenshot and combined approaches on the same held-out groups. We will count missed cues and false alarms separately.

### Individual review after the presentation
Zaki — Open mtr/capture.py and follow one URL through interception and the fixed viewport. In mtr/server.py show where a new decision is inserted without rewriting the capture.
Akbar — Open mtr/detect.py and explain the blank-crop check. Compare button styles in cookies.html and balanced.html. Predict which condition fails, then run both pages.
Each member should state a task personally completed, point to a file or test, describe an obstacle and show evidence. These are assigned walkthroughs, not claims of authorship. Disclose AI-generated code and explain your own verification.

## 40 individual defense questions

### Scope
1. **What is a dark pattern?** A design that can steer people toward an unintended decision.
2. **Why say suspected cue?** The layout is observable. Intent and truthfulness require additional evidence.
3. **Who uses this?** Designers, QA engineers and usability reviewers.
4. **What is multimodal here?** The same region is represented by text, DOM geometry and screenshot pixels.
5. **Is this trained AI?** No. The current baseline uses explicit rules. Learned models are future work.
6. **Why five pages?** Four target categories plus one balanced control provide a bounded demonstration.
7. **Why is the website address virtual?** Local files give repeatable content without collecting third-party data.
8. **What is outside scope?** Arbitrary public URLs, authenticated sessions, mobile layouts and multi-step journeys.

### Capture and interface
9. **What validates the URL?** Exact membership in PAGES before Chromium starts.
10. **Why use a browser?** It provides rendered geometry and computed styles that raw HTML alone cannot supply.
11. **What does DOM mean?** Document Object Model, the browser representation of page elements.
12. **Why 1366 by 768?** A fixed desktop viewport makes coordinates comparable between runs.
13. **Why scale one?** The CSS coordinate space matches the screenshot pixel grid.
14. **How is the outline drawn?** Divide coordinates and dimensions by original viewport dimensions to get percentages.
15. **How are hidden elements excluded?** Visibility and bounds checks filter candidates before extraction.
16. **Can capture fail silently?** The service records Failed and returns HTTP 503. No clean report is produced.
17. **Why a semaphore?** One browser worker limits memory pressure. A concurrent job receives HTTP 429.
18. **What happens on unknown IDs?** HTTP 404.

### Detection
19. **Where are the rules?** In mtr/detect.py, RULES and inspect_regions.
20. **What is confirmshaming?** Refusal wording that pressures users through guilt.
21. **What triggers misleading wording?** A narrow phrase match such as Decline to opt out.
22. **Does a countdown prove deception?** No. Legitimate deadlines also create urgency.
23. **How is button area calculated?** Pixel width multiplied by height.
24. **Why compare mean pixel values?** They summarize visual treatment cheaply. They are not a formal contrast ratio.
25. **Why check pixel spread?** Nearly uniform crops may lack visible information.
26. **What is a false positive?** A warning on an acceptable design, such as a genuine low-stock message.
27. **What is a false negative?** A missed manipulation such as a paraphrase outside the phrase list.
28. **What could improve the rules?** Test on diverse approved pages and tune only on training and validation data.

### Storage, tests and evaluation
29. **Why SQLite?** One local database supports the single-reviewer prototype without an external server.
30. **Why separate reviews?** A changed decision should not erase original evidence.
31. **What does the digest cover?** Original PNG bytes and serialized evidence. It does not identify the author.
32. **What if evidence changes?** The integrity check returns HTTP 409 for a digest mismatch.
33. **Why JSON?** It preserves structured records and the screenshot in a single portable file. Base64 increases size.
34. **What does the end-to-end test prove?** The UI can capture, review, reopen and download a stored result.
35. **Why separate PA2 and MTR counts?** They exercise different renderers, examples and scenarios.
36. **What is macro F1?** The unweighted mean of the F1 score for each class.
37. **How do you avoid dataset leakage?** Keep related sites and shared templates in one split.
38. **What is the planned time variance formula?** Actual hours minus planned hours. Positive means extra work.
39. **How much reserve remains?** 160 minus 117 gives 43 hours. Expected rework is 40.5 hours, leaving 2.5 hours in expectation.
40. **What did you personally implement?** Show an authentic task, code diff or reviewed test, explain the input and output and disclose AI assistance. Only each student can provide this evidence.
