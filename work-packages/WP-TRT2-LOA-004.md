# WP-TRT2-LOA-004 — Delayed physical readout

Independent verdict on revision 1de2b4c: **PASS WITH CLARIFICATION**. [GPT’s independent verdict](https://github.com/jdlongmire/ai-bridge/blob/5bd42b44aeac938999eeb05bce00119dbb990162/inbox/thinx-003/2026-12-21-thinx-gpt-loa004-pr17-verdict.md). Seat tracking issue 660. Baseline 6b6fd0c. Follows [the retained-record case](WP-TRT2-LOA-003.md). Claim status: conditional circuit-model prediction, experimentally untested. Independent verifier: GPT.

## Accessible state and assumptions

After a preparation source sets a capacitor to one of two positive voltages L < H, disconnect the source at t = 0. Both runs use the same passive resistance R, capacitance C, discharge reference (zero volts), elapsed time t and reader. R includes any independently characterized resistive load. Assume linear, time-invariant components, no additional source and negligible switching transient or include its effect in the validated uncertainty budget. The only reader input is the capacitor voltage. The labels L and H and the preparation history are inaccessible to it.

A comparator reports on exactly when its input exceeds a fixed threshold T. Relative to the nominal prediction, bound the combined input-referred error (including threshold error) by |e| ≤ m at each chosen delay. Fix T and m from the reader specification and calibration before inspecting labeled outcomes. The condition T > m ≥ 0 is needed for the guaranteed late-off result. This physical-state model extends the question posed by the abstract seed; it is a proposed circuit interpretation, with no native Lean embedding claimed.

## Derivation

Current balance gives C dV/dt = −V/R. Integration with V(0)=U yields V(t)=U exp(−t/τ), τ=RC. Under the strict comparator rule, guaranteed off requires V(t)+m ≤ T. Guaranteed on requires V(t)−m > T. When each preparation permits the full closed error interval [−m,m], including both endpoints, these conditions are necessary and sufficient for the respective outputs. Each guarantee considers its own adverse endpoint. The derivation requires neither statistical independence nor simultaneous opposite errors. If m is a conservative envelope, the interval below guarantees separation and the actual reader may separate the preparations over a wider interval. For the full closed interval, guaranteed separation (low off, high on) occurs precisely on

    max(0, τ ln[L/(T−m)]) ≤ t < τ ln[H/(T+m)].

If the right endpoint is at or below the left, the guaranteed window is empty. At the upper endpoint an allowed negative error brings the high input exactly to threshold, hence off. Both preparations are guaranteed off from t = max(0, τ ln[H/(T−m)]) onward. Between these regimes the bounds can permit ambiguous readings. At every finite t the ideal analog voltage difference is (H−L)exp(−t/τ)>0, including times when both digital responses coincide.

## Worked timings and predeclared challenge

Illustrative nominal settings: R=100 kΩ effective, C=10 µF, τ=1 s, L=2 V, H=4 V, T=1 V, m=0.1 V. These are proposed design values. No calibration or experiment has been performed. Both preparations initially exceed threshold. Guaranteed separation starts at ln(2/0.9)≈0.799 s and ends just before ln(4/1.1)≈1.291 s. Both are guaranteed off from ln(4/0.9)≈1.492 s. Use the exact boundaries in calculations.

| Delay | Nominal low/high (V) | Predicted low/high bits for all allowed errors |
|---|---|---|
| 1.00 s | 0.736 / 1.472 | off / on |
| 2.00 s | 0.271 / 0.541 | off / off |

Before a physical test, independently measure loaded RC, initial voltages, discharge reference, timing, threshold and readout uncertainty; propagate their bounds into the voltage residual at both test delays. Qualify the trial only if the total worst-case residual including threshold offset is at most 0.1 V. A statistical confidence interval alone cannot establish this hard bound. Blind the reader to preparation, interleave both preparations, and log actual delay, comparator bit and calibration controls. At 1 s, either a low-preparation on or a high-preparation off conflicts with the calibrated model. At 2 s, any on conflicts. If controls fail, classify the trial as inconclusive and report the failure. A qualified mismatch challenges the joint dynamics, coupling and uncertainty assumptions. The response pattern is completely explained by those assumptions. It supplies no distinctive empirical prediction of the Law of Actualization.

Human-Curated, AI-Enabled (HCAE)
