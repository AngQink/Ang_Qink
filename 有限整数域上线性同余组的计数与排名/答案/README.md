# 有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 固定前缀后的排序查询 / Rank solutions after fixing a prefix

固定 x=2 后，3y≡0 模 6，合法 y 是 0、2。查第 0、1、2 项分别得 [2,0]、[2,2]、null；探针统计严格排在它前面者。

With x=2 the remaining equation is 3y≡0 modulo six, so y is zero or two. Ranks 0,1,2 yield [2,0], [2,2], null. Count only strictly earlier vectors for probes.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":2,"at":[[2,0],[2,2],null,[2,0]],"probes":[{"before":0,"member":false},{"before":1,"member":false},{"before":2,"member":false},{"before":1,"member":true}]}
~~~

</details>

### 2. 空约束是各坐标域的乘积 / Use the Cartesian product when there are no rows

没有等式，域大小为 1、4、2，计数为 8。用各后缀域大小作混合进制权重计算排名。

Domains of sizes one, four and two give eight vectors. Rank them in mixed radix using suffix domain sizes.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":8,"at":[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,2,0],[0,2,1],[0,3,0],[0,3,1],null],"probes":[{"before":7,"member":true},{"before":4,"member":true}]}
~~~

</details>

### 3. 系数不可逆时先约分 / Divide a non-unit row before solving

2x+4y≡10 模 16 可约为 x+2y≡5 模 8。每个 y 对应两个 x，共 16 解。

Reduce 2x+4y≡10 modulo 16 to x+2y≡5 modulo eight. Each y admits two x values, giving 16 solutions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":16,"at":[[1,2],[1,6],[3,1],[3,5],[5,0],[5,4],[7,3],[7,7],[9,2]],"probes":[{"before":0,"member":false},{"before":4,"member":true},{"before":12,"member":false}]}
~~~

</details>

### 4. 相关约束与矛盾右端项 / Detect inconsistency in dependent rows

首两条等式约去公因子后等价。修改右端项可使残差不相容，停用冲突行后恢复原来的解数 8。

The two rows initially reduce to the same constraint. A changed right-hand side makes them inconsistent; disabling the conflicting row restores eight solutions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":8,"at":[[1,0],[1,2],[5,0],null],"probes":[]}
{"ok":true}
{"count":0,"at":[null,null,null,null],"probes":[]}
{"ok":true}
{"count":8,"at":[[1,0],[1,2],[5,0],null],"probes":[]}
~~~

</details>

### 5. 混合域与多模数联立 / Combine mixed finite domains and moduli

先用每个素幂的残差约束筛后缀，再对各有限域的代表元取交集。此例只保留两个合法向量。

Apply prime-power residual constraints to suffixes and intersect them over actual finite-domain representatives. This case has two legal vectors.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":2,"at":[[1,7,2],[3,7,5],null,null],"probes":[]}
~~~

</details>

### 6. 完全固定时只有零或一解 / Check a fully specified prefix

前缀已给出完整向量，直接验等式。[5,3] 满足，计数 1；[1,0] 不满足，计数 0。

A full vector needs only a membership check. [5,3] satisfies the equation and counts once; [1,0] fails and counts zero.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":1,"at":[[5,3],null],"probes":[{"before":0,"member":true},{"before":0,"member":false},{"before":0,"member":false}]}
{"count":0,"at":[null],"probes":[{"before":0,"member":false}]}
~~~

</details>

### 7. 提前拒绝不可补全前缀 / Reject an unextendable prefix

固定 x=3 后，余下 3y 的同余无法达到目标。前缀块大小为 0，反查请求返回 null，探针保持规定结构。

With x=3, the remaining multiple 3y cannot hit the target residue. The prefix has size zero; unranking returns null and probe records keep their required shape.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":0,"at":[null,null,null,null],"probes":[{"before":0,"member":false},{"before":0,"member":false},{"before":0,"member":false}]}
~~~

</details>

### 8. 模一的约束恒成立 / Treat modulus one as vacuous

模数 1 的一行所有整数都同余，可以忽略。剩下的一行固定末坐标，前一个可变坐标的两个值都合法。

Every integer is congruent modulo one, so skip that row. The other row fixes the last coordinate, leaving both first-coordinate choices valid.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":2,"at":[[0,0,2],[1,0,2],null,null,null,null],"probes":[{"before":1,"member":false},{"before":0,"member":true}]}
~~~

</details>

### 9. 负数坐标按同余类归一 / Normalize signed representatives

负系数及负右端项先约到各自行模数。随后用同余代表更新该行，解集和排名都应保持。

Reduce negative coefficients and right-hand sides modulo the row modulus. Updating to an equivalent representative preserves the solution set and its ranks.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":4,"at":[[2,0],[2,2],[5,1],[5,3],null,null],"probes":[{"before":2,"member":true},{"before":1,"member":false}]}
{"ok":true}
{"count":4,"at":[[0,1],[0,3],null,null],"probes":[]}
~~~

</details>

### 10. 探针区分相邻成员和非成员 / Probe adjacent members and nonmembers

3x≡0 模 9 的解为 0、3、6。用已排序列表的插入位置计严格更小值，探针本身是否有解另行判断。

The solutions of 3x≡0 modulo nine are 0,3,6. Count earlier values via the lower insertion point and test membership separately.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":3,"at":[[6],null,[3],[0],[0]],"probes":[{"before":0,"member":true},{"before":1,"member":false},{"before":1,"member":false},{"before":1,"member":true},{"before":3,"member":false}]}
~~~

