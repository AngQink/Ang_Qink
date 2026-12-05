# 动态森林的最大权独立集

**Maximum-Weight Independent Sets in Dynamic Forests**

## 作答与判分 / Submission and grading

1. 在 `workspace/forest.py` 中作答。 / Implement your answer in `workspace/forest.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 8 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 8 public subproblems, each run independently under the common formats and constraints below.

### 1. 断边和连边后的连通分量 / Update components after cutting and linking

对权重 [4,1,5,2] 的四点链断开 1–2，再连上 3–0，查询分量大小和两点约束。

Cut 1–2 in the four-node path weighted [4,1,5,2], then add 3–0 and query component size and endpoint constraints.

### 2. 精确比较超过 64 位的总权重 / Compare scores beyond 64 bits exactly

令星形中心权重为 M=2⁶³−1，两叶权重先各为 2⁶²−1，再改成 M，查询最优值。

Use center weight M=2⁶³−1 and leaf weights 2⁶²−1, then raise both leaves to M. Query the optimum.

### 3. 负权顶点被强制选入 / Handle forced negative weights

三点链两端权重为 −2⁶³，中间为 −1。指定选两端，并查询无约束最优。

Use a three-node path with end weights −2⁶³ and middle weight −1. Query with both ends forced in and without constraints.

### 4. 计数模合数后为零 / Count modulo a composite across query roots

四点树的边是 0–1、0–2、2–3，权重为 [−1,0,0,0]，模 6。依次从 0、1、2、3、0、2、1、3 查询。

Use edges 0–1, 0–2 and 2–3 with weights [−1,0,0,0] and modulus 6. Query from 0,1,2,3,0,2,1,3.

### 5. 计入查询路径外的分支 / Include branches outside the queried path

边为 0–1、1–2、1–3，权重 [4,1,4,100]。分别指定选 0、2 和选 1、3。

Use edges 0–1, 1–2 and 1–3 with weights [4,1,4,100]. Force in 0 and 2, then force in 1 and 3.

### 6. 保持输入打开时返回结果 / Flush replies before EOF

在 stdin 打开时依次发送单个零权节点的 init 和 ask，两次都在 5 秒内返回，EOF 后正常退出。

Send init and ask for a single zero-weight node while stdin stays open. Each reply must arrive within five seconds.

### 7. 逐行重放森林样例 / Replay the forest example

执行 workspace/samples/demo.ndjson，按顺序验证改权、断边、重连和查询的全部响应。

Run workspace/samples/demo.ndjson and match all weight updates, disconnections, reconnections and queries in order.

### 8. 零余数与可行性 / Separate a zero residue from infeasibility

三个零权点构成星形，模 4。比较无约束、排除中心和对中心同时给两种相反条件。

Use three zero-weight nodes in a star modulo 4. Compare unrestricted queries, excluding the center and contradictory states on the same node.

[中文](#中文) · [English](#english)

## 中文

维护带权森林，处理连边、删边和权重修改。在给定顶点取舍条件下，求最优权重并计数。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 8 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a weighted forest under link, cut, and weight updates. Find and count maximum-weight independent sets subject to specified vertex-inclusion conditions.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 8 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 动态森林的最大权独立集 / Maximum-Weight Independent Sets in Dynamic Forests

实现单文件 `forest.py`。维护一个顶点带权的无向森林，支持在线连边、断边和改权，并精确回答连通分量的最大权独立集、最优方案数，以及强制两个顶点状态后的结果。

算法与数据结构由你决定。需要同时满足语义、在线响应和资源限制。

### 1. 运行环境

测试环境为 Windows 与 CPython 3.14.2。实现须集中在 `forest.py`，只使用 Python 标准库。除正常导入标准库和读取本程序外，不得读取其他文件、创建持久化文件、联网或启动子进程。

输入输出为 UTF-8 NDJSON，每行一个 JSON 对象，stdout 只输出协议响应，行尾为 LF。每读取一条命令，必须立即输出并 flush 一条响应，不能等 EOF。输入可能在收到上一条响应后才继续生成。EOF 正常退出，返回码0；stderr 应为空。

所有输入保证合法且满足下述约束，不要求为无效JSON、非法操作或越界提供错误处理。输出对象的字段次序和分隔空格不限，字段集合、类型和值必须准确；整数必须输出为JSON整数，布尔值为JSON布尔值。

### 2. 数学定义

- 顶点为 `0..n-1`。每个顶点u具有整数权重w[u]。
- 图始终是无自环、无重边的无向森林，可以不连通。
- 一个独立集是顶点子集S，其中没有一条边的两个端点同时属于S。空集合法，权重为0。
- 集合权重为其顶点权重之和。最大权独立集可以有多个；**方案数计算不同的顶点子集**，不计算遍历顺序或选择过程。
- 所有查询只考虑所指定的那个连通分量；其他分量不参与权重或方案数。
- 权重之和使用精确整数，不能用浮点数近似，也不对权重取模。顶点权重为有符号64位整数（含两端），答案之和可能超出64位。
- 方案数对初始化给定的m取非负模。m可以是合数。**ways=0只是计数的模结果，不代表无解。** 可行性由明确的possible字段表示。
- 查询不改变抽象图、顶点权重或其他查询的数学结果。

### 3. 初始化

第一条且仅第一条命令为：

```json
{"op":"init","weights":[w0,w1,...],"edges":[[u,v],...],"mod":m}
```

n等于weights长度，保证 `1 <= n <= 100000`；edges是合法森林，每个无向边仅出现一次，端点顺序任意。m为整数，满足 `2 <= m <= 2147483647`，不保证为素数。

响应：`{"ok":true}`。

### 4. 修改

以下操作统一响应 `{"ok":true}`：

| 命令 | 语义与保证 |
|---|---|
| `{"op":"set","u":u,"w":w}` | 将u的权重替换为w；允许与原权重相同 |
| `{"op":"link","u":u,"v":v}` | 添加无向边(u,v)；保证u、v在不同连通分量 |
| `{"op":"cut","u":u,"v":v}` | 删除无向边(u,v)；保证该边存在；端点顺序任意 |

顶点集合与m在一个进程中固定。没有额外的隐式根，也没有未说明的重置操作。

### 5. 单顶点条件查询

命令：`{"op":"ask","u":u}`。

令C为u所在连通分量。响应必须恰好为：

```text
{"n":|C|,
 "best":{"weight":W,"ways":K},
 "out":{"weight":W0,"ways":K0},
 "in":{"weight":W1,"ways":K1}}
