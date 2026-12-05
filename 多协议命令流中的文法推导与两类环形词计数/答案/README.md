# 多协议命令流中的文法推导与两类环形词计数 / Grammar Derivations and Two Circular Word Counting Models in a Multiplexed Stream

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 分别维护两类环形词计数 / Keep the two circular-word calculations distinct

Euler 查询的词数为零余数但项链为 1，镜像查询无合法词。用各自的计数模数和邻接关系，文法改权不改两个环形词状态。

Euler reports a zero word residue with one necklace, while mirror has no valid word. Use each module's own modulus and adjacency despite grammar edits.

[预期输出 / Expected output](../题目/workspace/samples/sample_00.expected.ndjson)

### 2. 同号存档与禁用文法规则 / Separate repeated snapshots from grammar toggles

多个 Euler save 只更新 Euler 槽。禁用文法规则后 bb 不可生成，但 Euler 仍有一个词和一个项链。

Euler saves update only Euler slots. Grammar toggles make bb impossible while Euler still reports one word and one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_01.expected.ndjson)

### 3. 执行加环更新后求词数 / Count with Euler's updated edge inventory

镜像初始查询各得一个轨道，aa 的文法查询失败。Euler 加环后应结合新的边重数重新计算，得到一个词和一个项链。

The first mirror query has one of each orbit and the grammar cannot derive aa. After the cycle edit, Euler recomputes from the new edge counts and finds one word and one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_02.expected.ndjson)

### 4. 区分可行性与零余数 / Distinguish feasibility from zero residues

镜像得到两个词、两个项链和两个手链。Euler 的输出可行，但词数和项链数都取模为 0。

Mirror returns two words, necklaces and bracelets. Euler is feasible even though its word and necklace residues are both zero.

[预期输出 / Expected output](../题目/workspace/samples/sample_03.expected.ndjson)

### 5. 镜像无词不阻碍另一环形词查询 / Keep Euler results independent of empty mirror counts

镜像返回三个零。文法开关与改权只作用自己，Euler 循环更新后仍得到一词一项链。

Mirror returns three zeros. Grammar toggles and weight updates affect its own state, and the updated Euler inventory still gives one word and one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_04.expected.ndjson)

### 6. 拒绝多次不合法推导而保留环形词结果 / Reject invalid derivations without changing Euler results

用当前文法状态拒绝 a、ab、aa；同时 Euler 状态的合法词共 2 个，旋转为一个项链，镜像的存档不修改它。

Reject a, ab and aa under the current grammar. Euler has two words in one necklace; saving mirror state must not affect it.

[预期输出 / Expected output](../题目/workspace/samples/sample_05.expected.ndjson)

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 流式分派保留三个独立状态机，分别处理固定边重数环形词、最优文法推导及带权环形词。初始化、保存、恢复与缓存失效只影响收到命令的模块。
2. 固定边重数的计数用矩阵树行列式与欧拉通路公式。加权文法用区间图表求最优代价与规范见证。带权环形词用多项式转移矩阵与群计数求旋转、反射及周期分类。两种环形词状态既不共享图也不共享余数模数。
3. 将前缀查询、文法快照加载和带权环形词边更新交错运行。在一次 `init` 后重跑其他模块的同一查询，结果应保持一致。

## English

### Solution

1. Dispatch the stream to three independent state machines for prescribed-edge circular words, optimal grammar derivations, and weighted circular words. Initialization, save, load, and cache invalidation affect only the addressed module.
2. Count prescribed-edge words using matrix-tree determinants and an Euler-trail formula. Use a span chart for minimum-cost grammar derivations and canonical witnesses. Use a polynomial transfer matrix and group counting for weighted-word rotations, reflections, and periods. The two circular-word states share neither graph nor residue modulus.
3. Interleave prefix queries, grammar snapshot loads, and weighted-word edge updates. After reinitializing one module, repeating an unchanged query in another module should give the same result.

[完整解答 / Solution](triplex.py)
