# 固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 单条自环组成循环 / Count a single loop

只有一个顶点与一条自环，唯一字长 1、基本周期 1，每个旋转都固定它。前缀检查仍要验证起点。

With one vertex and one loop there is one word, of length and period one. Every rotation fixes it; prefix feasibility still depends on the start.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":1,"words":1,"necklaces":1,"periods":[{"period":1,"words":1,"necklaces":1}],"fixed_rotations":[1,1,1,1,1,1],"prefix_counts":[1,1,0,0,0,0,0,0,0],"witness":{"sha256":"c2497ffdc5527d080cdd630e9e7fd29242744d7995bffbb912e04f484e3fc72d","at":[0,null,null]}}
~~~

</details>

### 2. 周期词数取模为零时仍有轨道 / Retain an orbit when the reduced period count is zero

边重数要求长度 4 的交替词。两种起点对应两个同一周期 2 的词，模 2 为零，但旋转依然只得一个项链。

Alternation gives two words of length four with least period two, one for each start. Their count is zero modulo two, yet they form one necklace.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":4,"words":0,"necklaces":1,"periods":[{"period":2,"words":0,"necklaces":1},{"period":4,"words":0,"necklaces":0}],"fixed_rotations":[0,0,0,0,0,0],"prefix_counts":[0,1,1,1,0,0,0,0,0,0],"witness":{"sha256":"b4fe8a4e9e85bdd2db9f1a67b7dce4ad4705699da98451e7a4ae500ac7770f5f","at":[0,1,0,1,null,null]}}
~~~

</details>

### 3. 重边副本不区分编号 / Do not label repeated edge copies

统计的是顶点字符串，相同端点间的重边副本互换不改变字符串。此例四个可见词构成一条周期 4 的项链。

The objects are vertex strings; swapping parallel copies does not make a new string. Here four visible words form one period-four necklace.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,2,2,0,0,0,0,1,0,0],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
~~~

</details>

### 4. 有边分量不连通 / Reject disconnected edge-bearing components

每个顶点虽可能各自平衡，处在不同含边分量的边无法一起走完。整条查询不可行且所有计数为零。

Balance at individual vertices is insufficient. One circuit cannot cover edges in different components, so the query is infeasible with zero counts.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"length":4,"words":0,"necklaces":0,"periods":[{"period":2,"words":0,"necklaces":0},{"period":4,"words":0,"necklaces":0}],"fixed_rotations":[0,0,0,0,0,0],"prefix_counts":[0,0,0,0,0,0,0,0,0,0],"witness":null}
~~~

</details>

### 5. 孤立点不阻碍欧拉闭环 / Ignore isolated vertices when testing a circuit

可达性只检查有边顶点。五条同一顶点的环只能得到该顶点重复的词，基本周期为 1。

Connectivity applies to vertices incident to edges. Five loops on one vertex give one repeated-vertex word of least period one.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":5,"words":1,"necklaces":1,"periods":[{"period":1,"words":1,"necklaces":1},{"period":5,"words":0,"necklaces":0}],"fixed_rotations":[1,1,1,1,1,1],"prefix_counts":[1,0,0,1,0,0,0,0,0,0,0],"witness":{"sha256":"2d2c2990bbdd4e25f740f0e9f2ac4ecfd018a444c6362852861073bd6a186020","at":[2,2,2,2,2,null,null]}}
~~~

</details>

### 6. 区分周期 3 和周期 6 / Distinguish periods three and six

先用各周期整除的边重数统计可重复的词，扣去更短可行周期，得到周期 3 的 3 个词与周期 6 的 6 个词，各是一条项链。

Count repeated words by factoring eligible edge multiplicities, then subtract shorter periods. Three words have least period three and six have least period six, giving one necklace each.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":6,"words":9,"necklaces":2,"periods":[{"period":3,"words":3,"necklaces":1},{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[9,0,0,9,0,3],"prefix_counts":[9,6,3,3,0,0,2,3,1,1],"witness":{"sha256":"fe64efb07e3e0a27c8a39cbd8c2537150d97cd9db3c79247064b267a0a7a1feb","at":[0,0,0,1,0,1,null,null]}}
~~~

</details>

### 7. 混合边重数与顶点序列计数 / Count vertex strings with mixed multiplicities

混合重数不能把同类边当各自不同的排列。除去重边副本的阶乘，并结合起点出度，对此例得 12 个词和 2 个项链。

Identical parallel copies do not yield independent arrangements. Account for their factorials and starting-degree weights to get 12 words and two necklaces here.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":6,"words":12,"necklaces":2,"periods":[{"period":6,"words":12,"necklaces":2}],"fixed_rotations":[12,0,0,12,0,0],"prefix_counts":[12,6,6,2,0,1,1,2,1,1],"witness":{"sha256":"deeea251a7382cec8054516e6376109485db10a01c08b1e971c31fc8b7c61a40","at":[0,0,1,0,1,1,null,null]}}
~~~

