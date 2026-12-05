# 带下界和锁定边的最小费用流

**Minimum-Cost Flow with Lower Bounds and Fixed Edges**

## 作答与判分 / Submission and grading

1. 在 `workspace/tide.py` 中作答。 / Implement your answer in `workspace/tide.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 16 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 16 public subproblems, each run independently under the common formats and constraints below.

### 1. 零边网络 / Use the empty flow on a zero-edge network

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":1,"balance":[0],"edges":[]}
{"op":"solve","pins":[],"inspect":[]}
~~~

</details>

### 2. 拒绝总平衡非零 / Reject a nonzero total balance

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `possible` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `possible` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[1,1],"edges":[{"id":22,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
{"op":"solve","pins":[],"inspect":[3]}
~~~

</details>

### 3. 处理负费用自环及锁定 / Handle negative loops and pins

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":1,"balance":[0],"edges":[{"id":0,"u":0,"v":0,"lo":1,"hi":3,"cost":-5},{"id":4294967295,"u":0,"v":0,"lo":1,"hi":4,"cost":0},{"id":18,"u":0,"v":0,"lo":1,"hi":2,"cost":1}]}
{"op":"solve","pins":[],"inspect":[0,4294967295,18]}
{"op":"solve","pins":[[4294967295,3]],"inspect":[4294967295]}
~~~

</details>

### 4. 平衡为零也可能送不出流 / Reject an insufficient routing capacity

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `possible` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `possible` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[2,-2],"edges":[{"id":3,"u":1,"v":0,"lo":0,"hi":3,"cost":0}]}
{"op":"solve","pins":[],"inspect":[]}
~~~

</details>

### 5. 利用负费循环降低费用 / Use a negative-cost circulation

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[0,0],"edges":[{"id":19,"u":0,"v":1,"lo":0,"hi":3,"cost":-5},{"id":21,"u":1,"v":0,"lo":0,"hi":2,"cost":2}]}
{"op":"solve","pins":[],"inspect":[19,21]}
{"op":"solve","pins":[[19,1]],"inspect":[21]}
~~~

</details>

### 6. 先扣除边的下界 / Subtract lower bounds before solving

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[1,-1],"edges":[{"id":2,"u":0,"v":1,"lo":2,"hi":4,"cost":4},{"id":7,"u":1,"v":0,"lo":0,"hi":3,"cost":-2}]}
{"op":"solve","pins":[],"inspect":[7,2]}
~~~

</details>

### 7. 平行边用编号确定代表流 / Tie-break parallel flows by ID

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[3,-3],"edges":[{"id":22,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
{"op":"solve","pins":[],"inspect":[22,3,22]}
{"op":"solve","pins":[[22,2]],"inspect":[3,22]}
~~~

</details>

### 8. 菱形网络中的等费路径 / Use raw path costs in a diamond network

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":4,"balance":[4,0,0,-4],"edges":[{"id":16,"u":0,"v":1,"lo":0,"hi":4,"cost":3},{"id":1,"u":1,"v":3,"lo":0,"hi":4,"cost":7},{"id":9,"u":0,"v":2,"lo":0,"hi":4,"cost":-9},{"id":3,"u":2,"v":3,"lo":0,"hi":4,"cost":19}]}
{"op":"solve","pins":[],"inspect":[1,3,9,16]}
{"op":"solve","pins":[[16,2]],"inspect":[1,3]}
~~~

</details>

### 9. 临时锁定改变最优费用 / Keep objective changes from pins temporary

处理以下 5 条命令并按原顺序给出恰好 5 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 5 commands below and return exactly 5 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[2,-2],"edges":[{"id":1,"u":0,"v":1,"lo":0,"hi":3,"cost":-1},{"id":2,"u":0,"v":1,"lo":0,"hi":3,"cost":4}]}
{"op":"solve","pins":[],"inspect":[1,2]}
{"op":"solve","pins":[[1,0]],"inspect":[2,1]}
{"op":"solve","pins":[[1,9]],"inspect":[1]}
{"op":"solve","pins":[],"inspect":[2]}
~~~

</details>

### 10. 空修改保留网络 / Keep the network through an empty patch

处理以下 7 条命令并按原顺序给出恰好 7 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 7 commands below and return exactly 7 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `patch` → `solve` → `save` → `load` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[1,-1],"edges":[{"id":22,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
{"op":"solve","pins":[],"inspect":[22]}
{"op":"patch","edges":[],"balance":[]}
{"op":"solve","pins":[],"inspect":[3]}
{"op":"save","slot":30}
{"op":"load","slot":30}
{"op":"solve","pins":[],"inspect":[]}
~~~

</details>

### 11. 上界限制负费循环 / Bound a negative cycle by capacity

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[0,0],"edges":[{"id":31,"u":0,"v":1,"lo":1,"hi":1,"cost":-3},{"id":32,"u":1,"v":0,"lo":0,"hi":4,"cost":1}]}
{"op":"solve","pins":[],"inspect":[31,32]}
~~~

</details>

### 12. 恢复完整网络快照 / Restore complete flow snapshots

处理以下 14 条命令并按原顺序给出恰好 14 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 14 commands below and return exactly 14 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `save` → `solve` → `patch` → `save` → `solve` → `load` → `solve` → `patch` → `solve` → `load` → `solve` → `load` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[3,-3],"edges":[{"id":22,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
{"op":"save","slot":31}
{"op":"solve","pins":[],"inspect":[22,3,22]}
{"op":"patch","edges":[[22,0,4,-1]],"balance":[[0,1],[1,-1]]}
{"op":"save","slot":0}
{"op":"solve","pins":[],"inspect":[22,3]}
{"op":"load","slot":31}
{"op":"solve","pins":[],"inspect":[22,3]}
{"op":"patch","edges":[[3,0,0,2]],"balance":[]}
{"op":"solve","pins":[],"inspect":[3]}
{"op":"load","slot":31}
{"op":"solve","pins":[],"inspect":[3]}
{"op":"load","slot":0}
{"op":"solve","pins":[],"inspect":[22]}
~~~

</details>

### 13. 锁定顺序不影响可行性 / Make the order of pins irrelevant

处理以下 5 条命令并按原顺序给出恰好 5 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 5 commands below and return exactly 5 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":4,"balance":[4,0,0,-4],"edges":[{"id":16,"u":0,"v":1,"lo":0,"hi":4,"cost":3},{"id":1,"u":1,"v":3,"lo":0,"hi":4,"cost":7},{"id":9,"u":0,"v":2,"lo":0,"hi":4,"cost":-9},{"id":3,"u":2,"v":3,"lo":0,"hi":4,"cost":19}]}
{"op":"solve","pins":[[9,1],[16,3]],"inspect":[9,16]}
{"op":"solve","pins":[[16,3],[9,1]],"inspect":[16]}
{"op":"solve","pins":[[9,2],[16,3]],"inspect":[1]}
{"op":"solve","pins":[],"inspect":[3]}
~~~

</details>

### 14. 修改后重新建有效网络 / Rebuild the active network after edits

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve` → `patch` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":4,"balance":[1,1,0,-2],"edges":[{"id":16,"u":0,"v":1,"lo":0,"hi":4,"cost":3},{"id":1,"u":1,"v":3,"lo":0,"hi":4,"cost":7},{"id":9,"u":0,"v":2,"lo":0,"hi":4,"cost":-9},{"id":3,"u":2,"v":3,"lo":0,"hi":4,"cost":19}]}
{"op":"solve","pins":[],"inspect":[16,1]}
{"op":"patch","edges":[],"balance":[[1,0],[3,-1]]}
{"op":"solve","pins":[],"inspect":[1,16]}
~~~

