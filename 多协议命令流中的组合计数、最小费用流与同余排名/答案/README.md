# 多协议命令流中的组合计数、最小费用流与同余排名 / Combinatorial Counting, Minimum-Cost Flow, and Congruence Ranking in a Multiplexed Stream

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

### 7. 给定前缀下的线性同余排名 / Rank linear congruences under a prefix

前缀 [2] 固定首坐标，剩余同余只允许 y=0 和 2。按字典序反查，越界返回 null，探针按更小的合法向量计数。

Prefix [2] fixes the first coordinate and the remaining constraint allows y=0 and 2. Unrank in order, use null for overflow, and count strictly earlier valid vectors for probes.

[预期输出 / Expected output](../题目/workspace/samples/sample_06.expected.ndjson)

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 六个模块各自处理 `init`、更新、快照和查询。分派器不解释子协议的字段，只传入去掉前缀后的命令名和原始字段。
2. 线性同余模块拆分各行的素幂因子，为各变量后缀缓存列生成的像。前缀给定后扣除其贡献，通过剩余向量的可达性和纤维大小计数，再按可行前缀块执行排名和反查。
3. 公开用例 `sample_06` 专门触发新增线性同余路径。其余组合用例检查其他模块的交错执行。不同模块使用相同编号时，只从自身的状态和缓存中查询。

## English

### Solution

1. Each of the six modules owns initialization, updates, snapshots, and queries. The dispatcher does not interpret the subprotocol fields. It passes along the operation without its prefix and the original fields.
2. The linear-congruence module factors row moduli into prime powers and caches the column image for each variable suffix. Subtract each fixed prefix, test whether the residual vector is reachable, and use fiber sizes to count solutions and rank or unrank by prefix blocks.
3. Public case `sample_06` specifically exercises the added linear-congruence path. The other cases exercise interleaving of the earlier modules. A module must use only its own state and cache even if another module uses the same identifier.

[完整解答 / Solution](hex.py)
