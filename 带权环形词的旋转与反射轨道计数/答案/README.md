# 带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 普通二元环形词 / Ordinary binary rings

长度 3 有 2³=8 个词。000、111 各一个轨道，其余按含 1 的个数分成两组；这里反射不再合并两组，所以项链和手链都是 4。

There are 2³=8 words. The constant words form two orbits, and the others form two more by their number of ones. Reflection keeps those groups, so both orbit counts are four.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":3,"words":8,"necklaces":4,"bracelets":4,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":2},{"period":3,"words":6,"necklaces":2,"bracelets":2}],"fixed":{"rotations":[8,2,2,2,8,2,8,2],"mirrors":[4,4,4,4,4,4,4,4]}}
~~~

</details>

### 2. 反射时交换两个颜色 / Swap colors under reflection

旋转仍得到四类，带换色的反射把零个 1 与三个 1、一项与两项配对，所以手链变成两类。

Rotations still give four classes. Color-swapping reflection pairs the zero-ones class with three ones, and one with two, leaving two bracelet classes.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":3,"words":8,"necklaces":4,"bracelets":2,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1},{"period":3,"words":6,"necklaces":2,"bracelets":1}],"fixed":{"rotations":[8,2,2,2,8,2,8,2],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 3. 重复块改变库存余数 / Scale inventory when repeating a block

唯一颜色权重为 1，长度 6 的总权为 6≡2 模 4。目标 2 时唯一词基本周期为 1，目标 1 时无词。

