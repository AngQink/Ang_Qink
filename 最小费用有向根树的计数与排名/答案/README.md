# 最小费用有向根树的计数与排名 / Counting and Ranking Minimum-Cost Arborescences

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 平行入边和等价最小树 / Count equal-cost trees containing parallel choices

进入顶点 1 的两条边和进入顶点 2 的两条边分别同价，共 2×2=4 棵树，费用 7。按顶点顺序比较入边编号。

There are two equal-cost choices into each of vertices 1 and 2, giving four trees of cost seven. Compare incoming edge IDs in vertex order.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":7,"count":4,"at":[[2,3],[9,3],null],"probes":[{"before":1,"member":false},{"before":3,"member":true},{"before":2,"member":false}],"uses":[2,2,0]}
~~~

</details>

### 2. 根节点独立时的空树 / Allow the empty rooted tree

单节点已满足从根可达，空入边向量是唯一零费树。试图锁定根的入边则违反根的定义。

One root is already reachable, so the empty edge vector is the unique zero-cost tree. A pinned incoming edge to the root is infeasible.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":0,"count":1,"at":[null,[],null],"probes":[{"before":0,"member":true},{"before":0,"member":true}],"uses":[0,0]}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
~~~

</details>

### 3. 先检查根对所有点可达 / Check reachability from the chosen root

分别从指定根沿启用边搜索。两个根都无法到所有顶点，所以两次查询都没有合法根树。

Search along enabled edges from each requested root. Neither reaches every vertex, so both queries are infeasible.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
~~~

</details>

### 4. 为闭环选付费入口 / Choose a paid entry into a closed component

局部最低入边可形成闭环。收缩该分量并选择从外部进入的最小额外费用，再合并入口对应的内部树数，此例成本 1、三棵。

Cheapest incoming edges can form a closed cycle. Contract it, pay the smallest entry surcharge, and count interior trees for each optimum entry. The case costs one with three trees.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],[20,8],null],"probes":[{"before":0,"member":true},{"before":1,"member":true}],"uses":[1,1,2,1,1]}
~~~

</details>

### 5. 多层收缩和指定入口 / Count nested contractions and a specified entry

递归收缩未可达的紧边源分量。把每条入口的内部根树数乘上去，固定 68 后同样是成本 −3，方案由 5 棵减到 2 棵。

Recursively contract unreached tight source components and multiply each entry by the number of interior trees. Pinning edge 68 preserves cost −3 but reduces five optima to two.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-3,"count":5,"at":[[21,67,50,31],[51,12,68,31],null,null],"probes":[],"uses":[2,2,1,5,0,3,2,2,1,2]}
{"possible":true,"cost":-3,"count":2,"at":[[51,11,68,31],[51,12,68,31],null,null],"probes":[],"uses":[0,2,0]}
~~~

</details>

### 6. 锁定闭环导致不可行 / Reject a cycle of forced edges

边 8、9 同时固定会让环无法拆开，根进入不了。只固定 8 时另一条入边仍能换成从根方向进来的合法边。

Pinning 8 and 9 locks a cycle that cannot be opened to the root. Pinning only 8 still allows a different incoming edge to connect the component.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"cost":null,"count":0,"at":[null],"probes":[],"uses":[0,0]}
{"possible":true,"cost":1,"count":2,"at":[[1,8],[20,8],null,null],"probes":[],"uses":[]}
~~~

</details>

### 7. 同一顶点不能有两条固定入边 / Reject two pinned incoming edges to one head

2、9 指向同一非根点，同时要求二者违反唯一入边。只固定 9 后还有两个顶点 2 的合法选择。

Edges 2 and 9 enter the same nonroot vertex, violating its unique incoming edge. Pinning just 9 leaves two legal choices for vertex 2.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":true,"cost":7,"count":2,"at":[[9,3],[9,8],null,null],"probes":[],"uses":[0,2]}
~~~

</details>

### 8. 换根后重新校验锁边 / Revalidate pins when changing roots

每次以新的根重建入边约束。边 200 在根为 0 时不能固定，改根为 1 后合法，最优成本为 −1。

Rebuild incoming-edge constraints for each root. Edge 200 cannot be pinned with root zero, but is valid with root one at cost −1.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-1,"count":1,"at":[[200,9],null],"probes":[],"uses":[0,0,1,1]}
{"possible":true,"cost":-1,"count":1,"at":[[200,8],null,null,null],"probes":[],"uses":[]}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":true,"cost":-1,"count":1,"at":[[200,8],null,null,null],"probes":[],"uses":[]}
~~~

</details>

### 9. 忽略自环和禁用边 / Filter loops and disabled edges

固定自环或禁用边都不可行。只改禁用边费用暂时无效；启用后才进入最优候选，成本降为 −9。

Pinning a loop or disabled edge is infeasible. Changing a disabled edge's cost leaves the optimum unchanged until it is enabled, then cost drops to −9.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":true,"cost":1,"count":1,"at":[[4],null,null,null],"probes":[],"uses":[]}
{"ok":true}
{"possible":true,"cost":1,"count":1,"at":[[4],null,null,null],"probes":[],"uses":[]}
{"ok":true}
{"possible":true,"cost":-9,"count":1,"at":[[3],null,null,null],"probes":[],"uses":[0,1,0]}
~~~

</details>

### 10. 排名允许探针落在编号空隙 / Rank probes in gaps between edge IDs

排序的是实际存在且最优的入边向量。给出不存在的边号时仍可按前缀计更早的树，但成员标记为 false。

