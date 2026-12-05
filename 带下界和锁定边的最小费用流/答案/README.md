# 带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 零边网络 / Use the empty flow on a zero-edge network

单点平衡为零，空流满足守恒且费用为零。流量和查询范围都返回空数组。

The one vertex is balanced and the empty flow is feasible at cost zero. Return empty flow and range arrays.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":0,"flow":[],"ranges":[]}
~~~

</details>

### 2. 拒绝总平衡非零 / Reject a nonzero total balance

每条边对全图平衡的正负贡献互相抵消，所以两个 +1 无法同时满足。先检查平衡总和即可判定不可行。

Every edge's contributions to total balance cancel. Two demands of +1 cannot both be met; the nonzero sum detects this immediately.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false}
~~~

</details>

### 3. 处理负费用自环及锁定 / Handle negative loops and pins

自环不改顶点平衡。负费边取最大允许流，零费边在最优范围内按编号最小化；锁住最后一条边后最优费用仍为 −14。

Self-loops do not alter balance. Saturate negative-cost loops and minimize free ties by ID. The later pin still permits minimum cost −14.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-14,"flow":[[0,3],[18,1],[4294967295,1]],"ranges":[[3,3],[1,4],[1,1]]}
{"possible":true,"cost":-14,"flow":[[0,3],[18,1],[4294967295,3]],"ranges":[[3,3]]}
~~~

</details>

### 4. 平衡为零也可能送不出流 / Reject an insufficient routing capacity

总供需相等只给必要条件。用边容量组成的可行网络检查能否送满所需流；这张图达不到 2。

Balanced total supply and demand are necessary. Check reachability and capacity for the full required flow; this network cannot send two units.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false}
~~~

</details>

### 5. 利用负费循环降低费用 / Use a negative-cost circulation

零平衡也允许沿循环送同量。两条边各送 2 时成本 −6；把一条锁到 1 后两条都只能送 1，成本 −3。

Zero balance still permits equal flow around a cycle. Two units per edge cost −6; pinning one to one forces both to one and changes the cost to −3.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-6,"flow":[[19,2],[21,2]],"ranges":[[2,2],[2,2]]}
{"possible":true,"cost":-3,"flow":[[19,1],[21,1]],"ranges":[[1,1]]}
~~~

</details>

### 6. 先扣除边的下界 / Subtract lower bounds before solving

把下界作为已送流量，修正端点剩余平衡，再求剩余可行流。将下界和剩余流相加后，边 2、7 的流量为 2、1。

Treat lower bounds as already sent flow and adjust residual balances. Add them back to obtain flows two and one on edges 2 and 7.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":6,"flow":[[2,2],[7,1]],"ranges":[[1,1],[2,2]]}
~~~

</details>

### 7. 平行边用编号确定代表流 / Tie-break parallel flows by ID

同成本的流先比较编号 3，能送入 22 时优先令 3 的流量为 0。锁定 22 为 2 后剩余 1 必须走 3。

Among equal-cost flows, minimize edge 3 before edge 22. Initially edge 3 can be zero; after pinning 22 to two, edge 3 must carry one.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":6,"flow":[[3,0],[22,3]],"ranges":[[1,3],[0,2],[1,3]]}
{"possible":true,"cost":6,"flow":[[3,1],[22,2]],"ranges":[[1,1],[2,2]]}
~~~

</details>

### 8. 菱形网络中的等费路径 / Use raw path costs in a diamond network

两条源到汇路径的原费用相同。锁定某条边为 2 会改变各分支流量，但总费用仍为 40；比较费用时用原始边成本。

The two source-to-sink routes tie. Pinning one edge to two redistributes flow without changing total cost 40. Compute the reported objective from original costs.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":40,"flow":[[1,0],[3,4],[9,4],[16,0]],"ranges":[[0,4],[0,4],[0,4],[0,4]]}
{"possible":true,"cost":40,"flow":[[1,2],[3,2],[9,2],[16,2]],"ranges":[[2,2],[2,2]]}
~~~

</details>

### 9. 临时锁定改变最优费用 / Keep objective changes from pins temporary

自由时让便宜边送满得 −2；将其锁为 0 改走贵边得到 8。锁值超界不可行，后续无锁查询恢复 −2。

The cheap edge gives −2 when unrestricted. Pinning it to zero forces the expensive alternative at 8. An out-of-bounds pin is infeasible; a later unpinned query returns −2.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-2,"flow":[[1,2],[2,0]],"ranges":[[2,2],[0,0]]}
{"possible":true,"cost":8,"flow":[[1,0],[2,2]],"ranges":[[2,2],[0,0]]}
{"possible":false}
{"possible":true,"cost":-2,"flow":[[1,2],[2,0]],"ranges":[[0,0]]}
~~~

</details>

### 10. 空修改保留网络 / Keep the network through an empty patch

空 patch 不改边或平衡。存档、恢复之后仍返回费用 2；给空 inspect 时范围数组为空。

An empty patch changes neither edges nor balances. Saving and loading keep cost two. An empty inspect list returns an empty ranges array.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":2,"flow":[[3,0],[22,1]],"ranges":[[0,1]]}
{"ok":true}
{"possible":true,"cost":2,"flow":[[3,0],[22,1]],"ranges":[[0,1]]}
{"ok":true}
{"ok":true}
{"possible":true,"cost":2,"flow":[[3,0],[22,1]],"ranges":[]}
~~~

</details>

### 11. 上界限制负费循环 / Bound a negative cycle by capacity

