# E. Architecture decision records

Proposed for team review.

## ADR-1. One local capture per job

**Context.** FR-2–5, NFR-1 and NFR-2 require comparable, private inputs.

**Options.** A local Chromium process saves one immutable bundle. A second option rerenders the URL independently for each method.

**Decision and justification.** Choose one local capture and pass its ID to all methods. Repeated requests may see different banners, making an apparent model difference a page change.

**Consequences.** Storing screenshots consumes disk space. A stale capture needs a new version. Check the digest on every replay.

## ADR-2. How to combine region evidence

**Context.** FR-6, FR-7 and FR-12 require aligned regions and comparable methods on limited data.

**Options.** Early fusion joins normalized text, image and style features. Late fusion blends scores from three separately fitted models.

**Decision and justification.** Start with early fusion and a regularized linear classifier. It preserves one feature row per region and avoids fitting another score combiner with scarce validation labels.

**Consequences.** Feature scaling can bias the model and large vectors may overfit. Test simpler baselines and use text plus DOM first if the field gate fails.

## ADR-3. Separate predictions and reviews

**Context.** FR-9–11 and NFR-1 require review history and repeatable exports.

**Options.** An editable record overwrites the current label. An append-only review table references an immutable prediction.

**Decision and justification.** Choose SQLite with separate review rows. A reviewer can change their mind without changing the model output used for RQ1.

**Consequences.** Exports need joins and explicit ordering. Check foreign keys and verify that the prediction hash survives repeated decisions.