Only actual optimal incoming-edge vectors are ranked members. A nonexistent edge ID still has an insertion rank, but the probe is not a member.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":0,"count":4,"at":[[100,5],null,[9,3],[9,3]],"probes":[{"before":1,"member":false},{"before":1,"member":true},{"before":2,"member":false},{"before":4,"member":false}],"uses":[0,2,2,2]}
~~~

</details>

### 11. 锁边可能提高最优成本 / Reoptimize after pins raise the cost

先固定边 1、2，再在受限图上重新求最优成本。无锁最优成本为 1，固定后唯一可行最优的成本是 4。

Constrain edges 1 and 2 first and solve the resulting problem. The unrestricted cost is one; the pinned optimum is unique and costs four.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],null,null],"probes":[],"uses":[2,1]}
{"possible":true,"cost":4,"count":1,"at":[[1,2],null,null,null],"probes":[],"uses":[1,1,0,0]}
~~~

</details>

### 12. 恢复边权和启用状态 / Restore costs and enabled flags from snapshots

每个快照复制费用、端点及启用状态。恢复原版本的成本为 1，恢复修改版为 −10，二者不会随当前状态改变。

Copy edge costs, endpoints and enabled flags. Loading the original restores cost one; loading the changed version restores −10 independently of later edits.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],null,null],"probes":[],"uses":[]}
{"ok":true}
{"ok":true}
{"possible":true,"cost":-10,"count":1,"at":[[9,2],null,null,null],"probes":[],"uses":[]}
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],null,null],"probes":[],"uses":[]}
{"ok":true}
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],null,null],"probes":[],"uses":[]}
{"ok":true}
{"possible":true,"cost":-10,"count":1,"at":[[9,2],null,null,null],"probes":[],"uses":[]}
~~~

</details>

### 13. 内部分量的平行边与禁用锁边 / Count parallel nested choices and disabled pins

平行入口按各自编号计入最小树。固定 11 时先得到两个最优解；禁用 11 后同一锁定非法，去掉锁定仍有三棵最小树。

Parallel choices are distinct by ID. Pinning 11 gives two optima initially; disabling it invalidates the pin, while an unpinned query still has three optima.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-3,"count":2,"at":[[51,11,68,31],[66,11,50,31],null,null],"probes":[],"uses":[2,0,0,1]}
{"ok":true}
{"possible":false,"cost":null,"count":0,"at":[null,null,null,null],"probes":[],"uses":[]}
{"possible":true,"cost":-3,"count":3,"at":[[21,67,50,31],[51,12,68,31],null,null],"probes":[{"before":1,"member":true}],"uses":[2,1]}
~~~

</details>

### 14. 有符号大整数费用累加 / Sum wide signed tree costs exactly

同时覆盖负代价无锁树和正代价固定树。用精确整数累加三条边费用，比较时不能截断到有符号 64 位。

The case queries a negative unrestricted tree and a positive pinned one. Sum three edge costs exactly, without truncating to signed 64 bits.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-27670116110564327424,"count":1,"at":[[3,2,4294967295],null],"probes":[],"uses":[1,1]}
{"possible":true,"cost":27670116110564327421,"count":1,"at":[[6,12,18]],"probes":[],"uses":[0,1]}
~~~

</details>

### 15. 合法但更贵的树不是最优成员 / Reject a feasible but more expensive probe as a member

探针的入边向量就算组成根树，也要比较它是否达到全局最小费用。更贵时仍给它在最优集合中的插入位次。

Even a valid rooted tree must match the global minimum to be a member. For a more expensive tree, still return its insertion rank among optimal trees.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":1,"count":3,"at":[[1,8],[9,2],null,null],"probes":[{"before":0,"member":false},{"before":2,"member":false},{"before":2,"member":true},{"before":0,"member":false}],"uses":[1,2,1,1]}
~~~

</details>

### 16. 只收缩未达紧图的源分量 / Contract only source components of the unreached tight graph

紧边形成强连通分量并不自动要求付入口代价。只从未达部分的源分量承担额外入口，避免把已有紧边可接入的分量重复计费。

A tight SCC alone does not imply a paid entry. Charge entries to source components in the unreached tight graph and avoid charging downstream components twice.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":4,"count":1,"at":[[10,1,9],null,null,null],"probes":[],"uses":[1,0,1,0,1,0]}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 先从根检查有向可达性，随后对每个非根顶点减去最小入边费用。若零费用图已从根可达，剩余最优树全在零费用图中，可用有向矩阵树定理计数。
2. 否则收缩尚不可达的零费用源强连通分量。按每条入边在分量内的落点计算内部根树数量，乘进该入边的权重。保留所有费用相同的入边选择，避免只返回任选一棵最优树。
3. 通过强制或禁止边反复调用最优费用与计数求解，分别求前缀分支大小和边参与次数。排名和反查按题面的边向量顺序遍历，只接受仍达到全局最优费用的分支。

## English

### Solution

1. Check directed reachability from the root, then subtract the minimum incoming cost at each nonroot vertex. If the root reaches all vertices in the zero-cost graph, all remaining optima lie in that graph and can be counted by the directed matrix-tree theorem.
2. Otherwise contract an unreachable source strongly connected component of the zero-cost graph. Multiply each entering edge's multiplicity by the number of internal trees rooted at its endpoint. Preserve all equal-cost entry choices so the count covers every optimum.
3. Evaluate prefix branch sizes and edge participation by repeatedly solving with forced or forbidden edges. Ranking and unranking traverse the specified edge-vector order and accept only branches that retain the global minimum cost.

[完整解答 / Solution](anchor.py)