</details>

### 11. 禁用行可编辑但暂不影响解集 / Store edits to disabled rows without enforcing them

禁用时两坐标域各 4，共 16 解。更新禁用行先保存新系数，重新启用才施加新约束，变为 4 解。

With the row disabled the two four-value domains give 16 vectors. Save its edited coefficients but enforce them only after enabling, leaving four solutions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":16,"at":[[0,0],[0,1],[1,0],null],"probes":[]}
{"ok":true}
{"count":16,"at":[[0,0],[0,1],[1,0],null],"probes":[]}
{"ok":true}
{"count":4,"at":[[0,2],[1,2],null,null],"probes":[]}
~~~

</details>

### 12. 恢复行、右端项和开关 / Restore rows, right-hand sides and flags

快照要保留每行的所有字段并独立复制。交替加载两个槽，查询应对应各自当时的方程和前缀结果。

Snapshot every row field independently. Loading alternating slots restores their own equations, so each prefix query is evaluated against the corresponding state.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"count":4,"at":[[2,0],[2,2],null,null],"probes":[]}
{"ok":true}
{"ok":true}
{"count":4,"at":[[2,1],[2,3],null,null],"probes":[]}
{"ok":true}
{"count":2,"at":[[2,0],[2,2],null,null],"probes":[]}
{"ok":true}
{"ok":true}
{"count":4,"at":[[2,0],[2,2],null,null],"probes":[]}
{"ok":true}
{"count":4,"at":[[2,1],[2,3],null,null],"probes":[]}
~~~

</details>

### 13. 仅改右端项也要改变可达余数 / Re-evaluate residuals after changing only the RHS

系数和域没变时可复用后缀生成的像，但须按新的右端项重算残差。前缀 [3] 在两次修改后分别有 2 和 0 个解。

Reuse suffix images when coefficients and domains are stable, but compute the new residual. Prefix [3] has two completions after one edit and zero after the other.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":4,"at":[[2,0],[2,2],null,null],"probes":[]}
{"ok":true}
{"count":2,"at":[[3,0],[3,2],null,null],"probes":[]}
{"ok":true}
{"count":0,"at":[null,null,null,null],"probes":[]}
~~~

</details>

### 14. 不同模数的约束相互冲突 / Reject conflicting components

第一行要求 x 为奇数，第二行要求 x 为偶数。共享的模 2 约束不相容；关闭一行后恢复六个代表元。

One row requires odd x and the other even x. The common mod-two constraints conflict; disabling one row leaves six representatives.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":0,"at":[null,null,null,null],"probes":[]}
{"ok":true}
{"count":6,"at":[[1],[3],[5],[7],[9],[11],null,null],"probes":[{"before":0,"member":false},{"before":0,"member":true},{"before":3,"member":false},{"before":5,"member":true}]}
~~~

</details>

### 15. 各坐标步长不同的字典序 / Rank coordinates with unequal steps

给定高位前缀后，求下一坐标的可行等差类及每个分支的完成数。按真实整数顺序累加，不能按同余类发现顺序排号。

For each prefix, identify feasible progression classes and the number of completions per branch. Accumulate in integer order, not the order of discovering residues.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":24,"at":[[4,4,0],[0,2,0],[0,5,2],[1,1,0],[1,4,2],[8,3,2]],"probes":[{"before":24,"member":false},{"before":4,"member":true},{"before":0,"member":false},{"before":0,"member":false}]}
~~~

</details>

### 16. 超大域上的精确排名 / Rank exactly over huge domains

消去同一行的公因子后求第一坐标等差类，第二坐标自由。用整除和大整数乘积求计数、排名，不能枚举域。

Divide the row by its common factor to get a progression in the first coordinate; the second is free. Use exact division and products for counts and ranks without enumerating the domain.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"count":4951760157141521099596496896,"at":[[0,0],[0,1],[4611686014132420608,4611686018427387903],null,null],"probes":[{"before":4611686018427387904,"member":false},{"before":4611686018427387904,"member":true},{"before":4951760157141521099596496896,"member":false}]}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将各约束行的模数组成乘积群的坐标，并按素幂分解。对某个变量后缀预计算其列向量生成的像，通过素幂上的消元判断剩余右端是否在像内。
2. 可行时同一像中的所有原像纤维大小相同。用域大小乘积与像的阶计算纤维大小。固定前缀时将其贡献从右端扣除，并把下一变量的可行值写成等差剩余类。
3. 排名将字典序更早的前缀块大小相加，反查依照这些块跳过整段可行后缀。不同模数、相关方程和域长 1 都由各素幂的成员测试和精确整数计数统一处理。

## English

### Solution

1. Treat row moduli as coordinates of a product group and split them into prime-power components. Precompute the image generated by the columns of each variable suffix. Elimination over prime powers decides whether the residual right-hand side belongs to that image.
2. When feasible, all fibers over the image have the same size. Compute that size from the domain product and image order. Subtract the fixed prefix from the right-hand side and express feasible values of the next variable as a residue class.
3. Ranking adds the sizes of lexicographically earlier prefix blocks. Unranking skips entire blocks of feasible suffixes. Different row moduli, dependent equations, and size-one domains are handled by prime-power membership tests and exact integer counts.

[完整解答 / Solution](prism.py)
