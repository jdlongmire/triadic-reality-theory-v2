# WP-TRT2-QCC Task 1: R1 formalization, premise ledger, and entailment audit

Status: Task 1 disposition note, proposed for independent verification (thinx-003, V and V). Executor: thinx-muse (Formal Methods). Package: work-packages/WP-TRT2-quantum-correlation-constraints.md. No new axiom, verified theorem, or empirical prediction is claimed. Labels in this note are work-package internal, not claim-registry statuses. HCAE.

## 1. Formal statement of R1

Let A be the algebra of L3-coherent propositions (propositions whose joint assertion L3 does not rule incoherent), and let (Omega, F, P) be a normalized probability space. The representation premise is a map rho from A into F such that:

The domain of rho is restricted to actual-stage propositions and recorded-event propositions, the stages at which two-valued talk is licensed by the AX-1 guard (section 2). The proof of R1 uses only two properties of rho:

- Measurability: rho(p) is an element of F for every p in the domain.
- Disjointness under incompatibility: if L3 rules p and q jointly incoherent, then rho(p) intersect rho(q) is empty.

Stronger preservation properties are not assumed. Requiring rho to preserve the Boolean operations in full, including negation as set complement, would force a two-valued semantics on the whole domain; that is exactly what the stage restriction avoids, and the proof does not need it.

A finite family of propositions p_1 to p_n is pairwise exclusive when rho(p_i) and rho(p_j) are disjoint for distinct i, j. R1 then states: sum over i of P(rho(p_i)) is at most 1. Proof: at each point of Omega, the sum of the indicator functions of pairwise disjoint sets is at most 1 pointwise; taking expectations and using finite linearity gives the bound. For a countably infinite pairwise exclusive family the same bound holds by countable additivity of P in place of finite linearity; the finite statement in the package is the finite case only (execution obligation 5).

Excluded middle is not used anywhere in the proof. Only disjointness and additivity are used. L3 enters only through rho: L3 supplies the incompatibility relation on propositions, and rho is the bridge that turns that relation into disjointness of events.

## 2. Premise ledger

"Independent" in this ledger means not entailed by TRT's current primitives. The ground for the non-entailment markings is a vocabulary argument: AX-1 to AX-5 carry no probability, measure, or event-algebra vocabulary, so no statement whose content is probabilistic follows from them; and the typed-ontology contract (WP-TRT2-001) already requires probability distributions over instruments to be declared as imported operational postulates that do not discharge TO-2. The markings below rest on that ground, stated here per the Advisor's verification (finding F8).