</details>

### 8. 完整前缀必须闭合 / Check closure of a complete prefix

即使前缀已写完所有顶点，仍要消费最后一格回到第一格的边。缺少闭合边的候选前缀计数为零。

Even a prefix containing every vertex must consume the last-to-first edge. If that closing edge is unavailable, its count is zero.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":3,"words":3,"necklaces":1,"periods":[{"period":3,"words":3,"necklaces":1}],"fixed_rotations":[3,0,0,3,0,3],"prefix_counts":[3,2,1,1,1,1,1,0,0],"witness":{"sha256":"f1197fbb2919fa291dc9129eaf2409d7dccb2946c0cedd467d3a20274fec1901","at":[0,0,1,null,null]}}
~~~

</details>

### 9. 模 2 下先除后取模 / Divide before reducing modulo two

四个词构成周期 4 的一条项链。词数模 2 为零，轨道数必须用 4÷4 得到 1。

Four words form a single period-four necklace. The word count is zero modulo two, but the orbit count is 4÷4=1.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":4,"words":0,"necklaces":1,"periods":[{"period":4,"words":0,"necklaces":1}],"fixed_rotations":[0,0,0,0,0,0],"prefix_counts":[0,0,0,0,0,0,0,1,0,0],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
~~~

</details>

### 10. 素幂模数下保留除法精度 / Keep division exact at a prime-power boundary

模 2¹⁶ 计算时保留阶乘商需要的素因子和足够的模精度，不能对偶数分母求逆。此例得到 6 个长度 6 的词、1 个项链。

Preserve valuations and enough precision for divisions modulo 2¹⁶; an even denominator is not invertible. The sample has six length-six words and one necklace.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":6,"words":6,"necklaces":1,"periods":[{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[6,0,0,6,0,0],"prefix_counts":[6,3,3,0,1,0,0,2,0,0],"witness":{"sha256":"41ed3b354ef394c32f3b0f30f0a290a597bfde384f855de5c41485d367f13ccb","at":[0,0,0,1,1,1,null,null]}}
~~~

</details>

### 11. 循环更新中同一条边出现多次 / Apply repeated edges in a cycle update

先统计更新路径内各有向边出现次数，再乘增量。长度随更新从 4 到 6 再回 4，前后计数也应恢复。

Count each directed edge occurrence in the update walk before applying the delta. Word length changes from four to six and back, and the original counts return.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,2,2,0,0,0,0,1,0,0],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
{"ok":true}
{"possible":true,"length":6,"words":6,"necklaces":1,"periods":[{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[6,0,0,6,0,0],"prefix_counts":[6,4,2,1,0,0,0,0,1,0],"witness":{"sha256":"73345172f59cd63feac188c3fc1036e20f31cfe4cd176cc5049d607a3ee7ce21","at":[0,0,0,0,1,1,null,null]}}
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,2,2,0,1,1,1,0,1,1],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
~~~

</details>

### 12. 恢复后再修改快照副本 / Edit a copy after loading a snapshot

存完整边重数矩阵，恢复后修改当前副本。多次恢复应把长度和计数都恢复到保存时。

Save the entire multiplicity matrix. Mutate a fresh copy after loading; each later load must restore the saved length and counts.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"ok":true}
{"possible":true,"length":5,"words":5,"necklaces":1,"periods":[{"period":5,"words":5,"necklaces":1}],"fixed_rotations":[5,0,0,5,0,5],"prefix_counts":[5,3,2,1,0,0,0,0,1,0],"witness":{"sha256":"d49c22652976aa97c4cf80f7a3937e2eedbf83ab90ade25af2af1a4f7a61cc78","at":[0,0,0,1,1,null,null]}}
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,2,2,0,1,1,1,0,1,1],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
{"ok":true}
{"possible":true,"length":6,"words":6,"necklaces":1,"periods":[{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[6,0,0,6,0,0],"prefix_counts":[6,2,4,0,0,1,0,1,0,0],"witness":{"sha256":"125a77ba7c536df9e6ed7bdc1e33dee8d7aa775ddb6be88ca6dccf5298bb3872","at":[0,0,1,1,1,1,null,null]}}
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,2,2,0,0,0,0,0,0,0],"witness":{"sha256":"06e705d477fb7fc44d5a4dbd7a0400509d3090ef9f423097d27b37de96f33815","at":[0,0,1,1,null,null]}}
~~~

</details>

### 13. 按不同起点计前缀 / Count prefixes for different starting vertices

计数有标记的起点时，每个起点的份额取决于剩余出度，不能把总数直接平均分给顶点。此例总词数为 6。

