# A. Software requirements specification
Development of a Multimodal AI System for Detecting Deceptive Design Patterns in Web Applications

A designer or developer starts one permitted English desktop page job (FR-1–5), inspects four possible cues (FR-6) and checks evidence (FR-7–8). A usability reviewer checks the location, decides and exports (FR-8–11). The research team compares methods on unseen sites (FR-12–15). The website serves an approved page. Chromium renders it without login, consent clicks, purchases, forms or navigation through multiple steps. No mobile or multilingual capture is planned.

The four labels are confirmshaming, misleading choice wording, visual interference and urgency cues. An urgency flag describes wording or appearance. It cannot establish truth, intent or legality. Each row specifies what the system shall do. Each AT is a planned acceptance test. The executed engineering tests have a narrower scope in F.

| ID | Type | Priority | Obligation | Pass condition | Test | Sketch or source |
|---|---|---|---|---|---|---|
| FR-1 | Functional | Must | Validate a single permitted URL | One approved English HTTPS URL creates one job. A second URL or unlisted host creates zero jobs. | AT-01 | R1 |
| FR-2 | Functional | Must | Render the approved page | An approved static page produces one Chromium viewport of 1366 × 768 CSS pixels at scale 1. | AT-02 | R2 |
| FR-3 | Functional | Must | Extract visible words | For a page with one visible and one hidden label, only the visible label appears. | AT-03 | R3 |
| FR-4 | Functional | Must | Save a viewport screenshot | The stored PNG opens at 1366 × 768 and carries the current capture ID in its manifest. | AT-04 | R4 |
| FR-5 | Functional | Must | Record region properties | Each of three controls has a tag, bounding box, font size and foreground and background colours matching browser values. | AT-05 | R5 |
| FR-6 | Functional | Must | Propose candidates for four cues | Four controlled cases each yield their expected cue and a score in [0,1]. A blank page yields no candidate. | AT-06 | R6 |
| FR-7 | Functional | Must | Link evidence to a candidate | On 20 reserved pages across five groups, at least 18 show matching text, screenshot location and DOM evidence. | AT-07 | R7 |
| FR-8 | Functional | Must | Show the region in context | Selecting the second of two candidates highlights only its box and shows the matching excerpt and styles. | AT-08 | R7 |
| FR-9 | Functional | Must | Record a review decision | Accept, Reject and Uncertain each persist after reopening. A fourth value is refused. | AT-09 | R8 |
| FR-10 | Functional | Must | Preserve original predictions | After three successive reviews the prediction hash is unchanged and three distinct decision rows remain. | AT-10 | R9 |
| FR-11 | Functional | Must | Export a review bundle | A two-finding ZIP opens offline with two prediction IDs, both decisions, text, coordinates, style data and referenced PNGs. | AT-11 | Charter |
| FR-12 | Functional | Must | Run matched comparisons | All three methods produce scores for the same 12 region IDs and label version on an integration fixture. | AT-12 | RQ1 |
| FR-13 | Functional | Must | Partition data by website group | The group intersection across train, validation and test is empty. Injecting one duplicate group stops the run. | AT-13 | R13 |
| FR-14 | Functional | Must | Validate dataset coverage | The release check accepts 400–600 unique labelled regions, at least 30 independent groups and at least 20% negatives. It rejects 399 regions or 19% negatives. | AT-14 | Charter |
| FR-15 | Functional | Must | Report results by method | For TP=2, FP=1, FN=1, F1 rounds to 0.667. Output includes each class, macro F1, negative false positives, class and site counts. | AT-15 | R14 |
| NFR-1 | Reproducibility | Must | Replay a frozen capture | Three reads of one capture return the same SHA-256 digest for each stored input. Changing one byte invalidates the manifest. | AT-16 | R10 |
| NFR-2 | Privacy | Must | Keep analysis local | With a frozen capture, outbound network logging records zero external requests during scoring, review and export. | AT-17 | R11 |
| NFR-3 | Robustness | Must | Recover from failed capture | A stalled request produces a failure record within 20 seconds. The next valid fixture completes without restarting. | AT-18 | R12 |
| NFR-4 | Performance | Should | Measure elapsed processing time | For 20 local runs the report contains 20 nonnegative durations plus median and 95th percentile in milliseconds. | AT-19 | PA1 |
| NFR-5 | Accessibility | Could | Support keyboard review | A reviewer opens a finding, chooses Uncertain and saves with zero mouse actions and visible focus throughout. | AT-20 | R8 |

## Evaluation protocol
Freeze capture IDs, site groups, duplicate clusters, labels and split before fitting. Assign shared templates and duplicates to one group. Reserve approximately 20% of groups for test, 20% for validation and the rest for training with fixed seed 42. Check support and lock the split. Fit text TF-IDF and screenshot colour/edge baselines separately, then concatenate both with selected style features for the fused baseline. Use regularized one-vs-rest logistic regression for each. Fit transforms on training only. Select thresholds on validation only. Score identical annotated region crops for RQ1. Report missed candidate regions separately to avoid overstating end-to-end recall.

Calculate F1 as 2TP/(2TP+FP+FN) for each cue. Flag unsupported classes as undefined and list the denominator of the supported-class macro average. Report false alarms among all target-negative regions. For RQ2, summarize counts and proportions of Accept, Reject and Uncertain by cue and record reasons separately from the reference labels. Keep uncertainty visible. Neither reviewer votes nor fixture results replace independent annotation.