- P1, probability space: a normalized (Omega, F, P) exists for the events under discussion. Independent premise. Not entailed by L3, I-infinity, or A0 as they stand; TRT has no probability primitive yet (that is TO-2 territory, open).
- P2, common event representation: all events in the family live in one and the same (Omega, F, P). Independent premise, and the strongest one. It is exactly what fails for events drawn from incompatible measurement contexts in quantum examples (section 4).
- P3, representation map: rho exists with the two properties of section 1 (measurability, and disjointness for L3-incompatible pairs). Independent premise. This is the "bridge" the package text invokes; stated explicitly here per execution obligation 5. The disjointness property is part of P3, not a consequence of L3 alone: L3 by itself is a coherence filter on propositions and says nothing about events until rho is supplied. (Earlier drafts listed that property separately as P4; it is folded into P3 per the Advisor's verification, finding F5.)
- Guard (from finding 1 of the Advisor review): excluded middle in AX-1 ranges over actual states only, under the AX-5 typed stages. Propositions about unmeasured settings are not actual-stage propositions, and nothing in R1 assigns them truth values. R1 therefore does not entail counterfactual definiteness, and does not entail a global joint distribution over all Bell settings. By Fine's theorem, a global joint distribution over all settings exists if and only if the full set of CHSH inequalities holds; the single correlator inequality S at most 2, for one choice of signs, is not the equivalent statement (corrected per finding F4; the package text carried the same wording and is corrected in the same revision). R1 does not go there, because P2 is stated per jointly represented family, not globally over all settings.
- P5, no global joint distribution: TRT does not posit a joint probability distribution over the outcomes of all Bell settings, equivalently over counterfactual outcomes of unperformed measurements. Independent premise: not entailed by TRT's current primitives and not derived in this note. This is the registered form of Task 1's counterfactual-definiteness guard at the TRT level: the TRT-level claim rests on this premise, stated openly, rather than on a derivation from R1. (Recorded per finding F4.)
- Further premises named in this note, each not entailed by TRT and unadopted (recorded per finding F7): the exclusivity (E) principle; sharpness; composition of measurements and systems; Cabello assumption (I), independence of copies; Cabello assumption (III), joint distribution for the product observables. "Exclusive" carries two meanings in this area and they are not interchangeable: disjointness under rho, as used in this note, and perfect distinguishability by a sharp measurement, as used in Cabello's derivation (section 5).

Entailment audit summary: of the premises R1 needs, TRT's current primitives entail none of P1 to P3; P5 and the further premises listed above are likewise not entailed and remain unadopted. L3 contributes the incompatibility relation that rho consumes. R1 is therefore honestly recorded as Kolmogorov additivity plus a representation premise; its substantive content lives entirely in the premises, as the Advisor review noted.

## 3. Contexts, exclusivity graphs, sharpness, composition

- A measurement context is a set of comeasurable measurements whose outcome events are jointly representable (P2 holds inside a context by construction). Within a context, pairwise exclusivity and joint exclusivity coincide, and R1 is ordinary additivity.
- The exclusivity graph of a family of events has the events as vertices and an edge between exclusive pairs. R1 bounds the probability sum over any clique of jointly represented events by 1. The further assertion that the same bound holds for every clique of the exclusivity graph, jointly represented or not, including events from different contexts, is the exclusivity (E) principle itself. R1 does not license it (execution obligation 6). (Wording corrected per finding F3.)
- Sharpness: the exclusivity literature works with sharp measurements (repeatable, minimally disturbing; projective measurements in quantum theory). TRT currently has no sharp-measurement primitive and no statement corresponding to sharpness. Recorded as a gap, not filled by this note.
- Composition: the literature's derivations also compose measurements and systems (product observables on independent copies). TRT currently has no composition rule for contexts or systems. Recorded as a gap; it is also Task 3 territory.

## 4. Check against contextual quantum examples

CHSH, probability-sum form. The eight events are not pairwise exclusive: only 12 of the 28 pairs are exclusive; the largest clique has 2 events, and the independence number of the exclusivity graph is 3, which is the local bound. For example, the events (A0+, B0+) and (A0+, B1+) are not exclusive. (Corrected per finding F1; an earlier draft asserted pairwise exclusivity of all eight.) R1 applied within each context does bound the example: each context is jointly represented, and additivity gives the probability sum S_p at most 4, the algebraic maximum (correlator sum S_c at most 4), matching the PR box of section 5. So within contexts R1 caps the value only at the algebraic maximum; it yields nothing at or below the Tsirelson bound. Across contexts, P2 is not guaranteed: a common representation with the given probabilities exists for local behaviours and fails for behaviours above the CHSH bound. (Corrected per finding F1; the earlier wording "P2 fails across contexts" was too strong.)

KCBS pentagon. The five events are pairwise exclusive along the pentagon's edges, and adjacent events are comeasurable, so additivity over the jointly represented adjacent pairs already bounds the sum at 5/2. The E principle applied to the single pentagon adds nothing beyond that bound. Reaching the quantum value sqrt(5) requires a second copy (the complement construction), from Cabello, PRL 110, 060402 (2013). (Per finding F2.)

Conclusion of the check, sharpened by the corrections: R1 alone yields no Tsirelson bound and no Lovasz-theta bound. Within contexts it gives only the algebraic maxima (CHSH) or the comeasurability bound (KCBS); the step that would bind across contexts is exactly the E principle, which is a further premise, unadopted.

## 5. What a Tsirelson bound would require (execution obligation 6)

R1 alone yields no Lovasz-theta bound and no Tsirelson bound. For the record, the published derivation (Cabello, arXiv:1406.5656, full text read 2026-12-12) shows that for general probabilistic theories admitting sharp measurements, the E principle singles out the Tsirelson bound only together with two assumptions made in steps (I) and (III) of that proof:

- Assumption (I), independence of copies: for two independent repetitions of the experiment, the joint probability of an event involving both factorizes as the product of the separate probabilities (Eq. (4) of the paper).
- Assumption (III), joint distribution for product observables: there is a joint probability distribution for the two derived product observables A0A'0 and A1A'1, conditioned on the measurement choice that attains the maximum. (Wording per finding F9: the conditioning is on the measurement choice, not on 'the state'; the phrase 'not comeasurable in general' is a gloss, not the paper's wording; in the general case the proof also uses the symmetric version of Eq. (5) for the cross products A0A'1 and A1A'0, and the printed formula appears to contain a typo.)

Normalization note: that paper uses the probability-sum form of CHSH, with local bound 3 and quantum bound 2 plus sqrt(2), about 3.414. The package uses the correlator form, with local bound 2 and quantum bound 2 sqrt(2), about 2.83. The two forms are related by the affine map S_p = 2 + S_c/2, checked at the three landmark values: S_c = 2 gives S_p = 3; S_c = 2 sqrt(2) gives S_p = 2 + sqrt(2); S_c = 4 gives S_p = 4 (per finding F10). Any Task 5 derivation must state which form it uses (execution obligation 8).

None of the E principle, sharpness, composition, assumption (I), or assumption (III) is currently a TRT premise. Any future TRT derivation of a quantum bound must adopt them explicitly as premises, or derive them, and the premise ledger must say which.

## 6. Task 1 disposition

Task 1 pass criterion (per execution obligation 8): the event logic and the representation map are stated explicitly, each premise R1 needs is marked entailed or independent, the cross-context step is identified and not taken, and the guard on counterfactual definiteness is recorded. On revision under the Advisor's verification of 2026-12-14 (RETURN FOR REVISION, findings F1 to F10), the counterfactual-definiteness guard is discharged at the TRT level by registering premise P5 (no global joint distribution) openly in the ledger, and the package's Task 1 text is aligned to say so; the alternative of narrowing Task 1's requirement was not taken. Findings F1 to F7 are applied in the text above; F8 to F10 are also applied (vocabulary argument and contract citation in section 2, (III) wording in section 5, affine map in section 5). Disposition: Task 1 revised, pending Advisor re-verification of the diff. Open items carried forward: sharpness and composition primitives (Task 3), the E principle's status for TRT (unadopted premise; adopting it is an axiom-level decision for JD), and the registry obligation question (execution obligation 11). Task 2 does not start until re-verification returns.

Human-Curated, AI-Enabled (HCAE)
