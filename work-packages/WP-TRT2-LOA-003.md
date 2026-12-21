# WP-TRT2-LOA-003 — Retained record and later readout

Status: worked finite case for the TO-1 v0.2 seed. Parent WP-TRT2-LOA-001; seat issue 660. GPT returned **PASS WITH CLARIFICATIONS** for the bounded case at revision `9555f5f`. The witness and readout clarifications are incorporated below. [Independent verification report](https://github.com/jdlongmire/ai-bridge/blob/b17da94373bd38f6a6737f11749c70f1b1ce58f3/inbox/thinx-003/2026-12-20-thinx-gpt-loa-pr16-readout-review.md)

## Governing source and placement

JD clarified that the journal's entry methodology concerns editorial review. The formal TRT programme methodology governs this case: [Methodology — Popper, Lakatos, and the Falsifiability Ladder](https://github.com/jdlongmire/triadic-reality-theory/blob/0177dc4a0acaebfb5e3c3b4d187205c14b476c05/0-program-methods/METHODOLOGY.md). The following mapping applies its tiers under the v2 review policy.

| Programme tier | Owner and artifact | Evidence and exit decision |
|---|---|---|
| 0 Methods | Research Principal, method designation | Designation resolved by JD’s clarification. Use the pinned revision to assess the case. |
| 1 Hypothesis | Architect, C01–C02 | Preserve the triad and typed distinctions. No core revision requested. |
| 2 Theory | Formal Methods, case below | Independent verification reproduced the histories, witnesses, and both readouts. Retain the counterexample. |
| 3 Prediction | Physical-model author and independent verifier | Requires a physical coupling with independently calibrated response and a specified observation that could falsify it. No empirical prediction advanced here. |

## Conditional and counterexample

In TO1v02.toy (formalization/lean/TRT2/Seed.lean), records are event-ID/bit pairs; Step appends an event and leaves q unchanged. Start with empty history and q(n)=none for every n. In run b, append (0,b), then append the identical marker (1,true) in each run. For each run b, construct an L3 valuation by assigning b at event 0 and true elsewhere, marking only the assigned bit true. Assignments at unused IDs remain free subject to L3. For example, flipping the assignment at ID 2 gives a second witness for the same run. Opposite outcomes at ID 0 preclude a shared witness across runs. Interpretation of the empty partial state is vacuous. The same valuation witnesses admissibility at both steps of its run. Append retains the first record; the two final histories differ.

Define a readout independently of the history update: a selector addresses an event ID and returns its unique recorded bit, or “unavailable” if absent or conflicting. **Conditional:** for these two runs, a common selector reading event 0 distinguishes their initial alternatives after the marker. Its responses are false and true. **Counterexample:** move the selector to event 1. Both responses are true while the full histories still differ. Even stronger, every deterministic readout of q alone gives equal responses, since both runs have exactly the same q. A physical interaction that detects the earlier difference therefore needs an independently specified coupling from the stored distinction to its input. The seed supplies an abstract history and does not implement that coupling.

The construction uses a fresh marker and append retention. Changing only the selector address shows that retention alone is insufficient for discrimination. For a fixed input map A and deterministic response f, the reader separates the histories exactly when f(A(h₀)) differs from f(A(h₁)). This requires distinct inputs and different responses to that pair. Inverting the bit at event 0 still separates the runs. A constant response loses the distinction even when the inputs differ. The example tests address choice for this selector and leaves the general necessity of freshness and append retention open. This is a bounded seed-level calculation; native physical TRT-M0 dynamics, a Lean proof, and empirical support remain open.

Human-Curated, AI-Enabled (HCAE)
