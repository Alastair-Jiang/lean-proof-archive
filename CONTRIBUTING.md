# 提交一个数学问题

## 登记原题

1. 为问题选一个稳定的英文名称。以下用 `<Name>` 表示 Lean 模块名，用 `<id>` 表示目录索引里的标识。例如 `ErdosStraus` 对应 `erdos-straus`。
2. 建立目录 `ProofArchive/<Name>/`，将 [问题说明模板](templates/problem.md) 复制为该目录的 `README.md`。填写原始出处、问题在文献中的编号或页码，以及用自己的话写出的英文题意。遇到同名的不同版本，写明本题采用的版本。
3. 在 `Statement.lean` 的 `ProofArchive.<Name>` 命名空间内定义 `def Statement : Prop := …`。逐项核对量词顺序、定义域、边界条件以及结论。分式要写清运算所在的数系和分母条件。若已知附加条件是必要的，在题意和签名中同时体现。
4. 在同目录创建 `Proof.lean`，先只写 `import ProofArchive.<Name>.Statement`。在根文件 `ProofArchive.lean` 增加 `import ProofArchive.<Name>.Proof`。个人分支可以保留尚在编写的证明。
5. 在根目录 [catalog.json](catalog.json) 的 `problems` 数组追加一条记录。用实际命名和原题链接替换下面的占位文本。新增条目沿用 `statement` 状态，`theorem` 填 JSON 值 `null`。

```json
{
  "id": "<id>",
  "namespace": "ProofArchive.<Name>",
  "status": "statement",
  "statement": "ProofArchive.<Name>.Statement",
  "theorem": null,
  "source": "https://example.org/replace-with-original-source"
}
```

## 接入证明

在 `Proof.lean` 的同一命名空间提供 `theorem main_result : Statement := …`，将省略号替换为完整证明。公开的辅助定理采用 `snake_case` 命名，并在问题说明中写明各自覆盖的范围。只有部分情形、有限区间验证或带额外假设的结论时，主条目继续使用 `statement`。主定理就绪后，在同一次提交中把状态改为 `proved`，把 `theorem` 改为 `ProofArchive.<Name>.main_result`。

## 在仓库根目录验证

```sh
lake build --wfail
python scripts/check_catalog.py
```

Windows 如使用 Python 启动器，可将 `python` 换成 `py -3`。尚未安装 Lean 时，`python scripts/check_catalog.py --structure-only` 可以离线检查目录和登记信息。提交证明时运行上面两条完整命令。

公开声明须符合登记的签名。发布检查接受的传递公理依赖为 `propext`、`Classical.choice` 和 `Quot.sound` 的任意子集。若检查报告 `sorryAx`，可在导入相应模块后运行 `#print axioms ProofArchive.<Name>.main_result`，再沿所用引理排查未完成的证明。人工核对 Lean 签名与原题的对应关系，并在拉取请求里注明表述或假设的变动。

参考 [Lean 证明验证说明](https://lean-lang.org/doc/reference/latest/ValidatingProofs/)、[mathlib 命名约定](https://leanprover-community.github.io/contribute/naming.html)。
