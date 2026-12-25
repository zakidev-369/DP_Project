# F. Can we align evidence before training?
From the repository root use Python 3.12. On Windows use py -3.12 instead of python if needed.

    cd docs/pa2/F
    python -m venv .venv
    .venv\Scripts\activate
    python -m pip install -r requirements.txt
    python probe.py
    python -m unittest -v

On macOS/Linux replace the activation line with source .venv/bin/activate. The first command after installation regenerates evidence/results.json plus PNG and HTML pairs. See tests.txt for the captured run. Compare results by aligned flags because fonts can change PNG hashes across machines. Use a clean checkout to preserve the original run.

## Controlled result
The engineering question is whether a candidate’s words and layout box refer to the same visible region. Five HTML layouts vary the offset and four controls vary the wording and font size. Each includes an unrelated control. PyMuPDF Story renders each HTML fixture locally. FusedDetector needs a lexical match, a supported tag and pixel variation over 18 on a 0–255 scale. This provisional threshold filters blank areas. EvidenceLinker crops the RGB raster. The test requires exactly one intended match and checks its box against the centre of an independently extracted text rectangle in the rendered PDF. A 100-pixel displacement must fail. The two measurements share a renderer, so this only detects basic alignment errors.

All 20 fixtures passed and all 10 automated tests passed in the recorded run. These authored software tests are excluded from research data. They establish neither Chromium performance nor cue classification accuracy. Keep the evidence interface and defer the decision about the image branch until the field trial.

## Original Sketch 4 gate remains open
Obtain permission and pre-register 20 distinct English pages across five independent groups outside the labelled set. Use only trusted, manually verified public URLs and a clean browser profile. Avoid personal data. Use one unique in-viewport CSS selector per page and exact visible text. Choose a control with a supported tag and keyword from probe.py for this engineering test. Review group independence and the exclusion list manually. Save a private JSON array with 20 objects of this shape (replace every example value).

    {"url":"https://example.org/offer","group":"example","permission_ref":"written approval ID","selector":"#offer","expected_text":"Continue","outside_dataset":true}

    python -m playwright install chromium
    python field.py private.json

The adapter is supplied for local verification. Chromium was unavailable for this run. Inspect private-field/field.json and PNGs. Treat any mismatched visual evidence as a failure, even if the automatic check passes. Count all failures in the denominator. A stable hit, exact wording, three signals and pixel equality with the element screenshot are required. Fractional bounds, changing elements or blocked cross-origin assets may cause conservative failures. Record browser version, reasons and manual checks. At least 18/20 permits continuing with three inputs. Below 18, implement text plus DOM first, debug coordinates and repeat before comparing all three methods. Never present this check as an F1 score. Delete private files after the agreed review window.

Use only an isolated browser with public destination and approved-host egress restrictions. The adapter alone cannot enforce network isolation. Keep the permission manifest outside Git. Use only synthetic pages until controls and approvals are confirmed.
