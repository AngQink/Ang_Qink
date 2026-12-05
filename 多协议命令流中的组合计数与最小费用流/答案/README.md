# 多协议命令流中的组合计数与最小费用流 / Combinatorial Counting and Minimum-Cost Flow in a Multiplexed Stream

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 设置流量后执行其余四类查询 / Patch a flow network and query the other modules

流网络 patch 后费用 −5。二次目标 7 无解，Euler 为零词余数但有 3 个项链，镜像各数为 1，文法只有 a 可生成。

The flow patch gives cost −5. Quadratic target seven is impossible, Euler has a zero word residue and three necklaces, mirror counts one of each kind, and only a is derivable.

[预期输出 / Expected output](../题目/workspace/samples/sample_00.expected.ndjson)

### 2. 区别不同模块里的同号快照 / Keep identical snapshot IDs separate

镜像、二次、Euler 和流网络分别保管同号存档。目标 0 不可行，但流网络仍有成本 −4，Euler 五词一项链。

Each prefix keeps its own snapshots. Quadratic target zero is impossible, while flow has cost −4 and Euler has five words in one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_01.expected.ndjson)

### 3. 锁边不可行与其他协议成功共存 / Separate an infeasible pinned flow from other successes

二次目标 3 有 16 解。流查询的两条锁边不相容，返回不可行；后面的文法空串和 Euler 仍可成功。

Quadratic target three has 16 solutions. The two flow pins conflict, but the later epsilon derivation and Euler query still succeed.

[预期输出 / Expected output](../题目/workspace/samples/sample_02.expected.ndjson)

### 4. 空平衡网络的零成本 / Recognize a feasible zero-cost flow

二次目标 6 有 16 解，Euler 有两词两项链。当前流网络可行且成本为零，不要将零成本当作失败。

Quadratic target six has 16 solutions and Euler has two words and two necklaces. The flow is feasible at zero cost.

[预期输出 / Expected output](../题目/workspace/samples/sample_03.expected.ndjson)

### 5. 连续修改流网络后重新求解 / Reoptimize after consecutive flow patches

两次 tide_patch 后用最新约束求出成本 2。二次目标 6 有 8 解，文法 aab 和 abb 都无推导，Euler 有两词一项链。

Use both tide patches to obtain cost two. Quadratic target six has eight solutions, grammar rejects aab and abb, and Euler has two words in one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_04.expected.ndjson)

### 6. 负费用流与较大的同余解数 / Handle negative flow cost and a large solution count

流查询最优成本 −10；二次改项后目标 40 有 8192 个解。文法空串及 a 无推导，Euler 仍返回一个词和项链。

Flow costs −10. After quadratic edits, target 40 has 8192 solutions. Grammar rejects both epsilon and a, while Euler still returns one word and necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_05.expected.ndjson)

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 统一分派输入输出，五种子协议分别保存状态。前四种模块的解析和算术独立运行，并各自为代价较高的查询维护缓存。
2. 新增加的最小费用流模块先处理锁定边、下界和供需，再在可行流上做费用缩放。零约化费用残量图支持流量调整而保持费用。用它分别规范化边向量和求单边的最优取值区间。
3. 交错锁定求解、取消锁定和快照恢复。锁定只用于当前请求，规范化的逐边限制不能带到区间查询，更不能留给其他模块。

## English

### Solution

1. Use one dispatcher and separate state for all five protocols. The first four modules parse and compute independently, maintaining their own caches for expensive queries.
2. For the new flow module, handle fixings, lower bounds, and balances before cost-scaling a feasible flow. The zero-reduced-cost residual graph allows changes that preserve the objective. Use it to canonicalize the edge vector and to compute optimal intervals for individual edges.
3. Interleave pinned solves, unpinned solves, and snapshot restore. A pin applies only to the current request, and edge fixings used for canonicalization must not carry into interval queries or other modules.

[完整解答 / Solution](penta.py)
