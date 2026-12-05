# 动态森林的最大权独立集 / Maximum-Weight Independent Sets in Dynamic Forests

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 断边和连边后的连通分量 / Update components after cutting and linking

断边后 0 所在分量只有两个点，最优权重 4，0 和 3 不连通。连接后强制选 0 与 2 合法，权重 4+5=9。

After the cut, node 0 has a size-two component with optimum 4 and is disconnected from 3. After the link, forcing 0 and 2 in is feasible with weight 9.

### 2. 精确比较超过 64 位的总权重 / Compare scores beyond 64 bits exactly

开始时取中心得 M，比取两个叶子的 M−1 大 1。修改后两个叶子共得 2M，必须保留精确整数。

The center initially beats both leaves by one, M versus M−1. After the change, selecting both leaves gives 2M. Use exact integer arithmetic.

### 3. 负权顶点被强制选入 / Handle forced negative weights

两端不相邻，强制查询可行且权重为 −2⁶⁴。无约束时空集权重 0 且唯一。可行性独立于权重正负。

The endpoints are nonadjacent, giving a feasible forced score of −2⁶⁴. The empty set is the unique unconstrained optimum with score zero.

### 4. 计数模合数后为零 / Count modulo a composite across query roots

最优都排除负权点，剩下一个孤点和一条边，共 2×3=6 种最优解。所有根都返回权重 0、方案数 0 模 6。

Every optimum excludes the negative node. An isolated vertex and an edge give 2×3=6 optima, so all roots report weight zero and count zero modulo 6.

### 5. 计入查询路径外的分支 / Include branches outside the queried path

选择 0 和 2 排除中间的 1，路径外的 3 仍能选，总权重 108。第二组条件强制选相邻点，返回不可行。

Forcing 0 and 2 excludes 1 and still lets the off-path node 3 contribute 100, making the optimum 108. Forcing adjacent 1 and 3 is infeasible.

### 6. 保持输入打开时返回结果 / Flush replies before EOF

每条命令执行后立即 flush。零权单点选与不选都最优，各 1 种，合计 2 种。

Flush after every operation. The one zero-weight node has one optimum in each inclusion state, so the combined count is two.

### 7. 逐行重放森林样例 / Replay the forest example

样例断开 0–2 后对 1、2 的查询返回不连通；把 2 连到 1 后再按新分量合并选入和排除状态。逐行核对预期输出。

After cutting 0–2, the query involving 1 and 2 is disconnected. After linking 2 to 1, combine the inclusion and exclusion states over the new component.

### 8. 零余数与可行性 / Separate a zero residue from infeasibility

中心不选时两个叶子各有两种选法，4 种取模为 0 但可行。选中心贡献 1 种。相反条件作用在同一点才不可行。

Excluding the center gives four optima, so the count is zero modulo 4 while feasible. Selecting it adds one optimum. Contradictory states on one node are infeasible.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 树形 DP 对每个边界保留选中与未选中状态。每个值是最优权重和达到该权重的方案数。合并独立子树时权重相加、计数相乘，取最大时同权计数相加。用不可达标记区分不可能与模意义下计数为零。
2. 用链切树维护首选路径，将路径边界转移合并为矩阵，并单独记录虚子树贡献。`access` 改变首选边时，虚贡献与路径贡献都要更新。连边、删边、改权和换根都复用这套维护。
3. 查询时临时屏蔽不符合选点约束的状态，再恢复原状态。多点查询要先判断同一连通分量还是两个分量，后者独立合并。按复杂度分析应计入首选路径变更及虚贡献维护两部分。

## English

### Solution

1. Keep selected and unselected boundary states in a tree DP. Each stores the best weight and the number of ways to attain it. Independent merges add weights and multiply counts. Taking the maximum adds counts on ties. An unreachable marker distinguishes impossibility from a count that vanishes modulo the modulus.
2. Maintain preferred paths in a link-cut tree. Compose boundary transitions as matrices and track virtual-subtree contributions separately. When access changes a preferred edge, update both kinds of contributions. Reuse these operations for link, cut, weight changes, and rerooting.
3. For a query, temporarily disable states that violate its vertex constraints, then restore the original state. For two vertices, first distinguish a shared component from separate components. In the latter case combine the independent results. Complexity depends on both preferred-path changes and maintenance of virtual contributions.

[完整解答 / Solution](forest.py)
