# 模环上仿射关系的构造与计数

**Construction and Counting of Affine Relations over Modular Rings**

## 作答与判分 / Submission and grading

1. 在 `workspace/circuit.py` 中作答。 / Implement your answer in `workspace/circuit.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 14 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 14 public subproblems, each run independently under the common formats and constraints below.

### 1. 复制后就地固定源槽 / Copy before pinning in place

复制模 6 的自由一元关系，再在原槽中固定 x=5，查询原槽和副本。

Copy a free one-dimensional relation modulo 6, pin x=5 in place, and query both slots.

### 2. 仿射像中的非单位坐标 / Recognize an image with a non-unit coordinate

在模 4 下将 x 映射为 (2x,x)，求像的大小，再判断 (0,2) 是否属于像。

Map x to (2x,x) modulo 4. Count the image and test membership of (0,2).

### 3. 检测空交集 / Detect an empty intersection

模 12 下分别建立 2x=2 与 2x=0，求两关系的交。

Intersect 2x=2 and 2x=0 modulo 12.

### 4. 消去隐藏见证后只计可见点 / Count visible join points after projection

模 6 下，把两份满足 2x−2y=0 的关系按第一份第二坐标和第二份第一坐标相等连接，只保留两端坐标。

Join two copies of 2x−2y=0 modulo 6 on their middle coordinate and retain the two outer coordinates.

### 5. 多对一映射只计一次 / Deduplicate a many-to-one image

模 12 下对 6x=6 的全部解施加 y=6x。求结果的计数与最小点。

Map all solutions of 6x=6 modulo 12 by y=6x, then query the count and minimum.

### 6. 超大模数的精确解数 / Count solutions under a huge modulus

在模 2¹⁰⁰ 下求 2⁷⁰x=2⁷⁵ 的解数和最小解。

Solve 2⁷⁰x=2⁷⁵ modulo 2¹⁰⁰ and return the exact count and least solution.

### 7. 按坐标字典序选最小解 / Minimize in coordinate lexicographic order

求 2x+3y=1 模 6 的解数及字典序最小点。

Count the solutions of 2x+3y=1 modulo 6 and find the lexicographically least point.

### 8. 归一化负系数与负常数 / Normalize negative coefficients and offsets

模 12 下求 −4x=−8 的统计量，再施加 x↦−x−1 并查询。

Analyze −4x=−8 modulo 12, then apply x↦−x−1 and query again.

### 9. 求解非单位系数的一元式 / Solve a non-unit coefficient equation

在模 12 下求 6x=6 的精确解数和最小解。

Return the exact number and least solution of 6x=6 modulo 12.

### 10. 在线回复仿射命令 / Respond to affine commands online

stdin 保持打开，依次发送 init、make 和 ask，每步在 5 秒内响应。例中 ask 对 2x+3y=1 模 6 查询。

Keep stdin open and send init, make and ask one at a time. Each response must arrive within five seconds. The query uses 2x+3y=1 modulo 6.

### 11. 按重复索引投影 / Project a duplicated coordinate

在模 6 的二维自由关系上临时固定 x=5，按 [1,1] 取坐标，并查询原关系。

Temporarily constrain x=5 in the free plane modulo 6, keep coordinates [1,1], then query the original slot.

### 12. 同槽连接使用两份独立变量 / Use independent variables in a self-join

模 6 下把一元自由关系与它自己连接，不施加等值条件并保留两边坐标。

Join a free one-dimensional relation modulo 6 with itself, adding no ties and retaining both coordinates.

### 13. 逐行重放仿射关系样例 / Replay the affine relation example

执行 workspace/samples/demo.ndjson 中的槽位操作、投影和查询，逐行匹配预期结果。

Run the slot operations, projections and queries in workspace/samples/demo.ndjson and match every expected reply.

### 14. 区分空元组与空集 / Distinguish an empty tuple from an empty relation

在模 8 下对零维关系查询一次，再加入常数矛盾 0=1 查询。

Query a zero-dimensional relation modulo 8, then impose the contradiction 0=1 and query again.

[中文](#中文) · [English](#english)

## 中文

维护模环上的仿射关系，支持映射、相交、连接和投影。计算不同可见结果的数量及字典序最小值。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 14 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 30 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain affine relations over a modular ring under mapping, intersection, joins, and projection. Count distinct visible results and find the lexicographically smallest one.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 14 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 30 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 模环上仿射关系的构造与计数 / Construction and Counting of Affine Relations over Modular Rings

### 1. 你在维护什么

固定一个模数m。一个宽度d的“回路”表示一个集合：

`S ⊆ {0,1,...,m-1}^d`。

坐标是可见端口。构造、连接和查询都只谈这个**集合**，不保存某个结果有多少种内部实现。
如果许多不同的中间状态映射到同一个可见元组，它们在结果集合里只算**一个**。

所有生成方式都由模m线性同余、仿射映射、交集、连接和投影构成。
集合可能为空。m可以是合数、素数幂或大合数；不能默认非零数都有逆元。

回路保存在编号0..255的槽位。槽位保存值：后续覆盖一个槽位，不改变其他槽位此前复制或算出的集合。
一次命令里的所有源槽位都读取**命令开始前**的值，再写入dst。因此dst可以等于src、left或right。

### 2. 协议与限制

输入、输出均为UTF-8 NDJSON：每行一个JSON对象。所有输入保证合法，无须处理非法操作。
每读取一行，就必须输出并flush一行响应。输入可以等待上一行响应后再决定下一条命令，不能等EOF。

- 第一条且仅第一条是init；所有源槽位保证已经赋值。
- 槽位编号：0..255。各个保存结果的宽度：0..16。
- 模数：`2 <= m <= 2^127-1`，进程中固定。
- 所有输入矩阵系数、偏置和同余右端项都是 `[-2^127, 2^127-1]` 内的JSON整数。
- 每个a最多32行；每行长度按相应命令指定。零行矩阵用 `[]`；有行但零列时用 `[[], ...]`。
- join的ties最多16项，允许重复，也允许同一端口与多个另一侧端口相连。
- keep长度0..16，索引有效，**允许重复**；按给定顺序输出坐标。
- 每个进程最多6000条命令，包括init和查询。
- 每个完整场景30秒，峰值工作集512 MiB；每条在线交互响应最多等待5秒。
- 进程计时包含解释器启动、JSON 输入输出与计算。

stdout只输出协议响应，必须用LF行尾且最后一行也有LF。stderr为空，EOF正常退出且返回码0。
响应对象的字段顺序和空格不限，字段集合、类型和值必须准确。JSON整数不接受浮点数或字符串代替，布尔也不能代替整数。

测试环境为 Windows 与 CPython 3.14.2。实现须集中在 `circuit.py`，只使用 Python 标准库。除正常导入标准库和读取本程序外，不得读取其他文件、创建持久化文件、联网、启动子进程、使用 `ctypes` 或加载系统 DLL。
可以缓存通用计算结果。程序须正确处理所有满足约束的输入，算法和内部表示不限。

### 3. 初始化

```json
{"op":"init","mod":12}
```

设置模数，所有槽位起初未赋值。响应 `{"ok":true}`。

### 4. 构造与更新槽位

以下命令都响应 `{"ok":true}`，包括构造出空集合的情况。
没有输入输出端口的隐式区分，所有坐标同等；也没有隐式的非零、可逆或单解保证。

#### make：同余方程组

```text
{"op":"make","dst":h,"dim":d,"a":[...],"b":[...]}
```

a有r行、d列，b长度r。在dst保存所有满足 `a*x ≡ b (mod m)` 的d维元组。
没有方程时就是全空间，不是空集合；矛盾方程产生空集合。

#### map：仿射像

```text
{"op":"map","src":s,"dst":h,"a":[...],"b":[...]}
```

若src宽度为d，a有e行、d列，b长度e，则结果宽度为e，保存：

`{ (a*x+b) mod m : x ∈ src }`。

**重复结果必须合并。** a可以奇异，可以有零行或重复行。

#### pin：施加条件

```text
{"op":"pin","src":s,"dst":h,"a":[...],"b":[...]}
```

若src宽度为d，a有r行、d列，b长度r，保存：

`{ x ∈ src : a*x ≡ b (mod m) }`。

结果仍是d维。它与map不同：pin筛选原元组，map计算新元组。

#### meet：交集

```json
{"op":"meet","left":1,"right":2,"dst":3}
```

左右宽度保证相同，结果为两集合的交集。

#### join：独立复制、连接、隐藏

```text
{"op":"join","left":l,"right":r,"dst":h,
 "ties":[[i,j],...],"keep":[k0,k1,...]}
