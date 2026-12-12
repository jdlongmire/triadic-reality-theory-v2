# WP-TRT2-QCC: Quantum correlation constraints from triadic ontology

Status: proposed research work package; authorized for initiation by JD, 2026-12-12, TRT discussion (“Proceed”). No new axiom, verified theorem, or empirical prediction is claimed. HCAE.

## Execution contract
Objective: determine whether the existing L3, I-infinity and A primitives constrain operational correlations beyond logical consistency, without importing the desired quantum result. Preserve the candidate canonical synthesis, its typed stages, and the separate physical-admissibility layer. Link TO-1, TO-2, TO-3 and TO-6; none is closed here. Muse executes; thinx-003 independently verifies under bridge ConOps v0.5; thinx-gpt provides auxiliary analysis. JD retains authority over axiom changes and canonical promotion. Branch/PR, named independent reviewer, evidence and post-merge cleanup required. Origin: JD's TRT discussion, 2026-12-12.

## Initial result R1 (conditional theorem, proposed)
Let (Omega,F,P) be a normalized probability space for jointly represented events E_i. If E_i intersection E_j is empty for all distinct i,j, at each omega the sum of indicators is at most one. Finite linearity of expectation gives sum P(E_i) <= 1. L3 supplies the incompatibility relation when the propositions have the requisite shared semantics; the probability space, common event representation and measure axioms are additional premises. Excluded middle is not needed for the inequality. No inference from logical exclusivity to cross-context probabilistic exclusivity is licensed without a bridge. A global joint distribution over all Bell measurement settings would impose stronger constraints than quantum mechanics; do not assume one.

## Initial countermodel R2 (analytical construction, proposed)
For binary settings x,y and outcomes a,b, define P(a,b|x,y)=1/2 if a XOR b=xy, zero otherwise. Each context has two possible outcomes, normalized probabilities and uniform marginals, independent of distant setting. Correlators E_xy=(-1)^(xy), hence CHSH S=E00+E01+E10-E11=4. This is a logically consistent contextual probability specification. It demonstrates that contextual logical consistency, per-context normalization and no-signalling do not imply S<=2sqrt(2). It is not yet a full model of every formal TRT axiom; construct the interpretation into TRT-M0 and audit A and admissibility before claiming a TRT independence theorem. Quantum bound 2sqrt(2), local bound 2. Classical and quantum positive controls required.

## Research hypothesis (conjecture)
Define an operational behavior space B, interpretation maps from each typed model into B, and candidate constraint subsets C_L,C_I,C_A of B. Test whether realizable TRT behaviors equal their intersection (joint compatibility must be proved, not presumed), and compare to an explicitly defined quantum set Q (finite-dimensional, closure, or commuting model as appropriate). Equality, strict inclusion in either direction, partial overlap, or underdetermination are all acceptable outcomes. No identification of semantic state sets with operational behavior sets.

## Tasks and acceptance evidence
1. R1 formalize event logic, measurement contexts, exclusivity graphs, sharpness and composition assumptions; prove which are entailed and list independent premises. Check against contextual quantum examples.
2. Information: distinguish representability from Shannon/generalized entropy, operational accessibility, data processing and chain rule. Prove or refute entailment of information causality, with explicit communication protocol and independence assumptions.
3. Action: specify transition typing, compositional closure, stochastic versus deterministic rules, and physical time/energy assumptions. Derive dynamics only if premises suffice; otherwise record independence. No claim of Schrödinger derivation.
4. Countermodel suite: deterministic local, quantum CHSH, PR, multiple PR copies under explicit composition, and almost-quantum examples with source and executable tests. Test each premise individually. Include full TRT model or explicitly limit counterexample to a reduct.
5. Bounds: derive CHSH, then multipartite constraints with graph/SDP certificates where appropriate. Distinguish operational bounds from ontological claims and avoid circular Hilbert-space assumptions.
6. Empirical discrimination: specify a forbidden behavior, measurement protocol, uncertainty and loophole assumptions, and whether failure refutes a model, auxiliary principle, or hard core. No novelty claim for reproducing known limits.
7. Independent verification: named reviewer, exact revision, proof dependency/axiom/sorry/admit audit if Lean used, semantic match, countermodel and reproducibility reports. Report negative results.
8. Scholarly synthesis: premise ledger, proofs/countermodels, source verification, open obligations and explicit claim statuses. No canonical promotion.

## Source audit queue (user-supplied pointers, not independently verified here)
- https://arxiv.org/abs/1406.5656 (exclusivity, sharpness and additional assumptions)
- https://arxiv.org/abs/1311.6699 (local orthogonality; qualify scenarios)
- https://arxiv.org/abs/1210.2988 (verify inequality normalization; supplied 8sqrt(5) approx 3.58 is arithmetically false; 8/sqrt(5) approx 3.58 is a possible intended expression, not a verified source correction)
- https://arxiv.org/abs/0905.2292 and https://arxiv.org/abs/1112.1142 (information causality)
- https://arxiv.org/abs/2610.41444 (almost-quantum claim; verify identity, date, assumptions and proof)
Retrieve primary texts, exact theorem/page references, compare normalization and record inaccessible sources. No citation status promotion based on this queue.

## Definition of done
Research completion requires all tasks dispositioned with evidence (including negative results), reproducible checks, explicit premise provenance and independent review. Delivery completion requires reviewed PR merged, destination verified at commit, source branch deletion verified, and carrying handoff closed with evidence. Initiation PR only establishes the package; it does not complete research. Escalate new axioms, material scope changes, and unresolved governance gates to JD.

Human-Curated, AI-Enabled (HCAE)
