# 双协议命令流中的文法推导与环形词计数 / Grammar Derivations and Circular Word Orbits in a Multiplexed Stream

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 区分免费循环和不可生成单词 / Distinguish free cycles from unproductive words

文法的 a 查询可达免费循环，所以最低费用为 2 且方案无限；bacc、b 和 bbbd 无推导。用不同状态分别处理 parse 与 minways。

The a query reaches a free cycle, yielding cost two and infinitely many optima. bacc, b and bbbd are unproductive; parse and minways track their own fields.

[预期输出 / Expected output](../题目/workspace/samples/sample_00.expected.ndjson)

### 2. 两套状态的改权和清零 / Keep updates and zero results in separate states

镜像库存修改会把结果从 8 个词变为 0。穿插的 parse 和 minways 继续使用各自启用规则，镜像边的修改不能改变文法。

The mirror inventory edit changes eight words to zero. Interleaved parse and minways use only their enabled grammar rules, unaffected by mirror edges.

[预期输出 / Expected output](../题目/workspace/samples/sample_01.expected.ndjson)

### 3. 空串的费用与无限性变化 / Update the cost and infinitude of epsilon derivations

初始化后空串能以费用 1 有限推导；改权后同一状态可费用 0 且无限。镜像查询保留 4 个词、4 个项链和 4 个手链。

The initial empty word has finite cost-one derivations; later weight updates give cost zero and infinitely many. Mirror still reports four words, necklaces and bracelets.

[预期输出 / Expected output](../题目/workspace/samples/sample_02.expected.ndjson)

### 4. 交错处理无词和无推导 / Handle empty orbit sets and impossible derivations

镜像请求在给定邻接和库存下返回零计数。生成 db、aab 等串的状态也不可达，分别输出对应协议的完整结构。

The mirror constraints yield zero counts. Grammar states for db, aab and the other requested words are unreachable. Return the appropriate full shape for each protocol.

[预期输出 / Expected output](../题目/workspace/samples/sample_03.expected.ndjson)

### 5. 更新后切换最小空树大小 / Change the smallest epsilon tree across updates

空串 minways 先得到 2047 节点，改规则费用后变 255，后续又回到 2047。按状态复用树计数，并让镜像查询独立从 0 变为 1。

Minimum sizes for epsilon go from 2047 to 255 and back. Reuse counts for the appropriate grammar state while mirror counts independently change from zero to one.

[预期输出 / Expected output](../题目/workspace/samples/sample_04.expected.ndjson)

### 6. 大空树与恢复文法状态 / Count a large epsilon tree across grammar restore

恢复文法存档后继续处理边和权重。空串最小树有 67,108,863 节点，可用 DAG 计数。镜像余数 1 的查询持续无合法词。

Apply grammar restore independently of edge and weight updates. A DAG represents the 67,108,863-node epsilon tree; the residue-one mirror queries all yield zero words.

[预期输出 / Expected output](../题目/workspace/samples/sample_05.expected.ndjson)

### 7. 修改镜像边移除唯一环形词 / Remove the sole mirror word by editing an edge

首次镜像查询只有一个合法词，边更新后变成零。文法对 c 和 ca 的失败查询仍按文法状态计算。

The first mirror query has one valid word, then the edge edit removes it. The grammar queries for c and ca remain impossible in their own state.

[预期输出 / Expected output](../题目/workspace/samples/sample_06.expected.ndjson)

### 8. 超宽文法代价与镜像查询交错 / Interleave wide derivation costs and orbit queries

aa 的费用为 2(2⁶³−1) 且有无限多个最优推导，空串的最小见证为一个节点。镜像流始终各得一类。

The word aa costs 2(2⁶³−1), with infinitely many optima, while epsilon needs a one-node witness. Mirror independently reports one orbit of each kind.

[预期输出 / Expected output](../题目/workspace/samples/sample_07.expected.ndjson)

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将一行 JSON 的命令按首个下划线切为模块前缀和子命令，只转交给对应状态机。初始化仅替换该模块，快照槽、模数和缓存都不共享。每条命令处理完立即输出并刷新。
2. 文法子系统维护区间超图。先传播最小代价，再分别统计所有最优推导与其中的最少节点推导。规范见证使用子树大小和规则顺序。环形词子系统用带权转移矩阵、反射轴折叠和因子反演得到各类轨道。
3. 对照测试时交错初始化两套协议，再用相同快照编号分别保存和恢复。组合用例同时检查 `ink_minways` 的独立答案和环形词结果。

## English

### Solution

1. Split each JSON command at the first underscore, then dispatch the operation to its own state machine. Initialization replaces only that module. Keep snapshot slots, moduli, and caches separate. Emit and flush exactly one response per command.
2. The grammar module uses a span hypergraph. Propagate minimum cost first, then count all optimal derivations and the optimal derivations with the fewest nodes separately. Use subtree sizes and rule order for canonical witnesses. The circular-word module uses weighted transfer matrices, reflection folding, and divisor inversion.
3. To test dispatch, interleave the two initializations and save and restore both with the same slot number. Combined cases check `ink_minways` independently of circular-word output.

[完整解答 / Solution](duplex.py)