负费循环只在仍有残量时可继续增加流量。这里受较紧的边界限制，两条边各送 1，成本 −2。

A negative cycle can carry more only while every edge has residual capacity. The tight bound sets both edge flows to one, costing −2.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":-2,"flow":[[31,1],[32,1]],"ranges":[[1,1],[1,1]]}
~~~

</details>

### 12. 恢复完整网络快照 / Restore complete flow snapshots

保存边属性和点平衡的副本。修改后的最优成本为 −1；加载原版本恢复成本 6，后续改动不能污染原快照。

Copy edge attributes and balances on save. The changed optimum is −1; loading the original restores six, and later edits leave snapshots independent.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"possible":true,"cost":6,"flow":[[3,0],[22,3]],"ranges":[[1,3],[0,2],[1,3]]}
{"ok":true}
{"ok":true}
{"possible":true,"cost":-1,"flow":[[3,0],[22,1]],"ranges":[[1,1],[0,0]]}
{"ok":true}
{"possible":true,"cost":6,"flow":[[3,0],[22,3]],"ranges":[[1,3],[0,2]]}
{"ok":true}
{"possible":true,"cost":6,"flow":[[3,0],[22,3]],"ranges":[[0,0]]}
{"ok":true}
{"possible":true,"cost":6,"flow":[[3,0],[22,3]],"ranges":[[0,2]]}
{"ok":true}
{"possible":true,"cost":-1,"flow":[[3,0],[22,1]],"ranges":[[1,1]]}
~~~

</details>

### 13. 锁定顺序不影响可行性 / Make the order of pins irrelevant

先按边编号把多条锁定变成固定上下界，再查守恒。两个顺序得到同一个流；与分支总流不相容的另一组锁定不可行。

Convert all pins to fixed bounds by edge ID before checking conservation. Reversing pins preserves the flow; incompatible pins are infeasible.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":40,"flow":[[1,3],[3,1],[9,1],[16,3]],"ranges":[[1,1],[3,3]]}
{"possible":true,"cost":40,"flow":[[1,3],[3,1],[9,1],[16,3]],"ranges":[[3,3]]}
{"possible":false}
{"possible":true,"cost":40,"flow":[[1,0],[3,4],[9,4],[16,0]],"ranges":[[0,4]]}
~~~

</details>

### 14. 修改后重新建有效网络 / Rebuild the active network after edits

更新边界和点平衡后重新扣除下界并建立残量网络。原成本 17，修改后成本 10；范围只基于当前网络。

After updates, adjust residual balances and rebuild the residual network. The cost changes from 17 to 10, and ranges are computed on the current graph.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":17,"flow":[[1,1],[3,1],[9,1],[16,0]],"ranges":[[0,1],[1,2]]}
{"ok":true}
{"possible":true,"cost":10,"flow":[[1,0],[3,1],[9,1],[16,0]],"ranges":[[0,1],[0,1]]}
~~~

</details>

### 15. 保留超 64 位流量和费用 / Preserve wide flows and exact costs

供给总量为两倍 2⁶³−1，两条边各送 2⁶³−1。总流量和费用是精确整数，不能因机器整数溢出而改变可行性。

The supply is twice 2⁶³−1, with each edge carrying 2⁶³−1. Use exact integer totals for feasibility and objective computation.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":85070591730234615838173535747377725442,"flow":[[2,9223372036854775807],[10,9223372036854775807],[4294967295,9223372036854775807]],"ranges":[[9223372036854775807,9223372036854775807],[9223372036854775807,9223372036854775807],[9223372036854775807,9223372036854775807]]}
~~~

</details>

### 16. 每条边的区间独立求极值 / Optimize each inspected range independently

零成本平行边的各自范围为 [0,2]；这些极值不必由同一个代表流实现。锁住编号 5 为 2 后两条其他边固定为 0。

Each zero-cost parallel edge ranges over [0,2] in optimal solutions. A single representative need not realize all extrema. Pinning edge 5 to two forces the others to zero.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"cost":0,"flow":[[2,0],[5,0],[10,2]],"ranges":[[0,2],[0,2],[0,2]]}
{"possible":true,"cost":0,"flow":[[2,0],[5,2],[10,0]],"ranges":[[0,0],[2,2],[0,0]]}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 先扣除每条边的下界并调整顶点供需。临时锁定将该边上下界置为同一值。用辅助源汇的最大流判断剩余需求是否都能满足。
2. 在可行流的残量图上使用费用缩放求最优值和势。零约化费用残量边形成保持总费用不变的可移动空间。某边增减可通过相反方向的残量通路补偿，再用最大流求允许变化量。
3. 按边 ID 逐个最小化并冻结，得到字典序最小最优流。区间查询分别最大化和最小化目标边，不能沿用规范化时冻结的其他边。注意负费用环、自环和固定边无残量。

## English

### Solution

1. Subtract each lower bound and adjust vertex balances. A temporary fixing sets an edge's lower and upper bounds to the same value. A max-flow instance with a super-source and super-sink tests whether the remaining balances can all be met.
2. Use cost scaling on the residual graph of a feasible flow to obtain an optimum and potentials. Zero reduced-cost residual arcs describe moves that preserve the objective. A change on one arc must be compensated by residual paths in the opposite direction. Max flow gives the permitted variation.
3. Minimize and freeze edges in ID order to obtain the lexicographically smallest optimal flow. For interval queries, maximize and minimize the target edge separately without retaining fixings introduced for canonicalization. Account for negative-cost cycles, self-loops, and fixed edges with no residual flexibility.

[完整解答 / Solution](tide.py)
