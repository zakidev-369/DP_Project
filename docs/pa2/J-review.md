# Seven-minute design review
Speaker cues for rehearsal. Explain the decisions in your own words. Zaki covers ADR-1 and K2. Akbar covers ADR-2 and K1. Either member should also explain ADR-3 and K3. Use spare seconds within each slot to point to the relevant evidence.

## 1. Development of a Multimodal AI System for Detecting Deceptive Design Patterns in Web Applications

Zaki, 0:00–0:25. Imagine a discount pop-up where refusing means saying you enjoy paying more. We want a reviewer to see the exact words and the design around that choice. Today we explain what we can test before training a model.

Evidence: Project charter and Sketch 1

## 2. What makes a choice worth reviewing?

Zaki, 0:25–1:05. The quoted example comes from a test fixture. A countdown can also be legitimate. Our tool would show the evidence, and a human would decide whether it deserves attention. We limit the first release to permitted public English pages on desktop.

Evidence: A-SRS.md and F/evidence/layout1-1.html

## 3. What the reviewer needs to see

Akbar, 1:05–1:50. Follow FR-10 to B10, LocalStore and AT-10. We will record three decisions and compare the prediction hash before and after. Three review rows and one unchanged prediction make the outcome testable. An export should let another person reconstruct that decision offline.

Evidence: A-SRS.md, B-backlog.md and H-trace.md

## 4. Why capture each page once?

Zaki, 1:50–2:40. ReviewUI sends one approved URL to AnalysisServer. ChromiumCapture retrieves the page and LocalStore saves the evidence. We considered rendering once per method. It saves disk space but changes the input when a banner rotates. A single capture makes the comparison fairer. NFR-1 checks repeatability, and NFR-2 checks that scoring sends no captured material outside the machine.

Evidence: D/container.pdf and E-decisions.md, ADR-1

## 5. How will we compare the detectors?

Akbar, 2:40–3:30. We could train three models and combine their scores, but that needs additional calibration. Our first design joins normalized features in one row. We will tune regularization on validation sites only. With limited labels, more features can hurt. If a class lacks test examples, we will report that limitation explicitly.

Evidence: E-decisions.md, ADR-2 and A-SRS.md, evaluation protocol

## 6. What did the alignment test establish?

Zaki, 3:30–4:25. The local renderer locates a control and compares its box with the centre of the rendered text. We also check that removing visual, structural or text evidence breaks the rule. These controlled cases cannot show detection accuracy. Risk K2 concerns blocked pages. If more than two captures fail, I will record the causes and use approved replacements in a fresh run. Below the alignment threshold we build text plus DOM first.

Evidence: F/tests.txt, F/evidence/results.json and C-risks.md, K2

## 7. How much could delays cost?

Akbar, 4:25–5:15. I own K1. The full impact would be 50,000 tenge. The probability adjusts that estimate for planning. Our aim is 400 to 600 regions across at least 30 independent groups. At least one in five regions should be negative. We will check the first 20 labels for timing and revisit our estimate before the backlog grows.

Evidence: C-risks.md, K1 and G-plan.md

## 8. Can the team finish within capacity?

Akbar, 5:15–6:10. We assume ten hours per member per week for eight weeks. Week 6 is already full. We will review capacity weekly because spare time at the end cannot save an earlier milestone. The first items we can defer are keyboard navigation and the timing summary. We keep evidence export and the matched comparison in the minimum scope.

Evidence: G-plan.md and C-risks.md

## 9. What must happen before the defence?

Zaki, 6:10–7:00. Before collecting pages we need supervisor guidance on personal data and retention. We also need to demonstrate the Chromium check on approved pages. At the midterm we will show one complete case. At the final defence we will separate what the detector predicted from what reviewers decided and show where the system failed.

Evidence: G-plan.md, I-standards.md and PA2 specification, Table 2

## Likely questions
**How can you defend the 20/20 result?** It describes a deterministic rendering test. It measures whether one selected control lines up with its words on each fixture. The Chromium experiment and classification study have separate success criteria.

**Why group by website?** Pages from the same site often share controls. Keeping them together avoids showing the model the test template during training.

**Why keep a negative set?** A detector that flags every choice would frustrate reviewers. Count negative regions with at least one false alarm and divide by all negative regions.

**What if the screenshot branch fails?** Preserve the data contract, build the text and DOM path, inspect failures and repeat the alignment trial. Record the change before any performance claim.

**What does a decision change?** A new review row records the person’s judgement. The model prediction that led to it stays reproducible.
