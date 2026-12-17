# WP-TRT2-PAR Task 2 (partial): candidate definition of A0

**Status:** Working candidate, approved by JD on 2026-12-12 as the registered candidate for Tasks 3 and 4. Not adopted. No foundations, axioms, registry, or canonical-synthesis text changes on the strength of this note. Adoption decision point: after Task 3's bridge-removal check (see Sequencing).
**Authority:** JD approval in the TRT v2 channel, 2026-12-12 at 18:51 CT, of the candidate definition and recommendations as presented in that channel.
**Clarification:** JD ruling in the TRT v2 channel, 2026-12-16, accepting the recommended disposition of Advisor verification findings 1, 7, and 8 (PR #10 verification, 2026-12-14): the codomain is re-typed on an Obtains-independent sort, BR-A0's variable ranges over that sort, and BR-A0's modal strength is stated. The same ruling declares the stage step (verification finding 5) and the iteration gloss (finding 6). The candidate's status is unchanged: working candidate, not adopted.

## Candidate definition

A0 (Action): primitive actualizing efficacy. The primitive efficacy by which a determinate actuality obtains from a specification. Signature:

A0 : Spec(L3) -> Det

where Spec(L3) is the class of specifications (content supplied by I-infinity) admissible under L3 and standing at the actualizable stage (clause 4), and Det is the sort of determinate contents: fully specified values chi, individuated by their content, whose membership conditions make no reference to Obtains and no reference to A0. Act, the class of determinate actualities, is the subcollection of Det on which the independent predicate Obtains holds; Act is not the codomain. The range of A0 is a subcollection of Det, and whether it coincides with Act is the content of the bridge principle BR-A0 below, not a consequence of the typing.

1. Primitivity. A0 is not defined in terms of Obtains, transition, time, or any prior actual state. Obtains stays an independent predicate. That Obtains(x) holds exactly when x is in the range of A0 is a separate bridge principle (BR-A0, pre-registered below), not part of this definition.
2. Input standing. The argument of A0 is a specification qua content. A specification is not an entity awaiting actualization and carries no ontological standing of its own; A0 does not select from a domain of nonactual things.
3. Predecessor-freedom. A0 applied to a specification requires no antecedent actual state. Where an antecedent actual state exists and actualization proceeds relative to it, the induced map from that state to its successor is a derivative representation, the step-by-step projection of A0. That projection is what TRT-M0 and the TO-1 contract formalize as the step operator; it is not A0 itself.
4. Partiality and determinacy. A0 is partial: not every L3-coherent specification is in its domain, since physical admissibility constrains beyond coherence. The domain is declared as the actualizable stage: Spec(L3) in the signature denotes specifications that are L3-admissible and physically admissible, the actualizable stage of AX-5. The step from L3-coherence to actualizable standing is the admissibility assessment (the debt to TO-6 recorded below); it is not part of A0, and A0 does not perform it. Where defined, A0 yields a single determinate chi, not a set of candidates.
5. Non-temporality. Nothing in the signature orders values in time. Sequential actualization is the special case of iterated, conditioned application. Iterated here names an order of application (a conditioning structure over applications), not a time order.

## Premise ledger addition: BR-A0 (pre-registered)

BR-A0 (bridge principle; status: pre-registered candidate axiom, not a definition, not yet an axiom of TRT): for every determinate content x, where x ranges over Det, Obtains(x) if and only if x is in the range of A0. Modal strength: the biconditional is asserted as necessary, true in every admissible interpretation of the theory, not merely in the intended model. Under the clarified typing both directions carry content: the left-to-right direction (whatever obtains is yielded by A0; no A0, no actuality) is the necessity claim, and the right-to-left direction (whatever A0 yields obtains) is a substantive claim about A0, not a typing consequence, because Det is typed independently of Obtains.

Range membership (Advisor verification carry-forward, 2026-12-17): x is in the range of A0 if and only if there exists an input s in the domain of A0 (an actualizable specification) with A0(s) = x. Range membership is therefore existential over specifications, and BR-A0 depends on clause 2's denotation account (what a specification denotes; owed under PAR review finding 4): no range witness may be relied on in an argument until that account is recorded.

Consequences recorded at registration: BR-A0 is the necessity claim in premise form. Any Task 4 result that depends on BR-A0 is conditional on it and must be reported as such. Task 3 must rerun the static-actualist model with BR-A0 removed (the bridge-removal check). The pre-declared registry outcome, if necessity proves to rest on BR-A0 alone, is a split of TRT2-C01 into a conditional theorem plus a kept axiom, decided by JD at the adoption point.

## Recorded qualifications

- Clause 2 (input standing) is flagged as the clause most likely to be revised by the Task 3 model work. The denotation account owed under Advisor finding 4 (what the input denotes, and whether that reading commits TRT to nonactual entities) remains an open Task 2 obligation.
- Clause 4's "physical admissibility" names a debt to TO-6 (physical admissibility, open per the typed-ontology contract) and to the actualizable stage of AX-5, not to AX-4 (corrected at verification, 2026-12-14, finding 3: AX-4 is Irreducibility). Separately, how AX-4 is reduced in a Task 3 model that drops A is restored as an open Task 3 obligation, per the PAR review's finding 9, which had dropped out of this ledger.
- Semantic witness (Advisor finding 3, corrected at verification, 2026-12-14, finding 2): the witness obligation is theory-relative. With BR-A0 in force, two interpretations agreeing on the extension of Obtains agree on the range of A0 and can differ only in its graph or its domain; without BR-A0, they may also differ in range. The Task 3 static-actualist model as specified (no A0 at all) cannot by itself serve as the witness. Either the Task 3 model is extended to carry two A0 interpretations, or the witness is recorded as a separate construction. Open obligation.

- Predecessor-free realization (PAR review finding 4, recorded at verification, 2026-12-14, finding 4): clause 3 states predecessor-freedom, and exhibiting one predecessor-free realization is owed; it may share Task 4's non-vacuity model.
- Stage step (verification finding 5): discharged by JD's clarification ruling of 2026-12-16. A0's inputs are declared actualizable (signature and clause 4 above), and the admissible-to-actualizable step is named as the admissibility assessment, owed to TO-6.
- Step projection (verification finding 6): the claim that the TRT-M0 and TO-1 step operator is A0's step-by-step projection is asserted in clause 3, not shown; showing it is owed under Task 5. The companion gloss is discharged by the 2026-12-16 clarification: clause 5's "iterated" is declared an order of application, not a time order.
- Task 4 timing (verification finding 9): Task 4 is stated against the candidate exactly as registered, including any JD clarification of BR-A0. If the adoption decision revises the candidate, the revision re-registers and Task 4 restarts from the revised text.
- JD clarification (verification findings 1, 7, 8): ruled by JD in the TRT v2 channel, 2026-12-16, accepting the recommended option, and applied in this note as clarified above: the codomain is re-typed on Det, a determinate-content sort defined without reference to Obtains or A0; BR-A0's variable ranges over Det; BR-A0's modal strength is stated as necessary across admissible interpretations. Task 3 and Task 4 are stated against the candidate as clarified. Verification (thinx-003, 2026-12-17): PASS. Findings 1, 5, 6, and 7 are closed, and finding 8's modal requirement is closed; one ledger carry-forward (range membership and the clause 2 denotation dependency) is recorded in the premise ledger section above. BR-A0 remains a pre-registered candidate axiom; adoption remains JD's decision after Task 3's bridge-removal check.

## Sequencing

Task 3 (static-actualist model, brute and necessitarian variants, against the named base theory TRT minus AX-3) runs before Task 4 formalization. Task 4 proceeds only against the definition and premise ledger as registered here, including the non-vacuity check recorded in the work package.

Human-Curated, AI-Enabled (HCAE)
