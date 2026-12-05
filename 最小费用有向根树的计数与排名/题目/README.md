# 最小费用有向根树的计数与排名

**Counting and Ranking Minimum-Cost Arborescences**

## 作答与判分 / Submission and grading

1. 在 `workspace/anchor.py` 中作答。 / Implement your answer in `workspace/anchor.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.


[中文](#中文) · [English](#english)

## 中文

维护带费用的有向图并查询以指定顶点为根的最小费用根树。统计最优解，计算排名及指定边的参与次数。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a directed graph with edge costs. For a specified root, find minimum-cost arborescences and query their count, rank, and edge participation.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 最小费用有向根树的计数与排名 / Counting and Ranking Minimum-Cost Arborescences

查询有向最小费用根树的精确数量、字典序反查与排名，以及指定边参与最优树的次数。

### 本地自测

在当前目录实现 `anchor.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

### 1. 有向根树

维护一个有向多重图。顶点编号 0 到 n−1。每条边有唯一数字 id、固定起点 u、终点 v、可变整数费用 cost 和可变启用状态。允许平行边和自环。端点及费用相同的两条边仍是不同选择。

每次查询指定一个根 root。一个可行根树须满足：

- 根没有入边，每个其他顶点恰好选择一条启用入边。
- 从根沿选中边的正方向能到达每个顶点。因此自环和脱离根的环不能被选中。
- 查询的 pins 中每条边都必须被选中。

树的费用为所选边的费用之和。负费用允许。最优树指满足本次 pins 的全部可行树中费用最低者。

一个树向量按**终点顶点编号递增**列出所选边 id，跳过根。例如根为 1，n=4 时依次列终点为 0、2、3 的边 id。按向量中**整数 id**的字典序给最优树排序，位置从 0 开始。不同选边集合对应不同向量。

### 2. 环境和限制

基准环境为 Windows / CPython 3.14.2。将解法写在 `anchor.py` 中，仅使用 Python 标准库。程序从标准输入读取命令，向标准输出写入回复。除导入标准库外，程序不读写文件、不联网、不启动子进程，也不调用外部本机代码。允许使用通用缓存。

- 1 ≤ n ≤ 18，0 ≤ 边数 ≤ 80。id 为 0..2^32−1 整数，**所有边 id 唯一**。端点有效。
- cost 为 −2^63..2^63−1 整数，总费用可能超出 64 位，输出使用精确整数。
- 每进程最多 5000 条命令，其中 query 最多 32 条。一条 query 最多 12 个 pins，4 个 at，4 个 probes 和 12 个 uses。
- 每场景新进程。每进程 60 秒、峰值工作集 512 MiB。在线场景每条命令的回复限 5 秒。
- UTF-8 NDJSON。每行一个合法 JSON 对象。每读一条立即回复并 flush。stdout 仅含回复，LF 行尾，stderr 为空，EOF 退出 0。可忽略空白输入行。
- 对象字段顺序和 JSON 空格不限。字段集合、类型、值与数组顺序须匹配。整数不可用布尔、浮点或字符串表示。拒绝重复 JSON 字段。

### 3. 初始化、更新及快照

第一条且仅第一条为 init。启用状态是布尔值，边初始顺序任意，顶点数、边 id 和端点随后保持不变。

```json
{"op":"init","vertices":3,"edges":[{"id":9,"u":0,"v":1,"cost":5,"enabled":true},{"id":2,"u":0,"v":1,"cost":5,"enabled":true},{"id":3,"u":0,"v":2,"cost":2,"enabled":true},{"id":8,"u":1,"v":2,"cost":2,"enabled":true}]}
```