</details>

### 15. 保留超 64 位流量和费用 / Preserve wide flows and exact costs

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[18446744073709551614,-18446744073709551614],"edges":[{"id":2,"u":0,"v":1,"lo":9223372036854775806,"hi":9223372036854775807,"cost":9223372036854775807},{"id":10,"u":0,"v":1,"lo":9223372036854775806,"hi":9223372036854775807,"cost":9223372036854775806},{"id":4294967295,"u":0,"v":0,"lo":9223372036854775806,"hi":9223372036854775807,"cost":-9223372036854775807}]}
{"op":"solve","pins":[],"inspect":[2,10,4294967295]}
~~~

</details>

### 16. 每条边的区间独立求极值 / Optimize each inspected range independently

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `flow`, `possible`, `ranges` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `flow`, `possible`, `ranges` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","vertices":2,"balance":[2,-2],"edges":[{"id":10,"u":0,"v":1,"lo":0,"hi":2,"cost":0},{"id":2,"u":0,"v":1,"lo":0,"hi":2,"cost":0},{"id":5,"u":0,"v":1,"lo":0,"hi":2,"cost":0}]}
{"op":"solve","pins":[],"inspect":[2,5,10]}
{"op":"solve","pins":[[5,2]],"inspect":[10,5,2]}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

