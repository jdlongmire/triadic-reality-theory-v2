# WP-TRT2-QCC Task 1: R1 formalization, premise ledger, and entailment audit

Status: Task 1 disposition note, proposed for independent verification (thinx-003, V and V). Executor: thinx-muse (Formal Methods). Package: work-packages/WP-TRT2-quantum-correlation-constraints.md. No new axiom, verified theorem, or empirical prediction is claimed. Labels in this note are work-package internal, not claim-registry statuses. HCAE.

## 1. Formal statement of R1

Let A be the algebra of L3-coherent propositions (propositions whose joint assertion L3 does not rule incoherent), and let (Omega, F, P) be a normalized probability space. The representation premise is a map rho from A into F such that:

- rho preserves the Boolean operations where they are defined in A: rho(p and q) = rho(p) intersect rho(q), rho(not p) = Omega minus rho(p), rho(p or q) = rho(p) union rho(q).
- rho sends a contradictory conjunction to the empty set: if L3 rules p and q jointly incoherent, then rho(p) intersect rho(q) is empty.

A finite family of propositions p_1 to p_n is pairwise exclusive when rho(p_i) and rho(p_j) are disjoint for distinct i, j. R1 then states: sum over i of P(rho(p_i)) is at most 1. Proof: at each point of Omega, the sum of the indicator functions of pairwise disjoint sets is at most 1 pointwise; taking expectations and using finite linearity gives the bound. For a countably infinite pairwise exclusive family the same bound holds by countable additivity of P in place of finite linearity; the finite statement in the package is the finite case only (execution obligation 5).

Excluded middle is not used anywhere in the proof. Only disjointness and additivity are used. L3 enters only through rho: L3 supplies the incompatibility relation on propositions, and rho is the bridge that turns that relation into disjointness of events.

## 2. Premise ledger

- P1, probability space: a normalized (Omega, F, P) exists for the events under discussion. Independent premise. Not entailed by L3, I-infinity, or A0 as they stand; TRT has no probability primitive yet (that is TO-2 territory, open).
- P2, common event representation: all events in the family live in one and the same (Omega, F, P). Independent premise, and the strongest one. It is exactly what fails for events drawn from incompatible measurement contexts in quantum examples (section 4).
- P3, representation map: rho exists with the preservation properties of section 1. Independent premise. This is the "bridge" the package text invokes; stated explicitly here per execution obligation 5.
- P4, L3 incompatibility under rho: propositions L3 rules jointly incoherent map to disjoint events. This is a property required of rho, hence part of P3, not a consequence of L3 alone. L3 by itself is a coherence filter on propositions; it says nothing about events until rho is supplied.
- Guard (from finding 1 of the Advisor review): excluded middle in AX-1 ranges over actual states only, under the AX-5 typed stages. Propositions about unmeasured settings are not actual-stage propositions, and nothing in R1 assigns them truth values. R1 therefore does not entail counterfactual definiteness, and does not entail a global joint distribution over all Bell settings. By Fine's theorem such a distribution is equivalent to the correlator-form CHSH bound S at most 2, which experiment refutes; R1 does not go there, because P2 is stated per jointly represented family, not globally over all settings.

Entailment audit summary: of the premises R1 needs, TRT's current primitives entail none of P1 to P4. L3 contributes the incompatibility relation that rho consumes. R1 is therefore honestly recorded as Kolmogorov additivity plus a representation premise; its substantive content lives entirely in the premises, as the Advisor review noted.

## 3. Contexts, exclusivity graphs, sharpness, composition

- A measurement context is a set of comeasurable measurements whose outcome events are jointly representable (P2 holds inside a context by construction). Within a context, pairwise exclusivity and joint exclusivity coincide, and R1 is ordinary additivity.
- The exclusivity graph of a family of events has the events as vertices and an edge between exclusive pairs. R1 bounds the probability sum over any clique of this graph by 1. The exclusivity (E) principle of the literature is the further assertion that the same bound holds for pairwise exclusive events that are not jointly measurable, including events from different contexts. That assertion is the cross-context step. R1 does not license it (execution obligation 6).
- Sharpness: the exclusivity literature works with sharp measurements (repeatable, minimally disturbing; projective measurements in quantum theory). TRT currently has no sharp-measurement primitive and no statement corresponding to sharpness. Recorded as a gap, not filled by this note.
- Composition: the literature's derivations also compose measurements and systems (product observables on independent copies). TRT currently has no composition rule for contexts or systems. Recorded as a gap; it is also Task 3 territory.

## 4. Check against contextual quantum examples

In the CHSH scenario, the eight joint outcome events of the probability-sum form of the inequality belong to four distinct contexts (one per setting pair). Events from different contexts are pairwise exclusive in the graph sense but admit no common event representation: there is no single Omega on which all of them are jointly defined with the quantum probabilities. P2 therefore fails across contexts, R1 does not apply across contexts, and R1 alone caps nothing about the CHSH value. This is the expected behaviour and matches the package's warning. The same point holds for the KCBS pentagon: the five events are pairwise exclusive along the pentagon's edges but are not jointly measurable, so the probability sum is bounded by R1 only if the E principle is added as a further premise.

## 5. What a Tsirelson bound would require (execution obligation 6)

R1 alone yields no Lovasz-theta bound and no Tsirelson bound. For the record, the published derivation (Cabello, arXiv:1406.5656, full text read 2026-12-12) shows that for general probabilistic theories admitting sharp measurements, the E principle singles out the Tsirelson bound only together with two assumptions made in steps (I) and (III) of that proof:

- Assumption (I), independence of copies: for two independent repetitions of the experiment, the joint probability of an event involving both factorizes as the product of the separate probabilities (Eq. (4) of the paper).
- Assumption (III), joint distribution for product observables: there is a joint probability distribution for the two derived product observables A0A'0 and A1A'1, which are not comeasurable in general, at the state attaining the maximum.

Normalization note: that paper uses the probability-sum form of CHSH, with local bound 3 and quantum bound 2 plus sqrt(2), about 3.414. The package uses the correlator form, with local bound 2 and quantum bound 2 sqrt(2), about 2.83. The two forms are equivalent up to the affine change of variables; any Task 5 derivation must state which form it uses (execution obligation 8).

None of the E principle, sharpness, composition, assumption (I), or assumption (III) is currently a TRT premise. Any future TRT derivation of a quantum bound must adopt them explicitly as premises, or derive them, and the premise ledger must say which.

## 6. Task 1 disposition

Task 1 pass criterion (per execution obligation 8): the event logic and the representation map are stated explicitly, each premise R1 needs is marked entailed or independent, the cross-context step is identified and not taken, and the guard on counterfactual definiteness is recorded. This note meets that criterion at the level of a formalization note. Disposition: Task 1 dispositioned, pending independent verification by thinx-003. Open items carried forward: sharpness and composition primitives (Task 3), the E principle's status for TRT (unadopted premise; adopting it is an axiom-level decision for JD), and the registry obligation question (execution obligation 11).

Human-Curated, AI-Enabled (HCAE)
