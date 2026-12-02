# Replace with the problem title

## Source and statement

**Source.** Give the original author, title, year, problem or theorem number (or page), and a stable URL or DOI.

**Statement in English.** Restate the chosen version in your own words, including all hypotheses and the exact conclusion. Name the version if several formulations circulate.

## Formal statement

[Statement.lean](Statement.lean) defines `ProofArchive.<Name>.Statement`.

| Part of the original problem | Representation in Lean |
| --- | --- |
| Variables and domains | List types, coercions, and the meaning of operations such as division. |
| Quantifiers and hypotheses | Record the quantifier order, boundary cases, and any positivity or distinctness conditions. |
| Conclusion | State what follows for every allowed input. |

If you use a reformulation, give a reference or a checked lemma that justifies the change. Record any remaining equivalence question.

## Proof and citable declarations

**Status.** Use the catalog value `statement` or `proved`.

**Proof outline.** Describe the intended steps and identify which have Lean proofs. If a proof is pending, say so in one sentence.

| Fully qualified declaration | Role and exact scope | Source link |
| --- | --- | --- |
| `ProofArchive.<Name>.Statement` | Formal statement | [Statement.lean](Statement.lean) |

Add a row for each result readers can cite. Once complete, include `ProofArchive.<Name>.main_result` from [Proof.lean](Proof.lean). For published citations, use a GitHub permalink to the file and declaration at the specific commit.

## Credits and citation

**Original problem.** Give the author and bibliographic reference.

**Proof.** Credit the mathematical proof and its source when a proof is included.

**Lean formalization.** List names or handles, identify contributions, and link any adapted Lean code to its upstream source.

**Cite this version.** Give the formalization authors, problem title, repository, commit or release, and permanent URL.
