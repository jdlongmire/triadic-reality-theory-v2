# WP-TRT2-LOA-003 — Retained record and later readout

Status: worked finite case for the TO-1 v0.2 seed. Parent WP-TRT2-LOA-001; seat issue 660. Independent review pending.

## Governing source and placement

JD clarified that the journal's entry methodology concerns editorial review. The formal TRT programme methodology governs this case: [Methodology — Popper, Lakatos, and the Falsifiability Ladder](https://github.com/jdlongmire/triadic-reality-theory/blob/0177dc4a0acaebfb5e3c3b4d187205c14b476c05/0-program-methods/METHODOLOGY.md). The following mapping applies its tiers under the v2 review policy.

| Programme tier | Owner and artifact | Evidence and exit decision |
|---|---|---|
| 0 Methods | Research Principal, method designation | Designation resolved by JD’s clarification. Use the pinned revision to assess the case. |
| 1 Hypothesis | Architect, C01–C02 | Preserve the triad and typed distinctions. No core revision requested. |
| 2 Theory | Formal Methods, case below | Independently check histories, admissibility witnesses and the separating versus blind readouts. Retain the counterexample if reproduced. |
| 3 Prediction | Physical-model author and independent verifier | Requires a physical coupling with independently calibrated response and a specified observation that could falsify it. No empirical prediction advanced here. |

## Conditional and counterexample

In TO1v02.toy (formalization/lean/TRT2/Seed.lean), records are event-ID/bit pairs; Step appends an event and leaves q unchanged. Start with empty history and q(n)=none for every n. In run b, append (0,b), then append the identical marker (1,true) in each run. Both runs admit a single L3 valuation: at event 0 assign b, elsewhere assign true, and mark only the assigned bit true. Interpretation of the empty partial state is vacuous. The same valuation witnesses admissibility at both steps of its run. Append retains the first record; the two final histories differ.

Define a readout independently of the history update: a selector addresses an event ID and returns its unique recorded bit, or “unavailable” if absent or conflicting. **Conditional:** for these two runs, a common selector reading event 0 distinguishes their initial alternatives after the marker. Its responses are false and true. **Counterexample:** move the selector to event 1. Both responses are true while the full histories still differ. Even stronger, every deterministic readout of q alone gives equal responses, since both runs have exactly the same q. A physical interaction that detects the earlier difference therefore needs an independently specified coupling from the stored distinction to its input. The seed supplies an abstract history and does not implement that coupling.

Premises: fresh marker ID, append retention, unique record at the selected ID, and reader access to that ID. Test of necessity here changes only the reader address. The result refutes the inference that retention alone ensures discrimination by a specified downstream reader. A faithful reader is an auxiliary assumption. This is a bounded seed-level calculation; native physical TRT-M0 dynamics, a Lean proof, and empirical support remain open.

Human-Curated, AI-Enabled (HCAE)
