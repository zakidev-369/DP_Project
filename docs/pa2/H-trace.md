# H. Requirements to acceptance tests

| Requirement | Backlog | Architecture | Acceptance test | Verification step |
|---|---|---|---|---|
| FR-1 | B01 | ReviewUI | AT-01 | One approved English HTTPS URL creates one job. A second URL or unlisted host creates zero jobs. |
| FR-2 | B02 | ChromiumCapture | AT-02 | An approved static page produces one Chromium viewport of 1366 × 768 CSS pixels at scale 1. |
| FR-3 | B03 | ChromiumCapture | AT-03 | For a page with one visible and one hidden label, only the visible label appears. |
| FR-4 | B04 | ChromiumCapture | AT-04 | The stored PNG opens at 1366 × 768 and carries the current capture ID in its manifest. |
| FR-5 | B05 | ChromiumCapture | AT-05 | Each of three controls has a tag, bounding box, font size and foreground and background colours matching browser values. |
| FR-6 | B06 | FusedDetector | AT-06 | Four controlled cases each yield their expected cue and a score in [0,1]. A blank page yields no candidate. |
| FR-7 | B07 | EvidenceLinker | AT-07 | On 20 reserved pages across five groups, at least 18 show matching text, screenshot location and DOM evidence. |
| FR-8 | B08 | ReviewUI | AT-08 | Selecting the second of two candidates highlights only its box and shows the matching excerpt and styles. |
| FR-9 | B09 | ReviewUI | AT-09 | Accept, Reject and Uncertain each persist after reopening. A fourth value is refused. |
| FR-10 | B10 | LocalStore | AT-10 | After three successive reviews the prediction hash is unchanged and three distinct decision rows remain. |
| FR-11 | B11 | EvidenceLinker | AT-11 | A two-finding ZIP opens offline with two prediction IDs, both decisions, text, coordinates, style data and referenced PNGs. |
| FR-12 | B12 | Evaluator | AT-12 | All three methods produce scores for the same 12 region IDs and label version on an integration fixture. |
| FR-13 | B13 | Evaluator | AT-13 | The group intersection across train, validation and test is empty. Injecting one duplicate group stops the run. |
| FR-14 | B14 | Evaluator | AT-14 | The release check accepts 400–600 unique labelled regions, at least 30 independent groups and at least 20% negatives. It rejects 399 regions or 19% negatives. |
| FR-15 | B15 | Evaluator | AT-15 | For TP=2, FP=1, FN=1, F1 rounds to 0.667. Output includes each class, macro F1, negative false positives, class and site counts. |
| NFR-1 | B16 | LocalStore | AT-16 | Three reads of one capture return the same SHA-256 digest for each stored input. Changing one byte invalidates the manifest. |
| NFR-2 | B17 | AnalysisServer | AT-17 | With a frozen capture, outbound network logging records zero external requests during scoring, review and export. |
| NFR-3 | B18 | ChromiumCapture | AT-18 | A stalled request produces a failure record within 20 seconds. The next valid fixture completes without restarting. |
| NFR-4 | B19 | Evaluator | AT-19 | For 20 local runs the report contains 20 nonnegative durations plus median and 95th percentile in milliseconds. |
| NFR-5 | B20 | ReviewUI | AT-20 | A reviewer opens a finding, chooses Uncertain and saves with zero mouse actions and visible focus throughout. |