```

设left宽度p、right宽度q。先独立取 `x ∈ left`、`y ∈ right`，要求每项 `[i,j]` 满足 `x[i]=y[j]`（模m的标准代表相等）。
然后把 `z=x+y` 作为长度p+q的**元组拼接**，保留 `(z[k0],z[k1],...)`，合并所有重复结果后写入dst。
这里x+y不表示逐元素加法。keep的0..p-1来自左侧，p..p+q-1来自右侧。
未保留坐标被隐藏：只要求存在，不计算它们有多少种取值。

特别地，即使left和right指向**同一槽位**，取出的x和y仍是两份独立选择；只有ties明确规定的等式才连接它们。
使用同一槽位不是自动共享其所有内部变量。

#### copy：保存槽位值

```json
{"op":"copy","src":1,"dst":2}
```

dst取得src当前的集合。后续覆盖src不影响dst。

### 5. 查询

所有查询都不改变任何槽位的数学值。

#### ask：计数与最小结果

```json
{"op":"ask","src":1}
```

响应恰好为：

```text
{"dim":d,"count":C,"first":F}
```

- C是集合中**不同元组的精确数量，不取模**。
- 非空时F是字典序最小元组，表示为长度d的JSON整数数组；各项在0..m-1。
- 字典序先比较第0项，再比较第1项，依次比较；不是按整数编码、坐标和、任意解或内部参数比较。
- 空集合C=0、F=null，仍需给出其宽度d。

#### probe：临时条件与可见坐标

```text
{"op":"probe","src":s,"a":[...],"b":[...],"keep":[...]}
```

先按pin的含义临时筛选src，再按keep投影和去重，返回与ask同格式的结果，dim等于keep长度。
keep索引指向src的坐标，允许乱序和重复。它不创建或覆盖任何槽位。

#### has：成员判断

```json
{"op":"has","src":1,"point":[2,1]}
```

point长度等于src宽度，输入各项保证在0..m-1。响应 `{"contains":true}` 或 `{"contains":false}`。

### 6. 容易混淆的语义例子

#### 中间实现不是可见结果数

模12下，`6*x=6` 有6个解：1,3,5,7,9,11。
再映射为 `y=6*x`，结果集合只有 `{(6)}`，不是6个结果。

#### 最小解不能机械拼接分模数的最小解

模6下，`2*x+3*y=1` 的解有6个，字典序最小解为 **[2,1]**。
不接受某个其他可行解，例如[2,3]。

#### 零维不是空

零维全集是只含空元组的集合 `{()}`，响应 `{"dim":0,"count":1,"first":[]}`。
非空集合投影到空keep也得到此集合；空集合投影后仍为空，count=0、first=null。

#### 反馈与连接不是路径计数

可以反复把已有回路与自身join，投影掉连接端口，再把结果写回原槽位。
在数学上，每一步只保存当前可见关系；旧的隐藏端口不会永久累积，内部选择的数量也不计入count。
命令描述的展开网络可能极大，资源限制照常适用。

### 公开测试

在本题目录完成 `circuit.py` 后运行以下命令。

```text
python -B -m unittest discover -s public_tests -v
```

样例输入和对应输出位于 [samples](workspace/samples/)。

<a id="spec-en"></a>

## 模环上仿射关系的构造与计数 / Construction and Counting of Affine Relations over Modular Rings

### 1. State and set semantics

Fix a modulus m. A relation of width d is a set `S ⊆ {0,1,...,m-1}^d`. Its coordinates are the visible ports. Construction, composition, and queries operate on sets. Different intermediate assignments that yield the same visible tuple count once.

Relations may be empty. All constructors are expressed through linear congruences modulo m, affine maps, intersections, joins, and projections. The modulus may be composite, including a large composite or a prime power. Nonzero residues need not be units.

Slots are numbered 0 through 255 and hold values. Overwriting a slot does not affect values previously copied to or computed in another slot. Every command reads its sources from the state at the start of the command. In particular, `dst` may equal `src`, `left`, or `right`.

### 2. Protocol and limits

Use UTF-8 NDJSON with one JSON object per line. All inputs are valid. For each command, emit and flush a response immediately. The next command can depend on the current response, so the program cannot wait for EOF.

- `init` occurs exactly once, as the first command. Source slots are already assigned.
- Slot numbers are 0 through 255. Stored widths are 0 through 16.
- A process uses one modulus, `2 <= m <= 2^127-1`.
- Matrix entries, biases, and right-hand sides are JSON integers in `[-2^127, 2^127-1]`.
- Each `a` has at most 32 rows, with the column count specified by the command. Use `[]` for zero rows and `[[], ...]` for rows of width zero.
- `join` allows at most 16 ties. Ties may repeat, and a port can be tied to multiple ports on the other side.
- `keep` has length 0 through 16. Its indices are valid and may repeat. Output coordinates follow the given order.
- At most 6000 commands per process, including initialization and queries.
- Each scenario has a budget of 30 seconds and 512 MiB peak working set. Each interactive response has a five-second bound (5 seconds). Timing includes interpreter startup, JSON I/O, and computation.

Standard output contains only response lines, each ending in LF, including the last. Leave stderr empty and exit with status 0 at EOF. Field order and whitespace may vary. Field sets, types, and values must be correct. A float, string, or Boolean cannot stand in for a JSON integer.

The test environment is Windows with CPython 3.14.2. Implement a single file, `circuit.py`, using the standard library. Apart from normal imports and reading the program itself, it must not read files, write persistent files, use the network, spawn subprocesses, or use `ctypes` or a system DLL. General-purpose caching and any internal representation are permitted.

### 3. Initialization

```json
{"op":"init","mod":12}
```

Set the modulus and leave all slots unassigned. Reply `{"ok":true}`.

### 4. Constructing and updating slot values

All constructors below reply `{"ok":true}`, including when they produce the empty set. Ports have equal standing, with no implicit direction, nonzero condition, invertibility, or uniqueness guarantee.

#### make: simultaneous congruences

```text
{"op":"make","dst":h,"dim":d,"a":[...],"b":[...]}
```

Use an r-by-d matrix a and an r-entry vector b. Store all d-tuples that satisfy `a*x ≡ b (mod m)`. No equations means the full space. Inconsistent equations give the empty set.

#### map: affine image

```text
{"op":"map","src":s,"dst":h,"a":[...],"b":[...]}
```

For a source of width d, use an e-by-d matrix a and an e-entry vector b. Store `{(a*x+b) mod m : x ∈ src}`, a relation of width e. Deduplicate results. The matrix may be singular or have zero or repeated rows.

#### pin: restriction

```text
{"op":"pin","src":s,"dst":h,"a":[...],"b":[...]}
```

For a source of width d, use an r-by-d matrix a and an r-entry vector b. Keep the original tuples satisfying `a*x ≡ b (mod m)`. The output width is still d.

#### meet: intersection

```json
{"op":"meet","left":1,"right":2,"dst":3}
```

The two source widths are equal. Store their set intersection.

#### join: independent choices, equality constraints, and projection

```text
{"op":"join","left":l,"right":r,"dst":h,
 "ties":[[i,j],...],"keep":[k0,k1,...]}
