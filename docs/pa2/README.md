# PA2 design review • 25 December 2026

This update builds on [the October baseline](https://github.com/zakidev-369/DP_Project/tree/39587693ec7c25440ba5e5557f2101bb30ccd88c). The original pre-defense PDFs remain in submission/. The December sprint plan is a proposal. It does not establish completion of earlier deadlines.

[Report](report/DP_PA2_Report.pdf) · [Editable report](report/DP_PA2_Report.docx) · [Full design records](report/PA2_Design_Records.pdf) · [Seven-minute review](J-review.md)

| Record | Location |
|---|---|
| Requirements and acceptance criteria | [A](A-SRS.md) |
| Ordered work, owner and estimate | [B](B-backlog.md) · [local HTML board](B-board.html) · [CSV for the shared tracker](../../planning/PA2_backlog.csv) |
| Costed risks and responses | [C](C-risks.md) |
| Architecture and decision records | [D](D/) · [E](E-decisions.md) |
| Alignment test and field protocol | [F](F/README.md) |
| Weekly capacity and milestones | [G](G-plan.md) |
| Requirements through tests | [H](H-trace.md) |
| Standards and disclosure | [I](I-standards.md) · [AI log](../ai-log.md) |

## Relationship to the diploma

The older FR01–FR10 and NFR01–NFR07 describe the whole product. Hyphenated PA2 IDs describe this milestone. Numbers alone do not imply equivalence.

| Original work | PA2 coverage | Remaining boundary |
|---|---|---|
| FR01–02, FR06 | FR-1–5, NFR-3 | One 1366 × 768 viewport at scale 1. The 20-second stall test is narrower than the overall job budget. Job states and retry IDs still need the service. |
| FR03–04, FR09 | FR-6–10 | Accept maps to confirmed, Reject to dismissed and Uncertain to uncertain. Filters remain in the demo. |
| FR05 | FR-11 | Preserve the JSON endpoint. The planned local ZIP wraps JSON and evidence files. The current demo exports JSON only. |
| FR07–08, FR10 | FR-12–15, NFR-1 | Keep provenance and independent review of at least 20%. Compare three methods on common regions. Interactive run comparison remains optional. |
| NFR01–04 | NFR-2–4, FR-10–11 | Isolation, private data handling and export controls remain mandatory for live use. Timing statistics are optional in PA2. |
| NFR05–07 | NFR-1, NFR-5 and H | Baseline keyboard access remains required. The optional shortcut is additional. Verify focus and status announcements manually. |

Zaki leads the UI, integration and capture. Akbar leads labelling and models. Both review evidence. Akbar assists with DOM feature extraction and Zaki with split checks. Confirm the proposed assignments together.

## What has been tested

From the repository root, install the [probe dependencies](F/README.md) and use Node.js 22 and Python 3.12 for the CI environment.

    node tests/prototype_logic.cjs
    python tests/check_pa2.py
    python -m unittest discover -s docs/pa2/F -v

Local checks passed for the seven demo behaviours and ten Python tests. The consistency check reads 20 trace links, eight weekly budgets, eight risk calculations and 20 synthetic image hashes. Changes to the committed fixtures require regeneration of the matching results. The GitHub Actions workflow runs offline checks only after publication. No live site trial or trained model accuracy is reported.

## Submission checklist

- Review the proposed branch together. Use real author accounts and the assigned seven days of work. The October commits cannot establish PA2 participation. If any day was missed, report that to the instructor.
- Import the CSV into the team tracker, map owner names to real accounts, add task links and confirm the hours, dates and KZT rate. The HTML board saves changes locally.
- Agree on privacy, retention and permitted sites with the supervisor. Record the dated outcome in I and [the feedback log](../../planning/supervisor_feedback.md). Update Section IX.
- Run F only after permission and an isolated browser environment are available. Record failures and the design decision in Section IV. Keep raw material outside the repository.
- Check the official templates and the separate nine slides. Reconcile any viewport mentions with 1366 × 768. Both students must sign the official declaration referenced in §6.5. The supplied specification ends at §7. Submit through the LMS and rehearse J.

For the later diploma, collect actual user feedback, pilot 50 regions, build the API and evidence workflow, finish the 400–600 region dataset, measure the three models on held-out groups and run the reviewer study. Keep these results distinct from synthetic tests.
