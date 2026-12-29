# PatternLens · Midterm review

[Run instructions](../../README.md) · [Two-person defense script and 40 questions](defense.md) · [Time sheet source](progress.csv) · [Report](report.tex) · [Presentation](slides.tex) · [Editable presentation source and notes](talk.md)

## Reproduce the evidence

1. Use the mtr-prototype branch. Open a terminal in the directory with the top-level README. Follow the setup and test commands in that file. The old prototype/index.html is a different simulation.
2. Test automation launches an ephemeral loopback server. It uses a fresh database for each test and saves a screenshot in mtr/evidence/review.png.
3. Open [MTR verification](https://github.com/zakidev-369/DP_Project/actions/workflows/mtr.yml). Choose a successful run containing the PDF build. Download MTR-review-package from Artifacts while signed in. Test evidence and compiled UI are also archived in mtr-verification. Artifacts expire. Keep a downloaded copy.
4. For Overleaf import MTR_Overleaf.zip. Choose report.tex for the paper or slides.tex for the deck and use pdfLaTeX. The PDF slide deck and editable PowerPoint share the speaking outline but use different layouts. The PDF is the primary presentation.
5. For local compilation, place review.png next to report.tex and slides.tex. Run pdflatex twice on each file. The build uses IEEEtran, Beamer, T2A Cyrillic fonts, Russian and English babel, and the packages named in the preambles. See [.github/workflows/mtr.yml](../../.github/workflows/mtr.yml) for the reproducible procedure.

## Verified implementation

[Revision c641018](https://github.com/zakidev-369/DP_Project/commit/c6410181f09f017f1f89a6cd33d971b1c8df7f3c), [GitHub Actions run 52534078926](https://github.com/zakidev-369/DP_Project/actions/runs/52534078926), Ubuntu 24.04 with Python 3.12 and Node 22. The build and both suites passed. The frontend dependency audit reported zero vulnerabilities in that run. A warning identified a deprecated Starlette test client integration. Treat this as a maintenance item, not an assurance about all dependencies.

| Evidence | Passed | What it establishes |
|---|---:|---|
| Fixture checks | 20 | Five local documents, each checked for two choices, heading, hidden distractor and no script or linked resource |
| Chromium examples | 5 | Four intended rule matches and a balanced control with no match |
| Rejected inputs | 10 | Invalid inputs create no jobs |
| Failure recovery, review integrity and unknown ID | 3 | Failed runs stay distinct, reviews persist, tampered evidence is rejected, missing jobs give 404 |
| Blank crops | 4 | Uniform pixels suppress the four test inputs |
| End-to-end browser | 1 | Built React UI, API, Chromium capture, decision, reload, reopen and JSON download |
| **Total** | **43** | **Zero failed** |

The 20 PA2 synthetic alignment fixtures and 10 older unit tests are separate. None of these checks estimates accuracy on new websites. Real collection and the PA2 field gate remain pending. No work on this branch implies supervisor approval or external validation.

## Walkthrough and traceability

| PA2 target | Evidence under mtr/ | Limits |
|---|---|---|
| B01–05 | capture.py, server.py, demo-sites/ | Five registered pages only, fixed viewport |
| B06–07 | detect.py and tests/test_app.py | Manual rules, no learned weights or external alignment results |
| B08–10 | frontend/src/main.tsx and server.py | One local reviewer, no authentication |
| B11 | GET /api/jobs/{id}/export | JSON and embedded screenshot, not the proposed ZIP |
| B12–15 | docs/pa2/H-trace.md | Future dataset controls and evaluation |
| B16–18 | Hash check, local processing and failure recovery | General replay, network and timeout criteria still require further testing |

## Before uploading

- Reproduce the demo and confirm the projection display works. Verify both students can explain the region comparison, storage and review code independently.
- Record only real hours for each person. In MTR_Effort.xlsx fill turquoise cells, keep unknown values blank and transfer verified amounts, variance and causes to Section VIII, slide 8 and the speaking notes. The spreadsheet is not linked to the documents.
- Complete the Individual Contribution Statement and slide 9 with personal evidence. Separate assigned responsibilities, AI assistance and work each student actually did. Do not assign authored commits to another person.
- Confirm both student names, supervisor details, instructor access, actual deadline and allotted defense length in Moodle. No live AI assistance during questions.
- Submit one branch link, one corrected IEEE report PDF and one corrected presentation PDF or PPTX per team. Do not submit the whole development archive to Moodle.
