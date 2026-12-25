# I. Standards, national review and AI use
These mappings interpret public overviews. They do not claim certification or a full clause audit.

| Public guidance | Project evidence | Review question |
|---|---|---|
| 29148, requirements information and content | A-SRS.md FR-1 and FR-7 specify input limits and observable outcomes. H-trace.md links AT-01 and AT-07. | Can a tester reject a second URL and detect a displaced region? |
| 29148, life-cycle requirements processes | NFR-1 and FR-10 retain inputs and predictions through review. B16 and B10 carry them into development. | Does the evidence remain traceable after a review changes? |
| 42010, architecture descriptions and viewpoints | D/context and D/container address a reviewer’s privacy concern and identify the external website boundary. | Which information leaves the machine? |
| 42010, model kinds and consistency | D/component, D/sequence and D/data address developer concerns about evidence identity. ADR-3 links Prediction to Review. | Does each saved review resolve to a prediction and a captured region? |

## Kazakhstan applicability check awaiting supervisor discussion
Supervisor: Ахметжанова Шынар Егеубаевна. No consultation date or decision was supplied. Before collection, review Kazakhstan’s Law On Personal Data and their Protection, 21 May 2013, No. 94-V, with the supervisor. Check whether names in screenshots, reviewer IDs or stored URLs introduce personal data. Confirm authority to collect and export, storage location, retention, deletion and whether AITU requires ethics review or domestic standards. Check permission to reproduce website material separately. For now restrict demonstrations to local fixtures, minimize identifiers, keep raw captures out of shared Git and pause any uncertain collection.

| Consultation date | Applicable provisions or reason for exclusion | Required change and owner | Evidence of confirmation |
|---|---|---|---|
| Pending | Pending supervisor review | Zaki to document the joint decision before collection | Pending meeting note or written reply |

## AI Use Statement
OpenAI ChatGPT (Codex) assisted with interpreting the assignment and preparing the initial requirements, estimates, risk analysis, diagrams, design options, software tests, code, report and presentation. It ran the controlled checks and drafted their interpretation. The team must verify each decision, review and reproduce the code, correct assumptions, and record its own changes and contributions. No field performance or supervisor approval is claimed. See ../ai-log.md.

## Sources
- ISO/IEC/IEEE 29148:2018, public overview https://www.iso.org/standard/72089.html
- ISO/IEC/IEEE 42010:2022, public overview https://www.iso.org/standard/74393.html
- Adilet, official law record https://adilet.zan.kz/eng/docs/Z1300000094
- Playwright Python https://playwright.dev/python/docs/screenshots and https://playwright.dev/python/docs/api/class-locator
- PyMuPDF Story https://pymupdf.readthedocs.io/en/latest/story-class.html
- Course sources: PA2 specification §§3–7, Week 1 charter, PA1 proposal and 18 December 2026 Project Sketch.