The only color has weight one, making total weight six, or two modulo four. Residue two admits one word of least period one; residue one admits none.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":6,"words":1,"necklaces":1,"bracelets":1,"periods":[{"period":1,"words":1,"necklaces":1,"bracelets":1},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":0,"necklaces":0,"bracelets":0},{"period":6,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[1,1,1,1,1,1,1,1],"mirrors":[1,1,1,1,1,1,1,1]}}
{"length":6,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":0,"necklaces":0,"bracelets":0},{"period":6,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 4. 长度一的自环和换色 / Handle length one and color swapping

一格也必须满足闭环自邻接。余数 1 的两色互换，两个词归为一个手链；余数 2 的颜色自映射。

A one-cell word still needs a valid self-edge. The two colors of residue one swap into one bracelet, while the residue-two color is fixed.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":1,"words":2,"necklaces":2,"bracelets":1,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1}],"fixed":{"rotations":[2,2,2,2,2,2,2,2],"mirrors":[0,0,0,0,0,0,0,0]}}
{"length":1,"words":1,"necklaces":1,"bracelets":1,"periods":[{"period":1,"words":1,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[1,1,1,1,1,1,1,1],"mirrors":[1,1,1,1,1,1,1,1]}}
~~~

</details>

### 5. 长度二的两类镜轴 / Distinguish the two reflection axes at length two

枚举 00、01、10、11，旋转给三类。测试固定点时要区别交换位置与各位置自映射的反射，再应用换色，得到两类手链。

The words 00,01,10,11 give three rotation classes. A reflection can swap positions or fix them; apply the color involution in each case to get two bracelets.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":2,"words":4,"necklaces":3,"bracelets":2,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1},{"period":2,"words":2,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[4,2,2,2,4,2,2,2],"mirrors":[0,2,0,2,0,2,2,0]}}
~~~

</details>

### 6. 缺自环时必须交替闭合 / Enforce cycle closure without self-loops

无自环只能让相邻两格颜色交替，且首尾也相邻。长度 1 和 3 无解，长度 2 只有两个交替词，旋转合成一类。

Without loops the colors must alternate across every edge, including closure. Lengths one and three are impossible; the two length-two words share one orbit.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":1,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
{"length":2,"words":2,"necklaces":1,"bracelets":1,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":2,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[2,0,0,0,2,0,0,0],"mirrors":[2,0,2,0,2,0,0,2]}}
{"length":3,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 7. 奇长度镜轴需要自映射颜色 / Odd reflections require a fixed color

奇长度反射总有一个固定位置，换色映射无不动颜色时该反射没有固定词。按正确的 2n 分母计手链；词数的模余数仍可能小于轨道数余数。

An odd reflection fixes a position. With a fixed-point-free color involution, no word can be fixed by it. Use the 2n Burnside denominator before modular reduction.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":5,"words":4,"necklaces":4,"bracelets":8,"periods":[{"period":1,"words":4,"necklaces":4,"bracelets":2},{"period":5,"words":0,"necklaces":0,"bracelets":6}],"fixed":{"rotations":[4,4,4,4,4,4,4,4],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 8. 库存过滤后的精确周期 / Find least periods under inventory constraints

周期候选 d 对应重复 n/d 次的块，先用重复后的总权比较目标余数，再从该周期可行词数扣掉更短周期。两种余数分别计算。

For a candidate period d, compare the inventory after n/d copies with the requested residue. Subtract all shorter periods afterward. Repeat for each residue.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":6,"words":2,"necklaces":4,"bracelets":2,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":2},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":0,"necklaces":4,"bracelets":4},{"period":6,"words":0,"necklaces":4,"bracelets":2}],"fixed":{"rotations":[2,2,2,2,2,2,2,2],"mirrors":[4,2,4,2,4,2,2,4]}}
{"length":6,"words":3,"necklaces":4,"bracelets":2,"periods":[{"period":1,"words":1,"necklaces":1,"bracelets":1},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":3,"words":0,"necklaces":4,"bracelets":3},{"period":6,"words":0,"necklaces":4,"bracelets":3}],"fixed":{"rotations":[3,1,1,1,3,1,1,1],"mirrors":[5,1,5,1,5,1,1,5]}}
~~~

</details>

### 9. 不能在模数中直接除轨道大小 / Divide with a noninvertible denominator

长度 4 和 8 的轨道大小可能是模数 2 的倍数。用整数除法或把计数暂放大到分母乘模数后再约回。

Orbit sizes at lengths four and eight can share a factor with modulus two. Divide exactly or keep counts modulo the denominator times the target modulus.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":4,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":1,"bracelets":1},{"period":4,"words":0,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
{"length":8,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":1,"bracelets":1},{"period":4,"words":0,"necklaces":1,"bracelets":1},{"period":8,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 10. 自环修改同步镜像颜色 / Synchronize reflected self-loops

改一个被交换颜色的自环时，一并更新它的镜像自环。查询前后重算合法的常值词及周期分类。

Changing the self-loop of a swapped color also changes its partner's loop. Recompute valid constant words and period classes after the update.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":3,"words":3,"necklaces":5,"bracelets":1,"periods":[{"period":1,"words":3,"necklaces":3,"bracelets":2},{"period":3,"words":0,"necklaces":2,"bracelets":5}],"fixed":{"rotations":[3,3,3,3,3,3,3,3],"mirrors":[3,3,3,3,3,3,3,3]}}
{"ok":true}
{"length":3,"words":1,"necklaces":5,"bracelets":4,"periods":[{"period":1,"words":1,"necklaces":1,"bracelets":1},{"period":3,"words":0,"necklaces":4,"bracelets":3}],"fixed":{"rotations":[1,1,1,1,1,1,1,1],"mirrors":[3,3,3,3,3,3,3,3]}}
~~~

</details>

### 11. 权重修改同步镜像颜色 / Synchronize reflected weights

两个互换颜色使用同一权重更新。即使总词和轨道数余数相同，也要重新计算各旋转和反射约束下的库存固定点。

Apply the weight edit to both swapped colors. Even if total residues agree before and after, recompute inventory-filtered fixed points for each requested transform.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":4,"words":5,"necklaces":1,"bracelets":5,"periods":[{"period":1,"words":3,"necklaces":3,"bracelets":2},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":4,"words":0,"necklaces":3,"bracelets":2}],"fixed":{"rotations":[5,3,5,3,5,3,3,3],"mirrors":[1,5,1,5,1,5,5,1]}}
{"ok":true}
{"length":4,"words":5,"necklaces":1,"bracelets":5,"periods":[{"period":1,"words":3,"necklaces":3,"bracelets":2},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":4,"words":0,"necklaces":3,"bracelets":2}],"fixed":{"rotations":[5,3,5,3,5,3,3,3],"mirrors":[1,5,1,5,1,5,5,1]}}
~~~

</details>

### 12. 恢复边、权重和快照副本 / Restore independent edge and weight snapshots

快照分别保留邻接和权重。恢复旧状态后继续编辑时应复制可变数据，后面再次 load 同一槽仍得到保存时的计数。

A snapshot includes both adjacency and weights. Edit a copy after restoring, so the next load of the same slot yields the original saved counts.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"ok":true}
{"ok":true}
{"length":4,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":4,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
{"ok":true}
{"ok":true}
{"length":4,"words":0,"necklaces":8,"bracelets":5,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":4,"words":8,"necklaces":5,"bracelets":3}],"fixed":{"rotations":[0,2,4,2,0,2,2,2],"mirrors":[0,4,0,4,0,4,4,0]}}
{"ok":true}
{"ok":true}
{"length":4,"words":0,"necklaces":8,"bracelets":5,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":4,"words":8,"necklaces":5,"bracelets":3}],"fixed":{"rotations":[0,2,4,2,0,2,2,2],"mirrors":[0,4,0,4,0,4,4,0]}}
{"ok":true}
{"length":4,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":4,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 13. 超大旋转与反射下标 / Reduce huge transform indices

先将每个变换参数按长度 12 取模，再按其固定点条件计算。保持重复请求的次序，整组词数为 4096。

Reduce each transform index modulo 12 before computing its fixed points. Keep duplicate queries in order; the unrestricted word count is 4096.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":12,"words":4096,"necklaces":352,"bracelets":192,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":1},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":3,"words":6,"necklaces":2,"bracelets":1},{"period":4,"words":12,"necklaces":3,"bracelets":2},{"period":6,"words":54,"necklaces":9,"bracelets":6},{"period":12,"words":4020,"necklaces":335,"bracelets":181}],"fixed":{"rotations":[4096,2,64,2,4096,2,8,2],"mirrors":[0,64,0,64,0,64,64,0]}}
~~~

</details>

### 14. 分离不同颜色分量的环 / Count disjoint color components correctly

一个闭环不能沿不存在的边跨颜色分量。各分量独立产生合法词，再按库存余数累加并求各类变换的固定点。

A ring cannot cross between disconnected color components. Count valid rings within each component, filter by inventory, and add the fixed-point sums.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":6,"words":2,"necklaces":4,"bracelets":4,"periods":[{"period":1,"words":2,"necklaces":2,"bracelets":2},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":3,"necklaces":1,"bracelets":1},{"period":6,"words":6,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[2,2,5,2,2,2,5,2],"mirrors":[5,3,5,3,5,3,3,5]}}
{"length":6,"words":8,"necklaces":2,"bracelets":2,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":2,"necklaces":1,"bracelets":1},{"period":3,"words":0,"necklaces":0,"bracelets":0},{"period":6,"words":6,"necklaces":1,"bracelets":1}],"fixed":{"rotations":[8,0,0,0,8,0,0,0],"mirrors":[4,0,4,0,4,0,0,4]}}
~~~

</details>

### 15. 零计数仍返回完整结构 / Keep the result shape for zero counts

库存矛盾或邻接失败时，各计数为零，但仍按题面列出候选周期和每个固定点请求的零值。

If inventory or adjacency prevents a word, return zero totals while retaining all required period entries and requested fixed-point positions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":6,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":2,"words":0,"necklaces":0,"bracelets":0},{"period":3,"words":0,"necklaces":0,"bracelets":0},{"period":6,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
{"ok":true}
{"length":1,"words":0,"necklaces":0,"bracelets":0,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0}],"fixed":{"rotations":[0,0,0,0,0,0,0,0],"mirrors":[0,0,0,0,0,0,0,0]}}
~~~

</details>

### 16. 自映射颜色与换色对混用 / Mix fixed colors with swapped pairs

反射固定位置只允许自映射颜色；成对位置按镜像映射选择。再按位置数累加权重，并分别对长度 6、5 的周期分类。

A position fixed by reflection must use a fixed color. Pair the remaining positions through the involution, add inventory over both positions, and handle lengths six and five separately.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"length":6,"words":7,"necklaces":4,"bracelets":9,"periods":[{"period":1,"words":1,"necklaces":1,"bracelets":1},{"period":2,"words":6,"necklaces":3,"bracelets":2},{"period":3,"words":0,"necklaces":0,"bracelets":0},{"period":6,"words":0,"necklaces":0,"bracelets":6}],"fixed":{"rotations":[7,1,1,1,7,1,1,1],"mirrors":[1,3,1,3,1,3,3,1]}}
{"length":5,"words":6,"necklaces":6,"bracelets":5,"periods":[{"period":1,"words":0,"necklaces":0,"bracelets":0},{"period":5,"words":6,"necklaces":6,"bracelets":5}],"fixed":{"rotations":[6,0,0,0,6,0,6,0],"mirrors":[4,4,4,4,4,4,4,4]}}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将颜色转移写成多项式矩阵，指数记录权重余数，在循环多项式环中用矩阵幂计算闭游走。对周期为 d 的候选块按重复次数换算原长度的目标余数。
2. 旋转不动词按 gcd 归到周期约束。对反射，需要按轴类型和颜色对合分别约束固定点与成对点；折叠环只沿半段转移。用 Burnside 计数轨道，用 Möbius 反演得到精确周期。
3. 除以群阶必须作为整数除法处理。用扩大的计数模数保留足够的信息，避免对合数模数下的不可逆因子取逆。矩阵幂的成本随长度仅对数增长，轴分类及因子枚举另计。

## English

### Solution

1. Use a polynomial transfer matrix whose exponents track weight residues. Matrix powers over a cyclic polynomial ring count closed walks. For a candidate block of period d, convert its weight residue using the number of repeats to test the full-length target.
2. Group rotation-fixed words by the period restriction determined by the gcd. For reflections, enforce separate conditions for fixed and paired positions according to the axis type and color involution. Count transitions on the folded half-cycle. Apply Burnside's lemma for orbits and Möbius inversion for exact periods.
3. Treat division by the group order as integer division. Working modulo a suitable multiple preserves enough information when the divisor is not invertible modulo the target modulus. Matrix exponentiation is logarithmic in word length, with additional work for axis classes and divisor enumeration.

[完整解答 / Solution](mirror.py)
