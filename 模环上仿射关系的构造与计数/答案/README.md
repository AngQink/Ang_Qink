# 模环上仿射关系的构造与计数 / Construction and Counting of Affine Relations over Modular Rings

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 复制后就地固定源槽 / Copy before pinning in place

就地固定只更新目标对象。原槽成为单点 [5]，副本仍有 6 个点且最小点是 [0]。

Replace only the destination. The source slot becomes the singleton [5]; the copied relation still has six points and minimum [0].

### 2. 仿射像中的非单位坐标 / Recognize an image with a non-unit coordinate

第二坐标确定 x，因此 4 个输入都产生不同输出；x=2 时得到 (0,2)。最小点为 (0,0)。

The second coordinate determines x, so the map gives four distinct outputs. x=2 yields (0,2), and (0,0) is the least point.

### 3. 检测空交集 / Detect an empty intersection

两式分别要求 x≡1 和 x≡0 模 6，不能同时成立。返回一维空集，计数 0、最小点 null。

The two constraints reduce to x≡1 and x≡0 modulo 6, so the one-dimensional intersection is empty and its minimum is null.

### 4. 消去隐藏见证后只计可见点 / Count visible join points after projection

每段要求端点差是 0 或 3 模 6。合并后两端仍须同余模 3，每个起点有两种终点，所以可见点是 12 个。隐藏坐标的多种取值不会重复计数。

Each segment changes its coordinate by 0 or 3 modulo 6. The outer coordinates must therefore agree modulo 3, giving 12 visible points regardless of how many middle witnesses exist.

### 5. 多对一映射只计一次 / Deduplicate a many-to-one image

6x=6 恰好允许六个奇数。每个解映射到 6，像是单点 [6]。

The six odd solutions all map to 6. The image is the single point [6].

### 6. 超大模数的精确解数 / Count solutions under a huge modulus

约分得到 x≡32 模 2³⁰。一个完整模 2¹⁰⁰ 的代表区间中有 2⁷⁰ 个解，最小解为 32。

Divide through to obtain x≡32 modulo 2³⁰. This gives 2⁷⁰ solutions among the modulo-2¹⁰⁰ representatives, with least solution 32.

### 7. 按坐标字典序选最小解 / Minimize in coordinate lexicographic order

y 必须是奇数，且 x≡2 模 3。x∈{2,5}、y∈{1,3,5}，共六点，先比较 x 再比较 y 得 (2,1)。

y is odd and x≡2 modulo 3. The six pairs come from x∈{2,5} and y∈{1,3,5}; comparing x first gives (2,1).

### 8. 归一化负系数与负常数 / Normalize negative coefficients and offsets

原关系是 x≡2 模 3，有四点且最小为 2。映射后是 x≡0 模 3，仍有四点，最小为 0。

The original relation is x≡2 modulo 3 with four points and minimum 2. The map changes the residue to 0 modulo 3, preserving the count and making the minimum 0.

### 9. 求解非单位系数的一元式 / Solve a non-unit coefficient equation

系数和模数的最大公因数是 6。约分得到 x≡1 模 2，在 0 到 11 之间有六个奇数，最小是 1。

The coefficient and modulus share gcd 6. Dividing gives x≡1 modulo 2, hence six odd representatives and minimum 1.

### 10. 在线回复仿射命令 / Respond to affine commands online

init、make 各返回 ok，ask 返回 6 个解和最小点 (2,1)。每条响应完成后立刻 flush。

Acknowledge init and make; ask returns six solutions and minimum (2,1). Flush each reply as it is generated.

### 11. 按重复索引投影 / Project a duplicated coordinate

投影结果为 (y,y)，故有六个点且最小点 (0,0)。probe 不写回槽位，原关系仍有 36 个点。

The image consists of (y,y), giving six points with minimum (0,0). A probe does not change the original slot, whose count stays 36.

### 12. 同槽连接使用两份独立变量 / Use independent variables in a self-join

两侧取值各有六种，笛卡儿积有 36 个点。读取同一槽也要为两份关系分配独立变量。

The two variables independently take six values, so the product has 36 points. Reads from the same slot still represent separate copies for the join.

### 13. 逐行重放仿射关系样例 / Replay the affine relation example

变换先读取源关系，再按坐标映射或联立约束得到新关系。查询只在可见坐标中去重并求字典序最小点。

Read the source relation before applying a coordinate map or combining constraints. Deduplicate in the visible coordinate space and find its lexicographic minimum.

### 14. 区分空元组与空集 / Distinguish an empty tuple from an empty relation

无约束的零维关系只有 1 个点 []。加入矛盾后无点，返回计数 0 和最小点 null。

The unconstrained zero-dimensional relation contains the single point []. The contradiction removes it, leaving count zero and minimum null.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将非空关系表示为偏移量与模格生成元。加入模数倍的坐标基向量后，使用扩展欧几里得整理整数格基。仿射像与投影可直接变换偏移和生成元，再化为同样的表示。
2. 条件约束利用同余的可解性限制自由方向。交集可由对偶约束实现，连接则先做独立直积，对连接坐标施等式，最后投影。答案来自投影后的格的指数和规范代表，而不是中间变量的赋值数。
3. 模数可以合成，普通域上的逆元消元不能直接套用。零维有可能是只含空元组的集合。归约代表时必须遵循题目的坐标字典序，不能分别取各素因子分量的最小值再拼接。

## English

### Solution

1. Represent a nonempty relation by an offset and generators for a lattice of residues. Include modulus-times-coordinate directions, then use extended Euclid to reduce the integer lattice basis. Affine images and projections transform the offset and generators before reduction back to the same representation.
2. Restriction uses congruence solvability to constrain the free directions. Intersections can be expressed using dual constraints. A join starts with an independent product, enforces equality on tied coordinates, and projects. Count distinct outputs using the projected lattice index and obtain the canonical representative from that lattice.
3. The modulus can be composite, so field elimination using arbitrary inverses does not apply. A zero-dimensional relation may consist of the empty tuple. Reduce representatives in the required coordinate order rather than taking independent prime-component minima and combining them.

[完整解答 / Solution](circuit.py)