```json
{"op":"cost","id":9,"cost":-9}
{"op":"enable","id":2,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- cost 替换该边费用，不改变启用状态。enable 替换启用状态，不改变费用。两种修改的 id 均存在。禁用边也可以改费用。
- save 复制保存全部边的费用和启用状态，覆盖旧槽。load 恢复该槽状态。槽号 0..31，load 保证槽已保存。后续修改和再次 load 均不改变已保存快照。

这些命令均回复恰好 {"ok":true}。

### 4. 查询

```json
{"op":"query","root":0,"pins":[],"at":[0,2,4],"probes":[[2,4],[9,8],[7,7]],"uses":[2,3,99]}
```

- root 为有效顶点。pins 中 id 存在且在本列表中各出现一次，顺序任意。如果指定了禁用边、自环、以根为终点的边，或同终点的不同边，就无法构成可行树。pins 仅对本次查询有效。
- at 与请求 at 同序。每项是 0..2^2048−1 的整数，查询对应位置的**完整树向量**，越界为 null。序号可乱序或重复。
- probes 与请求 probes 同序。每项请求是长度 n−1 的整数向量，元素是 0..2^32−1，可重复、可不在图中，也可组成非树、非最优树或违反 pins。before 是树向量严格小于该探针的**最优树数**，member 是探针是否为本次查询的最优树向量。
- uses 与请求 uses 同序。每项请求是 0..2^32−1 的 id，可重复、可不在图中。结果是本次查询的最优树中选用了该边的树数。
- 所有计数为精确非负整数。四个请求列表可为空。不可行时 possible=false、cost=null、count=0，所有 at 项为 null、所有 probes 项为 {"before":0,"member":false}、所有 uses 项为 0。仍返回全部字段。
- 查询不修改图或快照。n=1 且 pins 为空时，存在一棵费用为零的空树。

以上例的初始图和查询为例，最优向量依次为 [2,3]、[2,8]、[9,3]、[9,8]。回复为：

```json
{"possible":true,"cost":7,"count":4,"at":[[2,3],[9,3],null],"probes":[{"before":1,"member":false},{"before":3,"member":true},{"before":2,"member":false}],"uses":[2,2,0]}
```

若 pins=[9]，最优向量仅 [9,3]、[9,8]，费用仍为 7。若 pins=[2,9]，两条边都指向同一顶点，该查询不可行。负权环不会被整环计入树。局部最便宜的入边组合可能没有从根出发的路径。

<a id="spec-en"></a>

## 最小费用有向根树的计数与排名 / Counting and Ranking Minimum-Cost Arborescences

Query the exact count of minimum-cost arborescences, rank and unrank them lexicographically, and count the optima containing a given edge.

### Local Self-Test

Implement `anchor.py` in the current directory. The code provided with the problem handles input and output; the solving logic is left for implementation.

```sh
python -B -m unittest discover -s public_tests -v
```

This problem includes 16 public test scenarios. You can also view the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

### 1. Directed Rooted Tree

Maintain a directed multigraph. Vertices are numbered from 0 to n−1. Each edge has a unique numeric id, a fixed source u, a destination v, a mutable integer cost, and a mutable enabled status. Parallel edges and self-loops are allowed. Two edges with identical endpoints and costs are still distinct choices.

Each query specifies a root `root`. A valid rooted tree must satisfy:

- The root has no incoming edges, and every other vertex selects exactly one enabled incoming edge.
- Every vertex is reachable from the root by following the selected edges in their forward direction. Therefore, self-loops and cycles detached from the root cannot be selected.
- Every edge specified in the query's `pins` must be selected.

The cost of a tree is the sum of the costs of the selected edges. Negative costs are allowed. The optimal tree is the one with the minimum cost among all valid trees satisfying the current `pins`.

A tree vector lists the ids of the selected edges in **increasing order of their destination vertex numbers**, skipping the root. For example, if the root is 1 and n=4, the ids of edges with destinations 0, 2, and 3 are listed in that order. The optimal tree is sorted by the **lexicographical order** of the integer ids in the vector, with positions starting from 0. Different sets of selected edges correspond to different vectors.

### 2. Environment and Constraints

The benchmark environment is Windows / CPython 3.14.2. Write the solution in `anchor.py`, using only the Python standard library. The program reads commands from standard input and writes responses to standard output. Except for importing standard libraries, the program does not read or write files, does not connect to the network, does not spawn subprocesses, and does not call external native code. General-purpose caching is allowed.

- $1 \le n \le 18$, $0 \le \text{number of edges} \le 80$. id is an integer in $0..2^{32}-1$, **all edge ids are unique**. Endpoints are valid.
- cost is an integer in $-2^{63}..2^{63}-1$, and the total cost may exceed 64 bits; output using exact integers.
- Each process handles at most 5000 commands, of which at most 32 are queries. A single query has at most 12 pins, 4 at, 4 probes, and 12 uses.
- Each scenario starts a new process. Each process has a 60-second time limit and a peak working set of 512 MiB. In online scenarios, the reply to each command is limited to 5 seconds.
- UTF-8 NDJSON. One valid JSON object per line. Reply immediately and flush after reading each line. stdout contains only replies, with LF line endings, stderr is empty, and exit 0 on EOF. Blank input lines may be ignored.
- The order of object fields and JSON whitespace are unrestricted. The set of fields, types, values, and array order must match. Integers must not be represented as booleans, floats, or strings. Duplicate JSON fields are rejected.

### 3. Initialization, Updates, and Snapshots

The first and only first message is init. The enabled status is a boolean. The initial order of edges is arbitrary; the number of vertices, edge ids, and endpoints remain unchanged thereafter.

```json
{"op":"init","vertices":3,"edges":[{"id":9,"u":0,"v":1,"cost":5,"enabled":true},{"id":2,"u":0,"v":1,"cost":5,"enabled":true},{"id":3,"u":0,"v":2,"cost":2,"enabled":true},{"id":8,"u":1,"v":2,"cost":2,"enabled":true}]}
```

```json
{"op":"cost","id":9,"cost":-9}
{"op":"enable","id":2,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- cost replaces the cost of this edge without changing its enabled status. enable replaces the enabled status without changing the cost. Both modification IDs exist. Disabled edges can also have their costs modified.
- save copies and saves the costs and enabled statuses of all edges, overwriting the old slot. load restores the state of that slot. Slot numbers range from 0 to 31; load guarantees that the slot has been saved. Subsequent modifications and further loads do not alter the saved snapshot.

These commands all return exactly {"ok":true}.

### 4. Query

```json
{"op":"query","root":0,"pins":[],"at":[0,2,4],"probes":[[2,4],[9,8],[7,7]],"uses":[2,3,99]}
```

- `root` is a valid vertex. The `id`s in `pins` exist and appear exactly once in this list, in any order. If disabled edges, self-loops, edges ending at the root, or multiple edges with the same endpoint are specified, a feasible tree cannot be formed. `pins` is valid only for this query.
- `at` corresponds to the `at` in the request in the same order. Each item is an integer in the range 0..2^2048−1, querying the **complete tree vector** at the corresponding position; out-of-bounds returns `null`. Indices may be unordered or duplicated.
- `probes` corresponds to the `probes` in the request in the same order. Each item is an integer vector of length n−1, with elements in the range 0..2^32−1. Elements may be duplicated, may not exist in the graph, and may form a non-tree, a non-optimal tree, or violate `pins`. `before` is the **number of optimal trees** whose tree vector is strictly less than the probe, and `member` indicates whether the probe is the optimal tree vector for this query.
- `uses` corresponds to the `uses` in the request in the same order. Each item is an `id` in the range 0..2^32−1. Items may be duplicated or may not exist in the graph. The result is the number of trees selected in the optimal trees for this query that include the specified edge.
- All counts are exact non-negative integers. The four request lists may be empty. If infeasible, `possible=false`, `cost=null`, `count=0`, all `at` items are `null`, all `probes` items are `{"before":0,"member":false}`, and all `uses` items are `0`. All fields are still returned.
- The query does not modify the graph or snapshot. When n=1 and `pins` is empty, an empty tree with zero cost exists.

Taking the initial graph and query from the above example, the optimal vectors are [2,3], [2,8], [9,3], and [9,8] in sequence. The response is:

```json
{"possible":true,"cost":7,"count":4,"at":[[2,3],[9,3],null],"probes":[{"before":1,"member":false},{"before":3,"member":true},{"before":2,"member":false}],"uses":[2,2,0]}
```

If pins=[9], the optimal vectors are only [9,3] and [9,8], and the cost remains 7. If pins=[2,9], both edges point to the same vertex, making the query infeasible. Negative weight cycles are not counted by the integral tree. The locally cheapest combination of incoming edges may not have a path from the root.