```

- best：C中无额外限制的最大权独立集及其方案数模m。
- out：强制u不属于独立集时的最优权重和方案数。
- in：强制u属于独立集时的最优权重和方案数。

这三种问题在森林中总是可行。in的权重可能为负。若out与in的最优权重相同，best的ways应为两者ways之和模m，因为这两类顶点子集互不相同。

### 6. 双顶点条件查询

命令：`{"op":"pair","u":u,"v":v,"su":s,"sv":t}`，s与t分别为0或1。0表示强制该顶点不选，1表示强制选择。

1. 若u、v不连通，仅响应 `{"connected":false}`，不把两个分量合并求解。
2. 若连通但条件不可同时满足，仅响应 `{"connected":true,"possible":false}`。
3. 否则响应 `{"connected":true,"possible":true,"weight":W,"ways":K}`。

W和K是**整个连通分量**在两个强制条件下的最优权重和方案数模m，不是仅对u到v的路径求解。路径外的分支也必须计入。

允许u=v：s=t时相当于一个强制条件，s!=t时不可行。相邻的两个顶点都强制选中时也不可行。可行答案即使K=0也必须输出possible=true。

### 7. 例子

三点星形：边为(0,1)、(0,2)，权重全为0，m=4。全部独立集是：空集、{0}、{1}、{2}、{1,2}。

`ask 0` 的响应为：

```json
{"n":3,"best":{"weight":0,"ways":1},"out":{"weight":0,"ways":0},"in":{"weight":0,"ways":1}}
```

`pair(0,0,0,0)` 是可行的，响应：

```json
{"connected":true,"possible":true,"weight":0,"ways":0}
```

因为有4个最优集合满足0不选，其计数模4为0。这个零不能被当作“不存在”。

将顶点0改为权重-7，单独强制选择0时仍可行，最优权重-7，ways=1。

### 8. 规模与资源

- 每个独立进程最多60000条命令（包括init）；n最多100000，初始边数最多n-1。
- 每个set的新权重在 `[-2^63,2^63-1]` 内。
- 进程峰值工作集上限为 **512 MiB**。每个场景限时 **60 秒**，包含解释器启动、JSON 输入输出与命令处理。
- 在线交互检查会在每条命令后等待响应，最多5秒；不允许读完整个未来脚本再离线求解。
- 数据包括长路径、高度数顶点、打乱编号的大树、反复切换查询顶点、非单位和零计数、频繁改权/切边/重连，以及同时具有这些性质的组合。

可以缓存、共享或重组内部结构，但不能让查询顺序影响结果，也不能把不可逆的模运算当作普通实数除法。每次查询遍历整个大分量或把所有方案计数永久保留为无限精度整数，都可能无法满足资源限制；实现选择仍由你决定。

### 公开测试

在本题目录完成 `forest.py` 后运行以下命令。

```text
python -B -m unittest discover -s public_tests -v
```

样例输入和对应输出位于 [samples](workspace/samples/)。

<a id="spec-en"></a>

## 动态森林的最大权独立集 / Maximum-Weight Independent Sets in Dynamic Forests

Implement a single file `forest.py`. Maintain an undirected forest with vertex weights, supporting online edge additions, edge deletions, and weight updates, and accurately answer queries for the maximum weight independent set of connected components, the number of optimal solutions, and the results after forcing the states of two vertices.

The algorithm and data structures are up to you. It must simultaneously satisfy semantics, online response capabilities, and resource constraints.

### 1. Runtime Environment

The test environment is Windows and CPython 3.14.2. The implementation must be concentrated in `forest.py`, using only the Python standard library. Except for normal imports of standard libraries and reading this program, no other files may be read, persistent files created, network connections established, or subprocesses launched.

Input and output are UTF-8 NDJSON, with one JSON object per line. `stdout` only outputs protocol responses, with line endings as LF. For each command read, a response must be immediately output and flushed; do not wait for EOF. Input may continue to be generated only after the previous response has been received. Exit normally on EOF with return code 0; `stderr` should be empty.

All inputs are guaranteed to be valid and satisfy the constraints below; error handling for invalid JSON, illegal operations, or out-of-bounds access is not required. The order of fields and spacing in output objects are unrestricted; the field set, types, and values must be accurate; integers must be output as JSON integers, and booleans as JSON booleans.

### 2. Mathematical Definitions

- Vertices are `0..n-1`. Each vertex $u$ has an integer weight $w[u]$.
- The graph is always an undirected forest with no self-loops and no multi-edges, and may be disconnected.
- An independent set is a subset of vertices $S$ such that no edge has both endpoints in $S$. The empty set is valid, with weight 0.
- The weight of a set is the sum of the weights of its vertices. There may be multiple maximum weight independent sets; **the number of solutions counts distinct vertex subsets**, not traversal orders or selection processes.
- All queries consider only the specified connected component; other components do not contribute to weights or solution counts.
- Weight sums use exact integers; floating-point approximations are not allowed, nor are weights taken modulo any number. Vertex weights are signed 64-bit integers (inclusive of endpoints), and the sum of answers may exceed 64 bits.
- The number of solutions is taken modulo $m$, which is given at initialization. $m$ can be composite. **ways=0 is merely the modular result of the count and does not imply infeasibility.** Feasibility is indicated by the explicit `possible` field.
- Queries do not alter the abstract graph, vertex weights, or the mathematical results of other queries.

### 3. Initialization

The first and only first command is:

```json
{"op":"init","weights":[w0,w1,...],"edges":[[u,v],...],"mod":m}
```

n equals the length of weights, ensuring `1 <= n <= 100000`; edges form a valid forest, each undirected edge appears only once, and the order of endpoints is arbitrary. m is an integer satisfying `2 <= m <= 2147483647`, and it is not guaranteed to be prime.

Response: `{"ok":true}`.

### 4. Modifications

The following operations uniformly respond with `{"ok":true}`:

| Command | Semantics and Guarantees |
|---|---|
| `{"op":"set","u":u,"w":w}` | Replace the weight of u with w; it is allowed to be the same as the original weight |
| `{"op":"link","u":u,"v":v}` | Add an undirected edge (u,v); it is guaranteed that u and v are in different connected components |
| `{"op":"cut","u":u,"v":v}` | Delete the undirected edge (u,v); it is guaranteed that this edge exists; the order of endpoints is arbitrary |

The set of vertices and m remain fixed within a single process. There is no implicit root, nor are there any unspecified reset operations.

### 5. Single-Vertex Conditional Query

Command: `{"op":"ask","u":u}`.

Let C be the connected component containing u. The response must be exactly:

```text
{"n":|C|,
 "best":{"weight":W,"ways":K},
 "out":{"weight":W0,"ways":K0},
 "in":{"weight":W1,"ways":K1}}