With a marked origin, each starting vertex contributes according to the remaining out-degree. Do not distribute the total evenly; this case has six words.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":6,"words":6,"necklaces":1,"periods":[{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[6,0,0,6,0,0],"prefix_counts":[6,2,2,2,0,0,1,0,0,0,0],"witness":{"sha256":"d8c069caf6725ff4d9ad40076ef232b229bcbbbc67a95604360192046ca6e024","at":[0,0,1,2,2,1,null,null]}}
~~~

</details>

### 14. 跳过无法补全的较小字符 / Skip lexical dead ends

按字典序反查时，先尝试小字符，但只按其可走完并闭合的后缀计块大小。可局部前进而无法闭合的分支块大小为零。

When unranking, try smaller symbols first but use only completions that close and consume the remaining edges. A local step with no complete circuit has a zero-sized block.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":4,"words":4,"necklaces":1,"periods":[{"period":4,"words":4,"necklaces":1}],"fixed_rotations":[4,0,0,4,0,0],"prefix_counts":[4,1,2,1,0,0,0,0,0,0,0],"witness":{"sha256":"0d08ee84cf771d22d1683aebf1a79b3ddebb50c607a3b0f1fc95decf0a4827a2","at":[0,1,2,1,null,null]}}
~~~

</details>

### 15. 分素幂计算再合并 / Combine prime-power components by CRT

分别在模 4、3、5 处理阶乘商、固定点计数及除法，再用 CRT 合成模 60 的结果。样例是 6 个词和 1 个项链。

Evaluate counts and divisions modulo four, three and five and reconstruct modulo 60 with CRT. The case yields six words and one necklace.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"length":6,"words":6,"necklaces":1,"periods":[{"period":6,"words":6,"necklaces":1}],"fixed_rotations":[6,0,0,6,0,0],"prefix_counts":[6,3,3,0,1,0,0,2,0,0],"witness":{"sha256":"41ed3b354ef394c32f3b0f30f0a290a597bfde384f855de5c41485d367f13ccb","at":[0,0,0,1,1,1,null,null]}}
~~~

</details>

### 16. 从空库存更新到两种有效环 / Build live inventories from an empty graph

空矩阵更新后先形成单顶点自环词，再去除旧边并加入来回边。两次查询的基本周期分别为 1 和 2。

The first updates make one repeated self-loop word. Later edits replace it with opposite directed edges. The two queries have least periods one and two respectively.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"possible":true,"length":2,"words":1,"necklaces":1,"periods":[{"period":1,"words":1,"necklaces":1},{"period":2,"words":0,"necklaces":0}],"fixed_rotations":[1,1,1,1,1,1],"prefix_counts":[1,0,1,0,0,0,0,0,0,0],"witness":{"sha256":"3c7a034d7d6e4d72911f7fee6f8ae9a8b129fa66280c13c68b075a4bd05711b5","at":[1,1,null,null]}}
{"ok":true}
{"ok":true}
{"possible":true,"length":2,"words":2,"necklaces":1,"periods":[{"period":2,"words":2,"necklaces":1}],"fixed_rotations":[2,0,2,2,0,0],"prefix_counts":[2,1,1,0,0,0,1,0,0,1],"witness":{"sha256":"3a43918fafdeb0752420150ca0cccde3d96039a69e090dd4395081f41905fad7","at":[0,1,null,null]}}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 对边库存先检查平衡与有边顶点的连通条件。对可行图用有向矩阵树行列式计数根树，再用欧拉回路计数公式乘除阶乘，校正同类平行边的重复排列。
2. 周期约束将库存按重复次数成比例缩小。用约数反演与旋转群计数得到本原词及轨道。前缀固定后扣除已走边，对剩余的欧拉通路计数。构造规范词时只选择仍存在完整续接的最小颜色。
3. 阶乘商和轨道除法可能含有与模数不互素的因子。对每个素幂分开维护因子的估值和可逆部分，然后用 CRT 合并。可行性不由取模后的计数决定。

## English

### Solution

1. First check degree balance and connectivity on vertices incident to edges. For a feasible graph, use the directed matrix-tree determinant and multiply or divide the relevant factorials for Euler tours, accounting for indistinguishable parallel edges.
2. A period restriction scales the edge inventory by the repetition count. Divisor inversion and a rotation-group count yield primitive words and orbits. For a fixed prefix, consume its edges and count the remaining Euler trails. Construct the canonical word by choosing the least next color that still permits a complete continuation.
3. Factorial quotients and orbit division may include factors sharing primes with the modulus. Track valuations and unit factors for each prime power, then combine with CRT. A count of zero modulo the modulus does not determine feasibility.

[完整解答 / Solution](euler.py)