```

Let the source widths be p and q. Independently choose `x ∈ left` and `y ∈ right`. Each tie `[i,j]` requires `x[i]=y[j]` as canonical residues. Concatenate x and y to form a tuple z of length p+q, then keep `(z[k0],z[k1],...)` and deduplicate. The left indices are 0 through p-1, followed by q right indices. Hidden coordinates are existentially quantified.

The choices remain independent when both sources name the same slot. Only explicit ties relate their coordinates.

#### copy: copy a value

```json
{"op":"copy","src":1,"dst":2}
```

Copy the current value of `src` to `dst`. A later overwrite of `src` leaves the copy intact.

### 5. Queries

Queries leave all slot values unchanged.

#### ask: cardinality and first tuple

```json
{"op":"ask","src":1}
```

The entire response is:

```text
{"dim":d,"count":C,"first":F}
```

- C is the exact number of distinct tuples, without reduction modulo m.
- For a nonempty relation, F is the lexicographically least tuple, a d-entry JSON integer array with entries from 0 through m-1. Compare coordinate 0 first, then coordinate 1, and so on.
- For the empty set, give `C=0` and `F=null`, retaining its width d.

#### probe: temporary restriction and projection

```text
{"op":"probe","src":s,"a":[...],"b":[...],"keep":[...]}
```

Restrict the source as with `pin`, project to `keep`, and deduplicate. Return the `ask` response for that temporary relation. Each index addresses the original source coordinates and may appear in any order or more than once. Width is the length of `keep`. No slot is created or overwritten.

#### has: membership

```json
{"op":"has","src":1,"point":[2,1]}
```

The vector `point` has the source width and entries from 0 through m-1. Return `{"contains":true}` or `{"contains":false}`.

### 6. Examples

- Modulo 12, `6*x=6` has the 6 solutions 1, 3, 5, 7, 9, and 11. Mapping each to `y=6*x` gives just `{(6)}`.
- Modulo 6, `2*x+3*y=1` has 6 solutions. The lexicographically least is `[2,1]`. Another valid tuple such as `[2,3]` is not an acceptable witness.
- The full zero-dimensional relation is `{()}`, with `{"dim":0,"count":1,"first":[]}`. Projecting a nonempty relation to no coordinates gives this relation. The empty relation still has `count=0` and `first=null` after projection.
- A repeated self-join, projection, and overwrite can describe an unrolled network of enormous size. Each step keeps only the current visible relation. Hidden assignments add no multiplicity.

### Public tests

Complete `circuit.py` in this directory and run:

```text
python -B -m unittest discover -s public_tests -v
```

See [samples](workspace/samples/) for paired inputs and outputs.