```

- best: The maximum weight independent set in C without additional constraints, along with the number of such sets modulo $m$.
- out: The optimal weight sum and the number of sets when vertex $u$ is forced to be excluded from the independent set.
- in: The optimal weight sum and the number of sets when vertex $u$ is forced to be included in the independent set.

These three problems are always feasible in a forest. The weight for `in` may be negative. If the optimal weights for `out` and `in` are identical, the `ways` for `best` should be the sum of the `ways` for both, modulo $m$, because these two classes of vertex subsets are distinct.

### 6. Dual Vertex Condition Query

Command: `{"op":"pair","u":u,"v":v,"su":s,"sv":t}`, where $s$ and $t$ are either 0 or 1. 0 indicates that the vertex is forced to be unselected, and 1 indicates that the vertex is forced to be selected.

1. If $u$ and $v$ are not connected, respond only with `{"connected":false}` without merging the two components for solving.
2. If they are connected but the conditions cannot be satisfied simultaneously, respond only with `{"connected":true,"possible":false}`.
3. Otherwise, respond with `{"connected":true,"possible":true,"weight":W,"ways":K}`.

$W$ and $K$ represent the optimal weight sum and the number of sets modulo $m$ for the **entire connected component** under the two forced conditions, not just for the path between $u$ and $v$. Branches outside the path must also be taken into account.

It is allowed that $u=v$: if $s=t$, this is equivalent to a single forced condition; if $s \neq t$, it is infeasible. It is also infeasible if two adjacent vertices are both forced to be selected. Even if $K=0$, a feasible answer must output `possible=true`.

### 7. Example

Three-point star: edges are $(0,1)$ and $(0,2)$, all weights are 0, and $m=4$. The independent sets are: the empty set, $\{0\}$, $\{1\}$, $\{2\}$, and $\{1,2\}$.

The response to `ask 0` is:

```json
{"n":3,"best":{"weight":0,"ways":1},"out":{"weight":0,"ways":0},"in":{"weight":0,"ways":1}}
```

`pair(0,0,0,0)` is feasible, response:

```json
{"connected":true,"possible":true,"weight":0,"ways":0}
```

Since there are 4 optimal sets that do not select 0, their count modulo 4 is 0. This zero cannot be interpreted as "non-existent."

Changing vertex 0 to have a weight of -7 allows it to be selected individually while remaining feasible, with an optimal weight of -7 and ways=1.

### 8. Scale and Resources

- Each independent process can execute at most 60,000 commands (including init); $n$ is at most 100,000, with an initial number of edges at most $n-1$.
- The new weight for each set falls within `[-2^63, 2^63-1]`.
- The peak working set limit for each process is **512 MiB**. Each scenario has a time limit of **60 seconds**, including interpreter startup, JSON input/output, and command processing.
- Online interactive checking waits for a response after each command, with a maximum wait time of 5 seconds; it is not allowed to read the entire future script and solve offline.
- The data includes long paths, high-degree vertices, randomly numbered trees, frequent switching of query vertices, non-unit and zero counts, frequent weight changes/edge cuts/reconnections, and combinations of these properties.

You may cache, share, or reorganize internal structures, but you must not let the query order affect the results, nor treat irreversible modular arithmetic as ordinary real-number division. Traversing the entire large component for each query or permanently retaining all solution counts as arbitrary-precision integers may fail to meet resource constraints; the implementation choice is up to you.

### Public Testing

After completing `forest.py` in this problem directory, run the following command.

```text
python -B -m unittest discover -s public_tests -v
```

Sample inputs and corresponding outputs are located in [samples](workspace/samples/).
