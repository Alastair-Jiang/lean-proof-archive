# Lean Proof Archive

A personal collection of mathematical problem statements and proofs in Lean 4. The [catalog](catalog.json) lists each statement, its source, and the name of a proof when one has been supplied.

| Problem | Lean statement | Proof entry point |
| --- | --- | --- |
| [Erdős–Straus conjecture](ProofArchive/ErdosStraus/README.md) | [`ProofArchive.ErdosStraus.Statement`](ProofArchive/ErdosStraus/Statement.lean) | [Proof.lean](ProofArchive/ErdosStraus/Proof.lean) |

The initial catalog contains one statement and no proof. The status `statement` means the proposition has been recorded. For `proved`, consult the named theorem and the successful verification run for the **same commit**. A passing build of a statement-only entry establishes that its code compiles.

## Reproduce a revision

Install [Lean with Elan](https://lean-lang.org/install/) and Python 3.10 or later. From a checkout of this repository, run the following commands in the directory containing `lean-toolchain`. When reproducing a citation, first check out its commit.

```sh
lake exe cache get
lake build --wfail
python scripts/check_catalog.py
```

The project pins Lean and mathlib in [lean-toolchain](lean-toolchain) and [lake-manifest.json](lake-manifest.json). GitHub Actions also audits the public library for transitive axiom dependencies. The allowed set is `propext`, `Classical.choice`, and `Quot.sound`. Review the original problem alongside its Lean statement when assessing what a theorem establishes. [Lean community verification guide](https://leanprover-community.github.io/did_you_prove_it.html)

## 从哪里开始写

第一题的 [Statement.lean](ProofArchive/ErdosStraus/Statement.lean) 定义了待证命题。将你自己的证明写入 [Proof.lean](ProofArchive/ErdosStraus/Proof.lean)，最终定理的签名是 `theorem main_result : Statement`。只完成某个情形时，可以先提交带有准确假设的引理。新增题目、登记证明和发布前的检查见[中文提交指南](CONTRIBUTING.md)。

## Cite a result

Record the problem, the fully qualified theorem name, the Git commit, and a permalink to its declaration. On GitHub, open the Lean file and press **y** to get a link fixed to that commit. Cite the original mathematical source separately from the formalization.
