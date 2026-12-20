# WP-TRT2-LOA-002 — Finite witnesses and countermodels

Status: first bounded execution, independent validation pending. Parent [research plan](WP-TRT2-LOA-001.md). Reproduce from repository root with `python3 tools/check_loa_iteration.py`.

## Detector and switch

Hold the wiring and switch threshold fixed. Source specification i is a pair of binary signal-presence indicators. Candidate results are arbitrary pairs of nonnegative voltages. In the single-signal context c, define R(i,c,x) by the source condition and routing equation x=(2i₁,3i₂). Independently define the target predicate as exactly one positive voltage. This is a model of signal exclusivity, a bounded analogue of admissibility. Identifying it with ontological L₃ would require a further argument.

The source condition and channel isolation jointly guarantee the target predicate. The wiring gains fix the amplitudes. Both source alternatives have witnesses. One volt on the left alone passes the predicate but has no producing input in this context. Removing the source condition admits two live rails. This is consistent physics in the toy model and exposes the imported premise. It is no instance of P and its negation. A switch reading the left rail above one volt distinguishes the two realized states. At a threshold of two volts neither trips it. Both predictions depend on ideal gains and threshold behavior. A physical test requires independent calibration, noise margins and matched stimuli. No experiment was run.

## CM-5

Use the real plane with slopes 0, 1 and −1 for P, Q and R. Any two distinct lines intersect only at zero and span the plane. Thus P ∩ (Q ∨ R) is P, while (P ∩ Q) ∨ (P ∩ R) is zero. Every line has its usual perpendicular complement. This refutes an inference from orthocomplementation to distributivity. A common Boolean representation for specified compatible families remains a separate question.

## Review and next gates

The executable checks enumerate the complete four-input source domain and one exact lattice witness. They exercise an isolated semantic example. A native TRT-M0 interpretation, Lean proof and dependency audit, representation invariance, instrument-level test, and independent reproduction are pending. Reviewers should challenge whether the assumed source exclusivity explains the entire preservation result and whether an independently motivated realization relation could strengthen it. Any physical counterexample must distinguish implementation mismatch from a failed physical prediction under validated conditions.

Human-Curated, AI-Enabled (HCAE)
