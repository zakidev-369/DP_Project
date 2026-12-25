# C. Risk register
Ranked by expected rework cost in KZT. The planning convention is 2,000 KZT per person-hour, an illustrative internal opportunity cost chosen for this draft. It is neither a wage observation nor a university rate. No external purchases are assumed. Sketch 3 supplies the first three hour estimates. All probabilities and remaining impacts are planning estimates to review weekly. Full impact equals lost hours times the rate. Expected cost equals probability times full impact.

| ID | Cause | Consequence | Probability | Impact | Owner | Expected KZT | Trigger | Action |
|---|---|---|---|---|---|---|---|---|
| K1 | Manual labelling falls behind | Sparse cue classes weaken RQ1 | 60% | 25 h | Akbar | 0.60 × 25 × 2,000 = 30,000 | Fewer than 100 labels by W5 close | Reserve replacement pages and split annotation. Defer timing and keyboard polish first. |
| K2 | Heavy scripts or access controls block capture | Sample shrinks and collection slips | 50% | 15 h | Zaki | 0.50 × 15 × 2,000 = 15,000 | More than 2 failures in 20 | Log causes, use approved replacements and report exclusions. Never bypass access controls. |
| K3 | Ambiguous cue definitions | Reviewers disagree and F1 becomes unreliable | 60% | 8 h | Akbar | 0.60 × 8 × 2,000 = 9,600 | Over 4 disagreements in 20 double labels | Clarify examples, adjudicate and relabel disputed cases before locking. |
| K4 | Layout shifts after DOM read | Evidence highlights the wrong control | 35% | 12 h | Zaki | 0.35 × 12 × 2,000 = 8,400 | Below 18 aligned pages in 20 | Use text plus DOM first and retest screenshot alignment. |
| K5 | Repeated templates cross folds | Test scores overstate transfer | 30% | 10 h | Zaki | 0.30 × 10 × 2,000 = 6,000 | One shared group or duplicate | Cluster related sites, regenerate the split and rerun all methods. |
| K6 | Copied pages contain identifiers | Private details enter an export | 20% | 12 h | Akbar | 0.20 × 12 × 2,000 = 4,800 | One personal identifier appears | Stop exports, quarantine and remove affected captures. Consult supervisor before resuming. |
| K7 | High feature count on few labels | Fusion overfits training data | 25% | 8 h | Zaki | 0.25 × 8 × 2,000 = 4,000 | Validation macro F1 trails training by over 0.15 | Reduce features and tune regularization on validation only. |
| K8 | A teammate loses planned hours | MTR demonstration slips | 20% | 8 h | Akbar | 0.20 × 8 × 2,000 = 3,200 | Weekly capacity falls below 16 h | Reassign core demo work, defer optional items and revise dates. |

Combined exposure is 81,000 KZT or 40.5 expected hours. This is a sensitivity estimate. Simultaneous losses could exceed the reserve.

## Response plans
* K1. Akbar checks coverage every Friday. At the trigger, count gaps by cue and group, assign both members a replacement list within one day and recheck after 48 hours. If the minimum is still infeasible, obtain a revised scope and disclose missing support.
* K2. Zaki investigates a sample of five failures within one day. Separate blocked pages from timeouts, replace only with approved sites, and rerun the 20-page check. Close at two or fewer failures.
* K3. Akbar freezes disputed labels, leads a joint review within 24 hours and versions the guide. Independently label another 20 examples. Resume when at most four differ and retain adjudication notes.