在带下界、容量和费用的有向网络中处理快照及临时锁定。求最小费用、规范流和各查询边在最优流中的取值区间。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Handle snapshots and temporary edge fixings in a directed network with lower bounds, capacities, and costs. Find the minimum cost, a canonical flow, and optimal-flow intervals for requested edges.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges

维护有向网络，求带流量上下界及临时锁定的最小费用流，并查询最优流中各边的可取区间。

### 本地自测

在当前目录实现 `tide.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

### 1. 对象

维护一个有向多重图。顶点编号 0 到 n-1。每条边有唯一数字 id、固定端点 u 和 v，以及可变下界 lo、上界 hi、单位费用 cost。允许自环和同端点的多条边。各边各自分配一个整数流量 f。

每个顶点有整数 balance。可行流必须同时满足：

- 每条边满足 lo ≤ f ≤ hi。
- 对每个顶点，所有出边流量之和减去所有入边流量之和等于 balance。自环在两边各计一次，净贡献为零。balance 为正代表净流出。
- 查询若临时锁定了某条边的流量，还必须满足该锁定值。

总费用是所有边的 cost × f 之和，包括自环。负费用允许。若可行，先将总费用最小化，然后按**边 id 数值递增**排列流量，从所有最小费用流中取流量向量字典序最小者。每条锁定都只在当前查询有效。

### 2. 环境和限制

基准环境为 Windows / CPython 3.14.2。将解法写在 `tide.py` 中，仅使用 Python 标准库。程序从标准输入读取命令，向标准输出写入回复。除导入标准库外，程序不读写文件、不联网、不启动子进程，也不调用外部本机代码。允许使用通用缓存。

- 1 ≤ n ≤ 24，0 ≤ 边数 ≤ 96。id 为 0..2^32−1 整数，互不相同。端点编号有效。
- 0 ≤ lo ≤ hi ≤ 2^63−1。费用为 −(2^63−1)..2^63−1。每个 balance 为 −2^70..2^70。余额总和可以不为零。
- 每进程最多 5000 条命令，其中 solve 最多 48 条。每个 solve 最多 16 个临时锁定和 16 个区间查询。
- 每场景新进程。每进程 60 秒、峰值工作集 512 MiB。在线场景中每条回复限 5 秒。
- UTF-8 NDJSON。每行一个合法 JSON 对象，每读一条立即回复并 flush，不能等 EOF。stdout 只含回复，LF 行尾，stderr 为空，EOF 退出码 0。可以忽略空白输入行。
- 响应对象字段顺序、空白任意。字段集合、类型、值与数组顺序必须匹配。整数不得转成字符串、浮点或布尔。拒绝重复 JSON 字段。所有运算数学上精确，费用和中间量可能超过 64 位。

### 3. 命令

第一条且仅第一条是 init。

```json
{"op":"init","vertices":2,"balance":[3,-3],"edges":[{"id":9,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
```

init 固定顶点数、边 id 和端点。edges 初始顺序任意。其后可修改每条边的 lo、hi、cost 与各点 balance。余额和边参数的任意合法组合都允许，包括完全不可行的状态。

```json
{"op":"patch","edges":[[9,0,4,-1]],"balance":[[0,2],[1,-2]]}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- patch 的 edges 条目是 [id,lo,hi,cost]，完整替换该边的三个可变参数。balance 条目是 [顶点编号,新 balance]。每个列表中目标唯一，列表可以为空。没列出的参数保持当前值。整条命令作为一次更新。
- save 将所有可变参数复制到指定槽，覆盖旧值。load 恢复指定槽。槽号 0..31，load 保证槽已保存。后续更新、其他槽和再次 load 均不改变已保存快照。

init、patch、save、load 都回复恰好 {"ok":true}。

### 4. 查询

```json
{"op":"solve","pins":[[9,2]],"inspect":[3,9,3]}
```

- pins 是 [边 id,流量] 列表。id 必须存在，且每个 id 最多一次。锁定值为 0..2^63−1，可以超出边当前上下界。这种情况本次直接不可行。pins 内顺序任意。
- inspect 是边 id 列表，每项都存在，可重复。两个列表都可以为空。
- solve 不改变参数和快照，后续查询须独立解释各自的 pins。

不可行时仅返回：

```json
{"possible":false}
```

可行时返回：

```json
{"possible":true,"cost":6,"flow":[[3,1],[9,2]],"ranges":[[1,1],[2,2],[1,1]]}
```

上例使用初始参数，尚未执行 patch。cost 是最小总费用。flow 包含每条边的 [id,流量]，按**数字 id 递增**排列，表达前述规范最优解。ranges 与 inspect 逐项同序。每项 [最小流量,最大流量] 针对指定边单独计算，极值取遍**当前锁定条件下的所有最小费用流**。其他边可以为取得该极值而变化，含 id 更小的边。一条边的极值不要求和另一条边的极值同时实现。所有值均为精确整数。

在初始图中，不带 pins 求解并查询 [3,9] 时，规范流为 [[3,0],[9,3]]，两个区间分别为 [0,2] 与 [1,3]。锁定 id 9 为 0 导致不可行。锁定后应重新最小化费用，即使最小费用高于无锁时的最优值也可以。

负费用循环可以在所有 balance 为零时降低费用。自环也参与目标与字典序比较。即使任意两边的原始费用不同，它们仍可能处在同一个最优流变化中。例如两条不同路径的总费用相同。

<a id="spec-en"></a>

## 带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges

Maintain a directed network to compute the minimum cost flow with flow lower and upper bounds and temporary locks, and query the feasible range for each edge in the optimal flow.

### Local Self-Test

Implement `tide.py` in the current directory. The code provided with the problem handles input and output; the solving logic is left for implementation.

```sh
python -B -m unittest discover -s public_tests -v
```

This problem contains 16 public test scenarios. You can also refer to the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

### 1. Objects

Maintain a directed multigraph. Vertices are numbered from 0 to n-1. Each edge has a unique numeric id, fixed endpoints u and v, and variable lower bound lo, upper bound hi, and unit cost cost. Self-loops and multiple edges between the same endpoints are allowed. Each edge is assigned an integer flow f.

Each vertex has an integer balance. A feasible flow must simultaneously satisfy:

- Each edge satisfies lo ≤ f ≤ hi.
- For each vertex, the sum of flows on all outgoing edges minus the sum of flows on all incoming edges equals the balance. Self-loops are counted once on both sides, contributing zero net flow. A positive balance represents net outflow.
- If a query temporarily locks the flow of a certain edge, the locked value must also be satisfied.

The total cost is the sum of cost × f for all edges, including self-loops. Negative costs are allowed. If feasible, first minimize the total cost, then sort the flows in **ascending order of edge id**, and among all minimum-cost flows, select the one with the lexicographically smallest flow vector. Each lock is valid only for the current query.

### 2. Environment and Constraints

The benchmark environment is Windows / CPython 3.14.2. Write the solution in `tide.py`, using only the Python standard library. The program reads commands from standard input and writes responses to standard output. Except for importing standard libraries, the program does not read or write files, does not connect to the network, does not spawn subprocesses, and does not call external native code. General caching is allowed.

- $1 \le n \le 24$, $0 \le \text{number of edges} \le 96$. IDs are integers in the range $0..2^{32}-1$, distinct. Endpoint IDs are valid.
- $0 \le lo \le hi \le 2^{63}-1$. Costs are in the range $-(2^{63}-1)..2^{63}-1$. Each balance is in the range $-2^{70}..2^{70}$. The sum of balances may be non-zero.
- Each process handles at most 5000 commands, of which at most 48 are `solve`. Each `solve` handles at most 16 temporary locks and 16 interval queries.
- Each scenario starts a new process. Each process has a 60-second time limit and a peak working set of 512 MiB. In online scenarios, each reply is limited to 5 seconds.
- UTF-8 NDJSON. Each line is a valid JSON object. Reply immediately and flush after reading each line; do not wait for EOF. stdout contains only replies, with LF line endings, stderr is empty, and exit code is 0 on EOF. Blank input lines may be ignored.
- The order of fields in response objects and whitespace are arbitrary. The set of fields, types, values, and array order must match. Integers must not be converted to strings, floats, or booleans. Duplicate JSON fields are rejected. All operations are mathematically exact; costs and intermediate values may exceed 64 bits.

### 3. Commands

The first and only first command is `init`.

```json
{"op":"init","vertices":2,"balance":[3,-3],"edges":[{"id":9,"u":0,"v":1,"lo":0,"hi":4,"cost":2},{"id":3,"u":0,"v":1,"lo":0,"hi":2,"cost":2}]}
```

init sets the fixed number of vertices, edge IDs, and endpoints. The initial order of edges is arbitrary. Subsequently, the lo, hi, cost of each edge, and the balance of each node can be modified. Any valid combination of balances and edge parameters is allowed, including completely infeasible states.

```json
{"op":"patch","edges":[[9,0,4,-1]],"balance":[[0,2],[1,-2]]}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- The `edges` entry in `patch` is `[id, lo, hi, cost]`, which completely replaces the three variable parameters of that edge. The `balance` entry is `[vertex_id, new_balance]`. The target in each list is unique, and the list can be empty. Parameters not listed retain their current values. The entire command is treated as a single update.
- `save` copies all variable parameters to the specified slot, overwriting the old value. `load` restores the specified slot. Slot numbers range from 0 to 31, and `load` guarantees that the slot has been saved. Subsequent updates, other slots, and repeated `load` operations do not alter the saved snapshot.

`init`, `patch`, `save`, and `load` all return exactly `{"ok": true}`.

### 4. Queries

```json
{"op":"solve","pins":[[9,2]],"inspect":[3,9,3]}
```

- `pins` is a list of [edge id, flow]. The id must exist, and each id can appear at most once. The locked value is in the range 0..2^63−1 and may exceed the current upper/lower bounds of the edge. In such cases, this operation is directly infeasible. The order of items in `pins` is arbitrary.
- `inspect` is a list of edge ids, where each item exists and may be repeated. Both lists can be empty.
- `solve` does not modify parameters or snapshots; subsequent queries must independently interpret their respective `pins`.

When infeasible, only return:

```json
{"possible":false}
```

Return when feasible:

```json
{"possible":true,"cost":6,"flow":[[3,1],[9,2]],"ranges":[[1,1],[2,2],[1,1]]}
```

The previous example uses initial parameters and has not yet executed a patch. `cost` is the minimum total cost. `flow` contains the [id, flow] for each edge, sorted in **ascending order of numeric id**, representing the aforementioned canonical optimal solution. `ranges` and `inspect` are in the same order item by item. Each item [min_flow, max_flow] is calculated individually for the specified edge, with the extreme values taken over **all minimum cost flows under the current locked conditions**. Other edges, including those with smaller ids, may vary to achieve these extremes. The extreme value of one edge does not need to be realized simultaneously with that of another edge. All values are exact integers.

In the initial graph, solving without pins and querying [3,9] yields the canonical flow [[3,0],[9,3]], with the two intervals being [0,2] and [1,3], respectively. Locking id 9 to 0 results in infeasibility. After locking, the cost should be minimized again, even if the minimum cost is higher than the optimal value without locks.

Negative cost cycles can reduce the cost when all balances are zero. Self-loops also participate in objective and lexicographical comparisons. Even if the original costs of any two edges are different, they may still be part of the same optimal flow change. For example, the total costs of two different paths may be identical.
