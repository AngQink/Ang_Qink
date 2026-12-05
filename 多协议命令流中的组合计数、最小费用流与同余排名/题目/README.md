# 多协议命令流中的组合计数、最小费用流与同余排名

**Combinatorial Counting, Minimum-Cost Flow, and Congruence Ranking in a Multiplexed Stream**

## 作答与判分 / Submission and grading

1. 在 `workspace/hex.py` 中作答。 / Implement your answer in `workspace/hex.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.

## 公开小题 / Public subproblems

这道题有 7 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 7 public subproblems, each run independently under the common formats and constraints below.

### 1. 设置流量后执行其余四类查询 / Patch a flow network and query the other modules

处理以下 17 条命令并按原顺序给出恰好 17 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `cost`, `count`, `fixed`, `fixed_rotations`, `flow`, `infinite`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `ways`, `witness`, `words` 等字段。

Process the 17 commands below and return exactly 17 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `cost`, `count`, `fixed`, `fixed_rotations`, `flow`, `infinite`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `ways`, `witness`, `words` as applicable.

`tide_init` → `tide_save` → `tide_patch` → `tide_solve` → `ink_init` → `dyadic_init` → `dyadic_constant` → `euler_init` → `euler_cycle` → `dyadic_solve` → `mirror_init` → `euler_count` → `mirror_weight` → `ink_save` → `mirror_orbit` → `ink_parse` → `ink_parse`

[输入 / Input](workspace/samples/sample_00.ndjson)

### 2. 区别不同模块里的同号快照 / Keep identical snapshot IDs separate

处理以下 15 条命令并按原顺序给出恰好 15 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `cost`, `count`, `fixed`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` 等字段。

Process the 15 commands below and return exactly 15 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `cost`, `count`, `fixed`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` as applicable.

`mirror_init` → `dyadic_init` → `euler_init` → `mirror_edge` → `tide_init` → `tide_save` → `dyadic_constant` → `dyadic_save` → `mirror_save` → `tide_save` → `dyadic_solve` → `tide_solve` → `euler_save` → `euler_count` → `mirror_orbit`

[输入 / Input](workspace/samples/sample_01.ndjson)

### 3. 锁边不可行与其他协议成功共存 / Separate an infeasible pinned flow from other successes

处理以下 22 条命令并按原顺序给出恰好 22 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `count`, `fixed_rotations`, `infinite`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ways`, `witness`, `words` 等字段。

Process the 22 commands below and return exactly 22 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `count`, `fixed_rotations`, `infinite`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ways`, `witness`, `words` as applicable.

`ink_init` → `tide_init` → `tide_save` → `tide_load` → `dyadic_init` → `dyadic_linear` → `mirror_init` → `dyadic_quad` → `euler_init` → `ink_save` → `tide_patch` → `dyadic_solve` → `mirror_save` → `ink_enable` → `euler_save` → `tide_solve` → `mirror_edge` → `ink_weight` → `euler_save` → `ink_parse` → `euler_save` → `euler_count`

[输入 / Input](workspace/samples/sample_02.ndjson)

### 4. 空平衡网络的零成本 / Recognize a feasible zero-cost flow

处理以下 12 条命令并按原顺序给出恰好 12 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` 等字段。

Process the 12 commands below and return exactly 12 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` as applicable.

`dyadic_init` → `dyadic_linear` → `dyadic_save` → `euler_init` → `ink_init` → `euler_cycle` → `euler_save` → `dyadic_solve` → `euler_count` → `tide_init` → `ink_save` → `tide_solve`

[输入 / Input](workspace/samples/sample_03.ndjson)

### 5. 连续修改流网络后重新求解 / Reoptimize after consecutive flow patches

处理以下 17 条命令并按原顺序给出恰好 17 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` 等字段。

Process the 17 commands below and return exactly 17 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` as applicable.

`tide_init` → `mirror_init` → `dyadic_init` → `mirror_weight` → `dyadic_quad` → `tide_patch` → `tide_patch` → `tide_solve` → `ink_init` → `ink_enable` → `dyadic_solve` → `ink_weight` → `ink_parse` → `ink_parse` → `euler_init` → `euler_cycle` → `euler_count`

[输入 / Input](workspace/samples/sample_04.ndjson)

### 6. 负费用流与较大的同余解数 / Handle negative flow cost and a large solution count

处理以下 17 条命令并按原顺序给出恰好 17 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` 等字段。

Process the 17 commands below and return exactly 17 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `count`, `fixed_rotations`, `flow`, `length`, `necklaces`, `periods`, `possible`, `prefix_counts`, `ranges`, `witness`, `words` as applicable.

`euler_init` → `tide_init` → `dyadic_init` → `tide_save` → `tide_solve` → `ink_init` → `dyadic_constant` → `ink_parse` → `dyadic_quad` → `dyadic_solve` → `mirror_init` → `mirror_edge` → `euler_save` → `euler_count` → `ink_parse` → `ink_parse` → `ink_weight`

[输入 / Input](workspace/samples/sample_05.ndjson)

### 7. 给定前缀下的线性同余排名 / Rank linear congruences under a prefix

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`prism_init` → `prism_query`

[输入 / Input](workspace/samples/sample_06.ndjson)

[中文](#中文) · [English](#english)

## 中文

在文法、环形词、二次同余与最小费用流查询之外，加入有限整数取值范围内线性同余解的计数与排名。各行模数可以是合数。

| 命令前缀 | 子协议 |
| --- | --- |
| `euler_` | [固定边重数的环形词](#prescribed-edge-circular-words-zh) |
| `ink_` | [加权文法](#optimal-weighted-derivations-zh) |
| `mirror_` | [带权环形词](#constrained-circular-word-orbits-zh) |
| `dyadic_` | [二次同余](#dyadic-quadratic-congruences-zh) |
| `tide_` | [最小费用流](#constrained-min-cost-flow-zh) |
| `prism_` | [线性同余与排名](#finite-domain-congruence-ranking-zh) |

将前缀加到子协议的原命令名上，例如 `mirror_init`。字段和应答沿用子协议题面。每个子协议维护独立的状态与快照，命令可以任意交错。

每场景至多 5,000 条命令；各查询配额为 euler_count ≤ 32, ink_parse ≤ 32, mirror_orbit ≤ 32, dyadic_solve ≤ 64, tide_solve ≤ 48, prism_query ≤ 64。二次同余见证最多 8 次。子协议中的“第一条命令”指对应前缀下的第一条。以本页中的组合入口、总资源及各前缀命令配额为准。

输入输出采用 UTF-8 NDJSON。读入一条命令后立即输出一条 JSON 应答并刷新，标准输出只含应答且使用 LF 换行，标准错误为空，EOF 时退出状态为 0。实现限单文件和 Python 标准库，执行时只通过标准输入输出交互。

### 自测与判据

题包包含 7 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

公开用例 `sample_06` 覆盖线性同余子协议。

## English

Extend grammar, circular-word, quadratic congruence, and flow queries with counting and ranking of linear congruence solutions over finite integer domains.

| Command prefix | Subprotocol |
| --- | --- |
| `euler_` | [Circular words with prescribed edge multiplicities](#prescribed-edge-circular-words-en) |
| `ink_` | [Weighted grammar](#optimal-weighted-derivations-en) |
| `mirror_` | [Weighted circular words](#constrained-circular-word-orbits-en) |
| `dyadic_` | [Quadratic congruences](#dyadic-quadratic-congruences-en) |
| `tide_` | [Minimum-cost flow](#constrained-min-cost-flow-en) |
| `prism_` | [Linear congruences and ranking](#finite-domain-congruence-ranking-en) |

Prefix each subprotocol operation with its namespace, for example `mirror_init`. Request and response fields follow the linked specification. Subprotocols maintain separate state and snapshots, and commands may be interleaved arbitrarily.

Each scenario has at most 5,000 commands. The query limits are euler_count ≤ 32, ink_parse ≤ 32, mirror_orbit ≤ 32, dyadic_solve ≤ 64, tide_solve ≤ 48, prism_query ≤ 64. At most 8 quadratic-congruence queries may request witnesses. A subprotocol's first command is the first command with that prefix. Use the combined entry point and quotas on this page.

Use UTF-8 NDJSON. Emit and flush one JSON response immediately after each command. Standard output contains only responses with LF line endings. Leave standard error empty and exit with status 0 at EOF. Implement a single file using the Python standard library and communicate only via standard input and output.

### Self-testing and acceptance criteria

This package contains 7 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

Public case `sample_06` exercises the linear-congruence subprotocol.

<a id="constrained-circular-word-orbits-en"></a>

## 带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

Maintain color adjacency and weights, and count the number of valid cyclic words, rotation and color-swapping mirror equivalence classes, as well as exact periods and fixed words.

### 1. Objects

Color indices range from `0` to `C-1`. Given an undirected adjacency matrix `E` (self-loops allowed), color weights `w`, and a fixed involution `tau` on the colors.

- `tau[tau[a]] = a`; fixed points are allowed, as are swaps of two colors.
- `E[a][b] = E[b][a] = E[tau[a]][tau[b]]`.
- `w[a] = w[tau[a]]`.

A positionally labeled word of length `n >= 1` is an ordered tuple `x = (x[0],...,x[n-1])`. A valid word must satisfy both of the following conditions:

1. For all `i`, `E[x[i]][x[(i+1) mod n]] = true`, including adjacency between the last and first elements.
2. `sum(w[x[i]]) mod Q = residue`. This sums over the entire word of length `n`, not over a single periodic block.

Color choices at different positions constitute distinct positionally labeled words; colors of the same type are indistinguishable. For length 1, the color must have a self-loop; for length 2, the checks in both directions correspond to the same boolean adjacency condition and do not generate additional edge selection schemes.

### 2. Two Equivalence Relations and Exact Period

All index calculations are performed modulo `n`. Define:

```text
R_k(x)[i] = x[(i+k) mod n]
F_k(x)[i] = tau[x[(k-i) mod n]]
```

`F_k` replaces colors one by one while reversing positions; it is not a simple reversal. The above invariants guarantee that these transformations still map valid words to valid words.

- **necklace**: Only rotations are allowed, meaning two words are equal, or one is some `R_k` of the other.
- **bracelet**: Rotations and the above color-swapping mirrors are allowed, meaning one is some `R_k` or `F_k` of the other.
- The **exact period** of a word is the smallest positive integer `p` such that `R_p(x)=x`; `p` must divide `n`. Exact period considers only rotations and does not treat mirror symmetry as a period.

Lengths 1 and 2 also use the original definition, without changing the convention; different transformations may act identically on all words, but the equivalence class definitions remain unchanged.

### 3. Protocol and Resources

Input and output are UTF-8 NDJSON, with one object per line. Input is guaranteed to be valid. Each command immediately replies with one line and flushes; it cannot wait for EOF. stdout contains only protocol responses, using LF; stderr is empty; exit with code 0 on EOF. Blank input lines may be ignored.

The order of response fields and spacing are unrestricted; the set of fields, types, values, and array order must be exact. Integers cannot be replaced by floats, booleans, or strings. Duplicate JSON fields are rejected.

- The baseline environment is Windows / CPython 3.14.2. Write the solution in `mirror.py`, using only the Python standard library.
- `1 <= C <= 8`, `1 <= Q <= 8`, `0 <= w[a] < Q`.
- The counting modulus `2 <= mod <= 2^63-1`, **not guaranteed to be prime, nor guaranteed to be coprime with `n`**.
- For each query `1 <= n <= 2^63-1`, the number of its positive divisors is at most 32.
- Each process handles at most 5000 commands, of which at most 32 are `orbit` queries.
- Each process has a 60-second time limit and a peak working set of 512 MiB; each online response waits at most 5 seconds. Process timing includes startup and all computation/input-output.
- For each query, `rotations` and `mirrors` contain at most 32 items each. `k` is a JSON integer in `0..2^2048-1`; it may be repeated, unordered, or exceed `n`.

Except for standard library imports and this file, do not read other files, create persistent files, connect to the network, spawn subprocesses, use ctypes, or call external EXEs/DLLs. General caching is allowed.

### 4. init

The first and only first command:

```json
{"op":"init","colors":2,"inventory_mod":3,"mod":12,
 "mirror":[1,0],"weights":[1,1],
 "edges":[[true,true],[true,true]]}
```

`inventory_mod` is Q, `mod` is the counting modulus, and `mirror` is tau; all the aforementioned invariants hold. Response: `{"ok":true}`. Initialize by clearing all snapshots.

C, Q, mod, and tau are fixed within this process. Only adjacency and weights can be modified.

### 5. Updates and Snapshots

All the following commands respond with `{"ok":true}`.

#### edge

```json
{"op":"edge","u":0,"v":1,"value":false}
```

Set the following positions **simultaneously** to value, leaving other positions unchanged:

```text
(u,v), (v,u), (tau[u],tau[v]), (tau[v],tau[u])
```

The duplicate position is set only once. The value is a JSON boolean. u and v are valid color numbers. Self-loops are also handled according to the same rule.

#### weight

```json
{"op":"weight","color":0,"value":2}
```

Also set `w[color] = w[tau[color]] = value`; `0 <= value < Q`. The remaining weights remain unchanged.

#### save / load

```json
{"op":"save","slot":31}
{"op":"load","slot":31}
```

The slot ranges from 0 to 31. `save` copies and saves the **entire adjacency matrix and all weights**, overwriting the old snapshot in that slot. `load` restores them; it is guaranteed that the slot has been saved. Subsequent updates, other slots, and subsequent `load` operations do not alter the stored snapshot. Queries do not modify the state.

### 6. orbit

```json
{"op":"orbit","factors":[[2,1],[3,1]],"residue":0,
 "rotations":[0,1,6],"mirrors":[0,1,7]}
```

`factors` provides the complete prime factorization of $n$: each item `[p,e]` has $p$ as the actual prime, strictly increasing, and $e$ as a positive integer, with $n = \prod (p^e)$. When $n=1$, `factors` is an empty array. No integer factorization or input validation is required. `residue` is in the range 0..Q-1.

The response fields are exactly:

```text
{
  "length": n,
  "words": W,
  "necklaces": N,
  "bracelets": B,
  "periods": [
    {"period": d, "words": W_d, "necklaces": N_d, "bracelets": B_d},
    ...
  ],
  "fixed": {"rotations": [...], "mirrors": [...]}
}
```

- W: The number of valid position-labeled words, modulo mod.
- N: The number of equivalence classes of valid words under rotation, modulo mod.
- B: The number of equivalence classes of valid words under rotation and color-swapping reflection, modulo mod.
- periods: All positive divisors of n, strictly increasing. Rows are retained even if the count for that row is zero.
- Each row counts only words or equivalence classes with an exact period of exactly d among valid words of full length n. It does not count words whose exact period divides d, nor does it initiate a new query with length d and the original residue.
- fixed.rotations: Has the same length and order as the requested rotations. The j-th item is the number of valid position-labeled words satisfying `R_k(x)=x`, modulo mod, where k is the j-th item in the request.
- fixed.mirrors: Similarly, counts the number of valid position-labeled words satisfying `F_k(x)=x`, modulo mod.
- length and period are exact JSON integers; all counts are integers in the range 0..mod-1. If there are no valid words, all counts are zero, but the complete structure is still returned.

**Count equivalence classes in the sense of non-negative integers first, then take the modulo.** A result of zero after taking the modulo does not imply that no objects exist; one must not force division in the modular ring by altering integer counts that should be divisible.

### 7. Small Examples

1. C=2, Q=1, fully connected, tau=[0,1], n=3, mod=100: 8 words, 4 necklaces, 4 bracelets; for period 1, there are 2 words/2 classes/2 classes, and for period 3, there are 6 words/2 classes/2 classes.
2. Same as above but tau=[1,0]: 8 words, 4 necklaces, 2 bracelets. Each F_k has no fixed words; for period 1, there are 2 words/2 classes/1 class, and for period 3, there are 6 words/2 classes/1 class.
3. C=1, Q=4, w=[1], with self-loops, n=6: Only residue=2 has 1 valid word. Its exact period is 1, but the weight residue of the length-1 monochromatic word is 1; the row for d=1 in periods still belongs to the original query of length 6.
4. C=1 and no self-loops: There are no valid words of any positive length.

<a id="constrained-circular-word-orbits-zh"></a>

## 带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

维护颜色邻接与权重，统计合法环形词、旋转和换色镜像等价类，以及精确周期与不动词。

### 1. 对象

颜色编号为 `0..C-1`。给定无向允许邻接矩阵 `E`（允许自环），颜色权重 `w`，以及颜色上的固定对合 `tau`。

- `tau[tau[a]] = a`；允许不动点，允许交换两个颜色。
- `E[a][b] = E[b][a] = E[tau[a]][tau[b]]`。
- `w[a] = w[tau[a]]`。

长度 `n >= 1` 的带位置词是有序元组 `x = (x[0],...,x[n-1])`。合法词必须同时满足：

1. 对所有 `i`，`E[x[i]][x[(i+1) mod n]] = true`，包括首尾邻接。
2. `sum(w[x[i]]) mod Q = residue`。这是对完整长度n的词求和，不是对某个周期块求和。

不同位置上的颜色选择构成不同带位置词；同色不可再区分。长度1要求其颜色有自环；长度2的两个方向检查是同一布尔邻接条件，不另产生边选择方案。

### 2. 两种等价关系与精确周期

下标计算均取模n。定义：

```text
R_k(x)[i] = x[(i+k) mod n]
F_k(x)[i] = tau[x[(k-i) mod n]]
```

`F_k` 在反转位置的同时逐个替换颜色；不是普通反转。以上不变量保证这些变换仍将合法词映射到合法词。

- **necklace**：只允许旋转，即两个词相等，或一个是另一个的某个 `R_k`。
- **bracelet**：允许旋转与上述换色镜像，即一个是另一个的某个 `R_k` 或 `F_k`。
- 词的**精确周期**是使 `R_p(x)=x` 的最小正整数p；p一定整除n。精确周期只考察旋转，不把镜像不动性当成周期。

长度1、2也使用原定义，不更换约定；不同变换可能对所有词作用相同，但等价类定义保持不变。

### 3. 协议与资源

输入输出为UTF-8 NDJSON，每行一个对象。输入保证合法。每条命令立即回复一行并flush，不能等EOF。stdout只含协议响应，使用LF；stderr为空；EOF退出0。允许忽略空白输入行。

响应字段顺序、空格不限；字段集合、类型、值和数组顺序必须精确。整数不能用浮点数、布尔值、字符串替代。拒绝重复JSON字段。

- 基准环境为 Windows / CPython 3.14.2。将解法写在 `mirror.py` 中，仅使用 Python 标准库。
- `1 <= C <= 8`，`1 <= Q <= 8`，`0 <= w[a] < Q`。
- 计数模数 `2 <= mod <= 2^63-1`，**不保证为素数，也不保证与n互素**。
- 每次查询 `1 <= n <= 2^63-1`，其正因子数至多32。
- 每进程至多5000条命令，其中 `orbit` 至多32条。
- 每个进程60秒、峰值工作集512 MiB；在线每条响应至多等待5秒。进程计时包括启动和全部计算/输入输出。
- 每个查询的rotations、mirrors分别至多32项。k是 `0..2^2048-1` 的JSON整数；可重复、乱序、超出n。

除正常标准库导入及本文件外，不读取其他文件，不创建持久化文件，不联网，不启动子进程，不用ctypes或调用外部EXE/DLL。通用缓存允许。

### 4. init

第一条且仅第一条命令：

```json
{"op":"init","colors":2,"inventory_mod":3,"mod":12,
 "mirror":[1,0],"weights":[1,1],
 "edges":[[true,true],[true,true]]}
```

`inventory_mod`是Q，`mod`是计数模数，`mirror`是tau；上述不变量全部成立。响应 `{"ok":true}`。初始化清空所有快照。

C、Q、mod和tau在本进程固定。只有邻接与权重可以修改。

### 5. 更新、快照

以下命令都响应 `{"ok":true}`。

#### edge

```json
{"op":"edge","u":0,"v":1,"value":false}
```

将下列位置**同时**设为value，其余位置不变：

```text
(u,v), (v,u), (tau[u],tau[v]), (tau[v],tau[u])
```

重复位置只设置一次。value为JSON布尔。u、v是有效颜色编号。自环也按同一规则处理。

#### weight

```json
{"op":"weight","color":0,"value":2}
```

同时令 `w[color] = w[tau[color]] = value`；`0 <= value < Q`。其余权重不变。

#### save / load

```json
{"op":"save","slot":31}
{"op":"load","slot":31}
```

slot为0..31。save复制保存**整个邻接矩阵及所有权重**，覆盖该槽旧快照。load恢复它们；输入保证该槽已保存。后续更新、其他槽和后续load均不改变已存快照。查询不修改状态。

### 6. orbit

```json
{"op":"orbit","factors":[[2,1],[3,1]],"residue":0,
 "rotations":[0,1,6],"mirrors":[0,1,7]}
```

`factors`给出n的完整质因数分解：每项 `[p,e]`，p为实际素数，严格递增，e为正整数，`n = product(p**e)`。n=1时factors为空数组。无须做整数分解或验证输入合法性。residue是0..Q-1。

响应字段恰为：

```text
{
  "length": n,
  "words": W,
  "necklaces": N,
  "bracelets": B,
  "periods": [
    {"period": d, "words": W_d, "necklaces": N_d, "bracelets": B_d},
    ...
  ],
  "fixed": {"rotations": [...], "mirrors": [...]}
}
```

- W：当前合法带位置词数量，模mod。
- N：当前合法词按旋转划分的等价类数，模mod。
- B：当前合法词按旋转、换色镜像划分的等价类数，模mod。
- periods：包含n的**所有正因子**，严格递增，即使某行计数为零也保留。
- 每行只计**完整长度n的合法词中，精确周期恰为d**的词或等价类。不是精确周期整除d，也不是重新以长度d和原residue发起查询。
- fixed.rotations：与请求rotations同长同序，第j项为合法带位置词中满足 `R_k(x)=x` 的词数，模mod，其中k是请求的第j项。
- fixed.mirrors：同理，计满足 `F_k(x)=x` 的合法带位置词数，模mod。
- length、period是精确JSON整数；所有计数为0..mod-1的整数。无合法词时所有计数为零，仍返回完整结构。

**先在非负整数意义下计数等价类，再取模。** 取模后为零不代表不存在对象；不能将本应整除的整数计数改为在模环中强行做除法。

### 7. 小例子

1. C=2、Q=1、全邻接、tau=[0,1]、n=3、mod=100：8个词、4个necklace、4个bracelet；周期1有2个词/2类/2类，周期3有6个词/2类/2类。
2. 同上但tau=[1,0]：8个词、4个necklace、2个bracelet。每个F_k均无不动词；周期1有2个词/2类/1类，周期3有6个词/2类/1类。
3. C=1、Q=4、w=[1]、有自环、n=6：只有residue=2有1个合法词。它的精确周期为1，但长度1的单色词权重余数为1；periods中d=1行仍属于原长度6查询。
4. C=1且没有自环：任何正长度都没有合法词。

<a id="constrained-min-cost-flow-en"></a>

## 带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

Maintain a directed network to compute the minimum cost flow with flow lower and upper bounds and temporary locks, and query the feasible range for each edge in the optimal flow.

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

<a id="constrained-min-cost-flow-zh"></a>

## 带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

维护有向网络，求带流量上下界及临时锁定的最小费用流，并查询最优流中各边的可取区间。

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

<a id="dyadic-quadratic-congruences-en"></a>

## 模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

Maintain quadratic expressions modulo powers of 2, precisely counting under constraints on the lower bits of variables and finding canonical solutions.

### 1. Quadratic Form and Domain

With the number of variables $d$ and the number of bits $k$ fixed, all variables $x_i$ take integer values in the range $0..2^k-1$. Maintain the polynomial:

```text
F(x) = constant + sum(linear[i]*x_i)
       + sum(q[i][i]*x_i*x_i)
       + sum(q[i][j]*x_i*x_j, i<j)     (mod 2^k)
```

$q$ is an upper triangular coefficient matrix of size $d \times d$, with the lower triangular part guaranteed to be zero. Each cross-term is counted only once, without multiplying by 2. The diagonal terms are squared terms. The coefficients and constant can be negative, and all values are interpreted modulo $2^k$.

The query provides a target value, as well as lower-bit constraints $[r_i, a_i]$ for each variable:

```text
x_i mod 2^r_i = a_i
0 <= r_i <= k
0 <= a_i < 2^r_i
```

When $r_i=0$, $a_i$ can only be 0, indicating no locked position; when $r_i=k$, the variable is completely determined. The number of locked positions for each variable can differ. Find the number of distinct complete vectors that satisfy all lower-bit constraints and $F(x)=\text{target} \pmod{2^k}$.

The count is an **exact non-negative integer, not taken modulo**, and may far exceed 64 bits. Each complete vector is counted only once.

### 2. Order of Canonical Solutions

Construct a 0/1 sequence of length $d \times k$ for the vector $x$, in the order of "lower bits first, and within the same bit, smaller variable index first":

```text
bit0(x_0), bit0(x_1), ..., bit0(x_(d-1)),
bit1(x_0), bit1(x_1), ..., bit1(x_(d-1)),
...
bit(k-1)(x_0), ..., bit(k-1)(x_(d-1))
```

bit0 is the least significant bit. The canonical solution is the lexicographically smallest among all vectors satisfying the query, according to the sequence above with 0 < 1. Locked bits still appear in the sequence, but all candidates are identical on these bits.

This definition does not use the usual lexicographical order for integer vectors, nor does it compare all bits of x_0 before comparing x_1. The bit order is precisely defined by the loop order above.

### 3. Protocol, Environment, and Constraints

UTF-8 NDJSON, one valid JSON command per line; reply with one line and flush immediately after reading each command, without waiting for EOF. stdout contains only responses, with LF line endings, stderr is empty, and exit with code 0 on EOF. Blank input lines may be ignored.

Field order and whitespace are unrestricted; the response field set, exact types, values, and array order must match. Integers cannot be replaced by floats, strings, or booleans; duplicate JSON fields are not accepted.

- The benchmark environment is Windows / CPython 3.14.2. Write the solution in `veil.py`, using only the Python standard library.
- 1 <= d <= 16, 1 <= k <= 40, fixed per process.
- Initial coefficients and the value for quad/linear/constant updates are integers in the range -2^63..2^63-1; negative numbers and different representations differing by multiples of 2^k are allowed.
- Each process handles at most 5000 commands, of which at most 64 are solve commands, and at most 8 of those have witness=true (regardless of feasibility).
- Each process has a 60-second time limit and a peak working set of 512 MiB; each online response must be delivered within 5 seconds. Timing includes startup, computation, and I/O.

Except for this file and normal standard library imports, do not read other files, create persistent files, connect to the network, spawn subprocesses, use ctypes, or call external EXEs/DLLs. General caching is allowed.

### 4. init

The first and only first command:

```json
{"op":"init","variables":2,"bits":3,
 "q":[[1,1],[0,1]],"linear":[0,0],"constant":0}
```

variables are d, bits are k; q is a d×d upper triangular table, linear has length d. The lower triangular elements are 0. Initialize and clear the snapshot. Responds with `{"ok":true}`.

In this example, F(x)=x_0^2+x_0*x_1+x_1^2 (mod 8).

### 5. Modification and Snapshots

The following commands all respond with `{"ok":true}`:

```json
{"op":"quad","i":0,"j":1,"value":-3}
{"op":"linear","i":1,"value":7}
{"op":"constant","value":-1}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- quad: Set `q[i][j]` to `value`, ensuring `0 <= i <= j < d`. If `i == j`, modify the squared term; if `i < j`, modify a cross term.
- linear: Set `linear[i]` to `value`.
- constant: Modify the constant term.
- save: Copy and save all `q`, `linear`, and `constant` values, overwriting the old snapshot in the slot.
- load: Restore the snapshot. The slot ranges from 0 to 31 and must have been saved previously. Subsequent modifications, operations on other slots, or further loads do not alter the saved snapshot.

Queries and caching do not modify the polynomial or the snapshot. `d` and `k` remain unchanged. Coefficients are used in calculations modulo $2^k$; updates differing by multiples of $2^k$ have the same mathematical semantics.

### 6. solve

```json
{"op":"solve","target":1,"locks":[[0,0],[2,1]],"witness":true}
```

The target is an integer in the range $0 \dots 2^k-1$. The `locks` array has a length of exactly $d$, and the meaning of each item $[r_i, a_i]$ is described in Section 1; `witness` is a JSON boolean indicating whether a canonical solution is requested.

The response fields are exactly:

```text
{"possible":P,"count":N,"witness":null or {"values":[...],"sha256":H}}
```

- `possible` is a JSON boolean, equivalent to an exact `count > 0`.
- `count` is the exact number of complete solution vectors, a JSON integer; it is 0 if infeasible.
- When infeasible, `witness` is `null`.
- When feasible and `witness=false` is requested, `witness` is still returned as `null`; this does not indicate infeasibility.
- When feasible and `witness=true` is requested, the `values` and hash of the canonical solution from Section 2 are returned. The `values` array has length `d`, ordered by variable index, with each item being an integer in the range `0..2^k-1`. This is not a bit sequence, nor is it a transformed coordinate.

Even if there are many locked positions, counting must be based on **distinct original complete vectors**; different parameter representations of the same vector must not be counted multiple times.

### 7. Witness Hash

Compute the SHA256 hash of the following byte string, outputting 64 lowercase hexadecimal characters:

```text
b"DYAD1"                             # 5 ASCII bytes, no NUL or newline
+ bytes([d,k])                       # one byte each: variable count, then bit width
+ concat(x_i.to_bytes((k+7)//8,"little") for i=0..d-1)
```

Each variable uses the same fixed width of ceil(k/8) bytes, unsigned little-endian; when not a whole number of bytes, the unused high bits of the most significant byte are 0. Polynomials, lock information, count, delimiters, or decimal strings are not encoded.

### 8. Semantic Examples

1. d=1, k=4, F(x)=x^2, target=9, unlocked: solutions are 3, 5, 11, 13, count=4. Comparing from the least significant bit, the canonical solution is 5.
2. d=2, k=2, F=x_0+2*x_1, target=2, unlocked: count=4, canonical solution [2,0]. When comparing bit planes, bit 0 of x_1 comes before bit 1 of x_0.
3. d=2, k=3, F=x_0*x_1, target=0, unlocked: count=20, canonical solution [0,0].
4. d=2, k=3, F=x_0^2+x_0*x_1+x_1^2: target=2 has no solutions; target=1 has 12 solutions; target=0 has 4 solutions.
5. d=1, k=4, F=x^2+x: target=2 has 2 solutions, target=3 has no solutions.
6. For the zero polynomial with target=0, count=2^(sum(k-r_i)), and the canonical solution consists of the given a_i values, with all other bits set to 0.

<a id="dyadic-quadratic-congruences-zh"></a>

## 模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

维护模 2 的幂的二次式，在变量低位受限时精确计数并寻找规范解。

### 1. 二次式与定义域

固定变量个数d和位数k，所有变量x_i取0..2^k-1的整数。维护多项式：

```text
F(x) = constant + sum(linear[i]*x_i)
       + sum(q[i][i]*x_i*x_i)
       + sum(q[i][j]*x_i*x_j, i<j)     (mod 2^k)
```

q是d×d**上三角系数表**，下三角保证为0。每个交叉项只算一次，不再乘2。对角项是平方项。系数和constant可以为负，全部按模2^k解释。

查询给出target，以及每个变量的低位约束[r_i,a_i]：

```text
x_i mod 2^r_i = a_i
0 <= r_i <= k
0 <= a_i < 2^r_i
```

r_i=0时a_i只能为0，表示没有锁定位；r_i=k时变量完全确定。各变量锁定位数可以不同。求满足所有低位约束、且F(x)=target (mod 2^k)的不同完整向量个数。

计数是**精确非负整数，不取模**，可能远超64位。每个完整向量只算一次。

### 2. 规范解的顺序

对向量x构造长度d*k的0/1序列，按“低位先、同一位内变量编号先”的顺序：

```text
bit0(x_0), bit0(x_1), ..., bit0(x_(d-1)),
bit1(x_0), bit1(x_1), ..., bit1(x_(d-1)),
...
bit(k-1)(x_0), ..., bit(k-1)(x_(d-1))
```

bit0是最低有效位。规范解是所有满足查询的向量中，上述序列按0<1取字典序最小者。锁定的位仍出现在序列里，但所有候选在这些位上相同。

这一定义不是按整数向量作通常的字典序，也不是先比较x_0的所有位再比较x_1。位序由上面的循环次序精确定义。

### 3. 协议、环境和限制

UTF-8 NDJSON，每行一条合法JSON命令；每读一条立即回复一行并flush，不等EOF。stdout仅含响应，LF行尾，stderr为空，EOF退出0。允许忽略空白输入行。

字段顺序和空格不限；响应字段集合、精确类型、值与数组顺序必须匹配。整数不能由浮点数、字符串、布尔代替，不接受重复JSON字段。

- 基准环境为 Windows / CPython 3.14.2。将解法写在 `veil.py` 中，仅使用 Python 标准库。
- 1<=d<=16，1<=k<=40，在进程中固定。
- 初始系数及quad/linear/constant更新的value为-2^63..2^63-1整数，允许负数及相差2^k倍数的不同表示。
- 每进程最多5000条命令，其中solve最多64条，且witness=true的solve最多8条（无论是否可行）。
- 每进程60秒、峰值工作集512 MiB；每条在线响应最多5秒。计时包括启动、计算、输入输出。

除本文件及正常标准库导入外，不读取其他文件、不创建持久化文件、不联网、不启动子进程、不用ctypes或调用外部EXE/DLL。允许通用缓存。

### 4. init

第一条且仅第一条命令：

```json
{"op":"init","variables":2,"bits":3,
 "q":[[1,1],[0,1]],"linear":[0,0],"constant":0}
```

variables为d，bits为k；q为d×d上三角表，linear长度d。下三角元素为0。初始化清空快照。响应 `{"ok":true}`。

本例F(x)=x_0^2+x_0*x_1+x_1^2 (mod 8)。

### 5. 修改与快照

以下命令均响应 `{"ok":true}`：

```json
{"op":"quad","i":0,"j":1,"value":-3}
{"op":"linear","i":1,"value":7}
{"op":"constant","value":-1}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- quad：将q[i][j]设为value，保证0<=i<=j<d。i=j改平方项；i<j改一个交叉项。
- linear：将linear[i]设为value。
- constant：修改常数项。
- save：复制保存全部q、linear、constant，覆盖slot旧快照。
- load：恢复该快照。slot为0..31，保证已保存。之后的修改、其他槽及再次load不改变已保存快照。

查询和缓存不改变多项式或快照。d、k不变。系数仅按模2^k参与计算，相差2^k倍数的更新具有相同数学语义。

### 6. solve

```json
{"op":"solve","target":1,"locks":[[0,0],[2,1]],"witness":true}
```

target为0..2^k-1整数。locks长度恰为d，每项[r_i,a_i]的含义见第1节；witness是JSON布尔，表示是否请求规范解。

响应字段恰为：

```text
{"possible":P,"count":N,"witness":null or {"values":[...],"sha256":H}}
```

- possible为JSON布尔，等价于精确count>0。
- count是完整解向量的精确数量，JSON整数；不可行时为0。
- 不可行时witness=null。
- 可行且请求witness=false时，仍返回witness=null；这不表示不可行。
- 可行且请求witness=true时，返回第2节规范解的values和哈希。values长度d，按变量编号排列，每项是0..2^k-1整数。不是返回位序列，也不是某个变换后的坐标。

即使锁定位很多，也必须按**不同原始完整向量**计数，不能重复计入相同向量的其他参数表示。

### 7. 见证哈希

对以下字节串取SHA256，输出64个小写十六进制字符：

```text
b"DYAD1"                             # 5 ASCII bytes, no NUL or newline
+ bytes([d,k])                       # one byte each: variable count, then bit width
+ concat(x_i.to_bytes((k+7)//8,"little") for i=0..d-1)
```

每个变量使用相同的固定宽度ceil(k/8)字节，无符号小端；不足整字节时最高字节的无用高位为0。不编码多项式、锁定信息、count、分隔符或十进制字符串。

### 8. 语义例子

1. d=1,k=4,F(x)=x^2,target=9，无锁：解为3、5、11、13，count=4。最低位先比较，规范解是5。
2. d=2,k=2,F=x_0+2*x_1,target=2，无锁：count=4，规范解[2,0]。按位平面比较时，x_1的bit0先于x_0的bit1。
3. d=2,k=3,F=x_0*x_1,target=0，无锁：count=20，规范解[0,0]。
4. d=2,k=3,F=x_0^2+x_0*x_1+x_1^2：target=2无解；target=1有12个解；target=0有4个解。
5. d=1,k=4,F=x^2+x：target=2有2个解，target=3无解。
6. 零多项式、target=0时，count=2^(sum(k-r_i))，规范解就是各个给定a_i，其他位都取0。

<a id="finite-domain-congruence-ranking-en"></a>

## 有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

Maintain linear congruence constraints with multiple moduli. Count solutions exactly and compute lexicographic ranks and unrankings.

### 1. Mathematical Objects

A fixed integer $M$. Maintain $n$ variables, each with its own domain:

```text
0 <= x[i] < domains[i]
```

Each `domains[i]` divides `M`. Maintain at most 32 linear congruence rows. Each row has a unique numeric `id`, a fixed modulus `m`, a coefficient `a`, a right-hand side `rhs`, and an enabled status. `m` divides `M` and can be 1. An enabled row requires:

```text
sum(a[i] * x[i]) == rhs (mod m)
```

Coefficients and right-hand sides can both be negative. For all rows, including disabled and updated rows, the input guarantees that **m divides a[i] × domains[i]**. Therefore, adding a variable's value by its own period preserves each constraint. Domains are not necessarily prime powers, and row moduli may differ from one another.

### 2. Execution and Constraints

The benchmark environment is Windows / CPython 3.14.2. Write the solution in `prism.py`, using only the Python standard library. The program reads commands from standard input and writes responses to standard output. Except for importing standard library modules, the program does not read or write files, does not connect to the network, does not spawn subprocesses, and does not call external native code. General caching is allowed.

- 1 ≤ n ≤ 32, 0 ≤ number of rows ≤ 32.
- 2 ≤ M ≤ 2^63−1. M is provided via complete prime factorization `mod_factors`, where each entry is `[p,e]`, p is a prime, strictly increasing, and e is a positive integer.
- 1 ≤ domains[i] ≤ M, 1 ≤ m ≤ M, id is an integer in 0..2^32−1.
- a[i] and rhs are integers in the range −2^63..2^63−1. Counting and intermediate calculations use exact integers, which may far exceed 64 bits.
- Each process handles at most 5000 commands, of which at most 64 are `query` commands. Each `query` involves at most 12 `at` operations and 12 `probes`.
- A new process runs for each scenario. Each process has a 60-second time limit and a peak working set of 512 MiB. In online scenarios, each response is limited to 5 seconds.
- UTF-8 NDJSON, with one valid JSON object per line. Respond immediately and flush after reading each line; do not wait for EOF. stdout contains only responses, with LF line endings, stderr is empty, and exit code is 0 on EOF. Blank input lines may be ignored.
- Field order and whitespace within objects are unrestricted. The set of fields, types, values, and array order must match. Integers must not be replaced by booleans, floats, or strings. Duplicate JSON fields are rejected.

### 3. Initialization, Update, and Snapshot

The first and only first command is:

```json
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
```

n is equal to the length of domains. All a have n items. init fixes M, the domains of each variable, the row id and row modulus, and clears the snapshot.

```json
{"op":"row","id":7,"a":[-5,3],"rhs":8}
{"op":"rhs","id":7,"rhs":-4}
{"op":"enable","id":7,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- `row` atomically replaces all coefficients and the RHS of that row, preserving the enabled status.
- `rhs` replaces only the right-hand side of that row. `enable` replaces only the enabled status. Disabled rows can be updated.
- `save` saves the coefficients, RHS, and enabled status of all rows, overwriting the existing slot. `load` restores the specified saved value. Slot numbers range from 0 to 31; `load` guarantees that the slot has been saved. Subsequent updates, operations on other slots, or another `load` will not alter the stored snapshot.
- `init`, `row`, `rhs`, `enable`, `save`, and `load` all return exactly `{"ok":true}`.

### 4. Queries

```json
{"op":"query","prefix":[2],"at":[0,1,2,0],"probes":[[1,3],[2,1],[5,0],[2,2]]}
```

First, take all **complete vectors** that satisfy the currently enabled rows and whose prefix is exactly `prefix`. The prefix length ranges from 0 to n, with each value within the domain at that position. An empty prefix imposes no restriction. Sort the resulting vectors in lexicographical ascending order by **variable order** and then by **integer magnitude**.

- `count` is the exact size of this solution set.
- `at` corresponds to the order of the requested `at` values. Each item is a zero-based index corresponding to a complete vector. Out-of-bounds indices are `null`. Requested indices are integers in the range 0..2^2048−1, which may be repeated or unordered.
- `probes` corresponds to the order of the requested `probes`. Each input vector has length n, with all values within their respective domains, and **may or may not satisfy the prefix or equations**. `before` is the number of elements strictly less than the vector in the selected solution set. `member` indicates whether the vector is in the selected solution set. Equal elements are not counted in `before`.
- `at` and `probes` may be empty. If infeasible, `count` is 0, all `at` items are `null`, and all `probes` items are `{"before":0,"member":false}`. All fields must still be returned.
- The query does not modify any rows or snapshots.

Using the initial parameters above, the solution set for the empty prefix is sequentially [2,0], [2,2], [5,1], [5,3]. The query above should reply:

```json
{"count":2,"at":[[2,0],[2,2],null,[2,0]],"probes":[{"before":0,"member":false},{"before":1,"member":false},{"before":2,"member":false},{"before":1,"member":true}]}
```

The definition remains consistent even when the moduli share common factors, the constraint rows are linearly dependent, or certain variable domains have size 1. When there are no constraints and the prefix is empty, count equals the product of the sizes of all domains.

<a id="finite-domain-congruence-ranking-zh"></a>

## 有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

维护多个模数的线性同余约束，精确统计解的数量，并按字典序反查和排名。

### 1. 数学对象

固定整数 M。维护 n 个变量，每个变量有自己的定义域：

```text
0 <= x[i] < domains[i]
```

每个 domains[i] 都整除 M。维护至多 32 条线性同余行。每条行有唯一数字 id、固定模数 m、系数 a、右端 rhs 和启用状态。m 整除 M，可以为 1。启用行要求：

```text
sum(a[i] * x[i]) == rhs (mod m)
```

系数和右端都可以为负。对所有行、包括禁用行和更新后的行，输入保证 **m 整除 a[i] × domains[i]**。因此把变量值加上它自己的周期会保持每个约束。域不一定是素数幂，行模数可以彼此不同。

### 2. 运行与限制

基准环境为 Windows / CPython 3.14.2。将解法写在 `prism.py` 中，仅使用 Python 标准库。程序从标准输入读取命令，向标准输出写入回复。除导入标准库外，程序不读写文件、不联网、不启动子进程，也不调用外部本机代码。允许使用通用缓存。

- 1 ≤ n ≤ 32，0 ≤ 行数 ≤ 32。
- 2 ≤ M ≤ 2^63−1。M 由完整质因数分解 mod_factors 提供，每项 [p,e]，p 是质数、严格递增，e 为正整数。
- 1 ≤ domains[i] ≤ M，1 ≤ m ≤ M，id 为 0..2^32−1 整数。
- a[i]、rhs 均为 −2^63..2^63−1 的整数。计数及中间计算使用精确整数，可能远超 64 位。
- 每进程最多 5000 条命令，其中 query 最多 64 条。每个 query 最多 12 个 at、12 个 probes。
- 新进程运行每个场景。每进程 60 秒、峰值工作集 512 MiB。在线场景每条回复限 5 秒。
- UTF-8 NDJSON，每行一个合法 JSON 对象。每读一条立即回复并 flush，不能等 EOF。stdout 只含回复，LF 行尾，stderr 为空，EOF 退出 0。可忽略空白输入行。
- 对象字段顺序、空格不限。字段集合、类型、值和数组顺序须匹配。整数不能用布尔、浮点或字符串代替。拒绝重复 JSON 字段。

### 3. 初始化、更新和快照

第一条且仅第一条为：

```json
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
```

n 等于 domains 的长度。所有 a 都有 n 项。init 固定 M、各变量的域、行 id 与行模数，并清空快照。

```json
{"op":"row","id":7,"a":[-5,3],"rhs":8}
{"op":"rhs","id":7,"rhs":-4}
{"op":"enable","id":7,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- row 原子替换该行所有系数与 rhs，保留启用状态。
- rhs 只替换该行右端。enable 只替换启用状态。禁用行可以更新。
- save 保存所有行的系数、rhs、启用状态，覆盖已有槽。load 恢复指定保存值。槽号 0..31，load 保证槽已保存。后续更新、其他槽或再次 load 均不改变已存快照。
- init、row、rhs、enable、save、load 均返回恰好 {"ok":true}。

### 4. 查询

```json
{"op":"query","prefix":[2],"at":[0,1,2,0],"probes":[[1,3],[2,1],[5,0],[2,2]]}
```

先取所有满足当前启用行且开头恰好是 prefix 的**完整向量**。prefix 长度从 0 到 n，每个值都在该位置的域内。空前缀表示不限制。将所得向量按**变量顺序、整数大小**作字典序升序排列。

- count 是此解集精确大小。
- at 与请求 at 同序。每项是从 0 开始的索引，对应一个完整向量。越界为 null。请求索引为 0..2^2048−1 的整数，可重复或乱序。
- probes 与请求 probes 同序。每个输入向量长 n，所有值在各自域内，**允许不满足 prefix 或方程**。before 是所选解集中严格小于该向量的元素数。member 表示该向量是否在所选解集中。相等的元素不计入 before。
- at 和 probes 可为空。不可行时 count 为 0，所有 at 项为 null，所有 probes 项为 {"before":0,"member":false}。仍须返回全部字段。
- query 不修改任何行或快照。

用上面的初始参数，空前缀解集依次是 [2,0]、[2,2]、[5,1]、[5,3]。上面的查询应回复：

```json
{"count":2,"at":[[2,0],[2,2],null,[2,0]],"probes":[{"before":0,"member":false},{"before":1,"member":false},{"before":2,"member":false},{"before":1,"member":true}]}
```

即使模数互有公因子、约束行线性相关或某些变量域为 1，定义都保持一致。空约束且空前缀时 count 为所有域大小的乘积。

<a id="optimal-weighted-derivations-en"></a>

## 动态加权文法的最优推导 / Optimal Derivations in a Dynamic Weighted Grammar

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

### 1. Derivation trees and optimality

Maintain a context-free grammar with nonnegative integer costs. Nonterminals are numbered 0 through N-1. Terminals are the single characters a, b, c, and d. Every production has a unique unsigned 32-bit integer ID. Identical productions with different IDs are different choices.

A derivation tree uses one production per node, labeled with its ID. The children follow the order of nonterminals on the right-hand side. Terminal and empty-string productions are leaves. The yield is the string of terminal characters read left to right. The exact cost is the sum of all node costs and can exceed 64 bits.

For the requested word and start nonterminal:

1. Report infeasibility if no finite derivation tree yields the word.
2. Otherwise find the minimum cost W and count all trees of cost W.
3. Report an infinite number of optimal trees separately, without applying a modulus to infinity.
4. For the canonical witness, first minimize node count among the minimum-cost trees, then minimize the preorder sequence of production IDs lexicographically.

All minimum-cost trees contribute to the overall count, regardless of size. Different expansion schedules of the same tree do not add choices. The left and right subtrees are selected independently. Preorder visits the root, left subtree, then right subtree, comparing IDs as integers, so 9 precedes 10. There is a finite canonical witness even if infinitely many trees attain minimum cost.

### 2. Protocol and bounds

Use UTF-8 NDJSON, one JSON object per line. All inputs are valid. Emit and flush a response immediately for each command. Standard output contains only responses with LF line endings. Leave stderr empty and exit with status 0 at EOF. Field order and whitespace may vary. All fields, types, and values must match. Floats, strings, and Booleans are not JSON integers for this protocol.

- `1 <= N <= 64`. There are at most 256 productions in total, at most 64 with two nonterminals on the right. Both bounds include disabled productions.
- IDs are distinct integers from 0 through 2^32-1, independent of array order.
- Costs are integers from 0 through 2^63-1. Structure, IDs, and the modulus are fixed. Costs and enabled flags can change.
- A query word contains only a, b, c, and d, with length 0 through 24. Use `""` for the empty string.
- 5000 commands per process at most. At most 32 parse commands.
- Snapshot slots range from 0 through 31. A loaded slot is guaranteed to have been saved.
- Each `parse` request contains at most 32 entries in `at`, all JSON integers from 0 through 2^2048-1. Duplicates, out-of-order indices, and indices past the witness end are valid.
- `2 <= mod <= 2^63-1`, including composite moduli.
- Each scenario has a 60-second limit and a 512 MiB peak working-set limit. Each interactive response is due within 5 seconds. Timing includes interpreter startup, JSON I/O, and computation.

The environment is Windows with CPython 3.14.2. Implement one file, `ink.py`, using the Python standard library. Apart from importing that library and reading its own file, the program cannot read files, write persistent files, access the network, launch subprocesses, or use `ctypes` or system DLLs. General-purpose caching and any internal representation are allowed.

### 3. init

Initialization is the first command and occurs exactly once.

```json
{"op":"init","nonterminals":1,"mod":6,"rules":[
 {"id":0,"lhs":0,"rhs":[0],"cost":0,"enabled":true},
 {"id":7,"lhs":0,"rhs":["a"],"cost":3,"enabled":true}
]}
```

The right-hand side has one of these four forms:

| rhs | Meaning |
| --- | --- |
| `[]` | lhs derives the empty string |
| `["a"]`, or b, c, or d | lhs derives a terminal character. The production is a leaf. |
| `[B]`, integer B | lhs derives one nonterminal |
| `[B,C]`, integers B and C | lhs derives two ordered nonterminals |

All nonterminal indices are valid. `enabled` is a JSON Boolean. Disabled productions cannot appear in any tree. Initialization clears the snapshots and replies `{"ok":true}`.

### 4. Updates and snapshots

Each command below replies `{"ok":true}`.

| Command | Meaning |
| --- | --- |
| `{"op":"weight","id":r,"cost":w}` | Set the production cost, retaining the new value even for a disabled production. |
| `{"op":"enable","id":r,"value":true}` | Set the production's enabled state. |
| `{"op":"save","slot":s}` | Save all costs and enabled states, overwriting the slot. |
| `{"op":"load","slot":s}` | Restore the snapshot. Subsequent changes do not modify the snapshot. |

Structure, modulus, and nonterminal count are unchanged. Queries do not change the grammar or the snapshots.

### 5. parse

```json
{"op":"parse","start":0,"word":"a","at":[0,1,100]}
```

`start` is a valid nonterminal. If it cannot derive `word`, the only response is `{"possible":false}`. Otherwise the response is exactly:

```text
{"possible":true,
 "cost":W,
 "infinite":I,
 "ways":K,
 "witness":{"nodes":M,"sha256":H,"at":[...]}}
```

- W is the minimum cost, an exact JSON integer.
- I is a JSON Boolean indicating infinitely many optimal trees.
- If I is true, K is null. Otherwise, K is the number of optimal trees reduced to its nonnegative residue modulo `mod`. A finite K=0 is consistent with feasibility.
- M is the exact number of nodes of the canonical witness. A terminal or empty-string production counts as 1 node.
- H is the witness SHA-256 digest defined below, as 64 lowercase hexadecimal characters.
- `witness.at` follows the length and order of the request's `at`. An entry at index `at[j]` gives the production ID at that position in the witness preorder. Indices start at 0, with the root at 0. An index at least M yields null.

The witness may be extremely large. Its whole tree and preorder need not be expanded. Identical subtrees can share storage, with separate occurrences still counted in M and in preorder positions.

### 6. Witness hash

Encode each tree node as:

```text
b"DERIVE1"
+ id.to_bytes(4, 'little', signed=False)
+ bytes([arity])
+ the children's 32-byte raw SHA-256 digests in left-to-right order
```

Compute the SHA-256 digest of these bytes. Render the root digest in lowercase hexadecimal. The `DERIVE1` tag is 7 ASCII bytes without a NUL or newline. Arity counts nonterminal children. It is 0 for an empty-string or terminal production, 1 for one nonterminal, and 2 for two. Append the 32 raw bytes of each child digest, not the 64 hexadecimal characters. Cost, enabled state, positions, lhs, and terminal literals are not encoded. The production ID is fixed and unique.

### 7. Examples

- Rule `S -> S` costs 0, and `S -> "a"` costs 3. For word `"a"`, the minimum cost is 3. Infinitely many trees are optimal, while the witness uses only the terminal production and has M=1.
- Change the loop cost to 1. The minimum stays 3, but only 1 tree is optimal.
- Two productions `S -> "a"` with different IDs both cost 0. There are 2 optimal trees. With mod=2, ways=0. The canonical witness uses the smaller ID.
- Let `S -> A A` and `A -> ε` both cost 0. The empty-word witness has 3 nodes, not 0. If A has two distinct empty-string productions, there are 2*2=4 optimal trees.
- A cycle elsewhere in the grammar has no effect on infinity unless it can participate in a minimum-cost derivation of the requested word.
- Infinitely many minimum-cost trees can coexist with a finite canonical witness whose node count is very large.

<a id="optimal-weighted-derivations-zh"></a>

## 动态加权文法的最优推导 / Optimal Derivations in a Dynamic Weighted Grammar

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

### 1. 对象与最优性

维护一个带非负整数成本的上下文无关文法。非终结符编号0..N-1，终结符为单字符a、b、c、d。
每条生产式有唯一的32位无符号整数id；内容相同但id不同的生产式是不同选择。

一棵推导树的每个节点使用一条生产式，节点标签为其id，子树按生产式右侧非终结符的左右顺序排列。
终结符生产式和空串生产式均为叶节点。树的产出为从左到右的终结符字符串。
树的成本为所有生产式节点的cost之和，使用精确整数；总和可以超过64位。

查询某个起始非终结符对给定word的推导：

1. 不存在有限推导树时，不可行。
2. 存在时求最小成本W，并计算**所有成本恰为W的推导树**数量。
3. 最优推导树可能有无穷多棵；无穷时单独标记，不对无穷取模。
4. 另从这些最小成本树中，先选择**节点总数最少**的，再按**生产式id的先序遍历序列**取字典序最小的一棵，称为规范见证。

计数计算所有最小成本树，不只计算最少节点的树。不同的展开执行先后顺序不另算方案；左右子树的选择独立。
先序序列先访问根，再访问左子树、右子树；id按整数比较，9小于10，不是按十进制字符串比较。
无穷最优树仍有定义良好的有限规范见证：节点数先于字典序比较。

### 2. 协议、规模与资源

输入输出为UTF-8 NDJSON，每行一个JSON对象；输入保证合法。
每读一条命令，立即输出并flush一条响应，不等待EOF。stdout仅输出协议响应，LF行尾；stderr为空，EOF退出0。
响应字段顺序和空格不限，字段集合、类型和值必须准确。整数不接受浮点数、字符串或布尔代替。

- `1 <= N <= 64`；生产式最多256条，其中双非终结符生产式最多64条；这两个数量包括禁用的生产式。
- 每条id为0..2^32-1的整数，各id唯一；数组顺序没有额外意义。
- 每条cost为0..2^63-1的整数。文法结构、id和计数模数在进程中固定，只能更新cost和启用状态。
- 查询word只含abcd，长度0..24；空串用""。
- 每进程最多5000条命令，其中parse最多32条。
- 快照slot为0..31，load引用保证已保存。
- 每个parse的at最多32项，每项为0..2^2048-1的JSON整数；重复、乱序和超出见证长度都合法。
- 模数 `2 <= mod <= 2^63-1`，可以为合数。
- 每场景60秒、峰值工作集512 MiB；在线交互每条最多等待5秒。
- 进程计时包含解释器启动、JSON 输入输出与计算。

测试环境为 Windows 与 CPython 3.14.2。实现须集中在 `ink.py`，只使用 Python 标准库。除正常导入标准库和读取本程序外，不得读取其他文件、创建持久化文件、联网、启动子进程、使用 `ctypes` 或加载系统 DLL。
可以缓存通用计算结果。程序须正确处理所有满足约束的输入，算法和内部表示不限。

### 3. init

第一条且仅第一条命令：

```json
{"op":"init","nonterminals":1,"mod":6,"rules":[
 {"id":0,"lhs":0,"rhs":[0],"cost":0,"enabled":true},
 {"id":7,"lhs":0,"rhs":["a"],"cost":3,"enabled":true}
]}
```

rhs只会是以下四种之一：

| rhs | 生产式 |
|---|---|
| `[]` | lhs产生空串 |
| `["a"]`（或b/c/d） | lhs产生一个终结符；该规则为叶节点 |
| `[B]`，B为整数 | lhs产生一个非终结符 |
| `[B,C]`，B/C为整数 | lhs产生两个有序非终结符 |

lhs和所有非终结符下标有效。enabled为JSON布尔值。禁用的生产式不能用于任何树。
init清空快照，响应 `{"ok":true}`。

### 4. 更新与快照

以下命令响应 `{"ok":true}`：

| 命令 | 含义 |
|---|---|
| `{"op":"weight","id":r,"cost":w}` | 更新该规则成本；禁用时也更新并保留新成本 |
| `{"op":"enable","id":r,"value":true}` | 设置该规则启用状态 |
| `{"op":"save","slot":s}` | 保存全部规则的cost和启用状态，覆盖该slot旧值 |
| `{"op":"load","slot":s}` | 恢复该快照；后续修改不影响快照 |

规则结构、模数和非终结符数量不变。查询也不改变文法或快照。

### 5. parse

```json
{"op":"parse","start":0,"word":"a","at":[0,1,100]}
```

start为有效非终结符。若不能推导word，只响应 `{"possible":false}`。
否则响应恰好为：

```text
{"possible":true,
 "cost":W,
 "infinite":I,
 "ways":K,
 "witness":{"nodes":M,"sha256":H,"at":[...]}}
```

- W：最小成本，JSON整数。
- I：最优推导树是否无穷多，JSON布尔。
- 若I=true，K必须为null；若I=false，K为有限最优树数对mod取非负模的整数。
- **有限K=0仍然可行**，也不表示无穷。
- M：规范见证的生产式节点总数，精确JSON整数；终结符和空串规则也各算1个节点。
- H：下节定义的规范见证SHA256，64个小写十六进制字符。
- witness.at与请求at等长；第j项是规范见证先序序列下标at[j]处的生产式id；下标从0开始，0是根。若at[j]>=M，返回null。

见证可能极大，不能要求把整棵树或整个先序序列展开。相同结构子树可以共享，但左右出现次数仍计入M和先序下标。

### 6. 见证哈希

每个树节点的二进制编码为：

```text
b"DERIVE1"
+ id.to_bytes(4, 'little', signed=False)
+ bytes([arity])
+ the children's 32-byte raw SHA-256 digests in left-to-right order
```

对此编码取SHA256即该节点摘要，根摘要以小写hex输出。
`DERIVE1`是7个ASCII字节，不含NUL或换行。
arity是**非终结符子节点数**：空串和终结符规则为0，单非终结符为1，双非终结符为2。
连接的是32字节原始摘要，不是64字节hex字符串。成本、启用状态、输入位置、lhs和终结符字面量不另写入节点编码；规则id固定且唯一。

### 7. 语义例子

- `S -> S`成本0，`S -> "a"`成本3：word="a"最小成本3，最优树无穷多；规范见证只用终结符规则，M=1。
- 上述自循环成本改为1后，最小成本仍为3，但最优树仅1棵。
- 两条不同id的`S -> "a"`都成本0：最优树2棵，mod=2时ways=0；规范见证选id更小的规则。
- `S -> A A`、`A -> ε`均成本0：空串见证有3个节点，不是0；若A有两条相同内容但不同id的空串规则，则S的最优树有2*2=4棵。
- 文法其他部分有环，不代表当前目标有无穷最优树。只有可用于当前最小成本推导的循环才相关。
- 无穷计数、有限的最短规范见证和极大的见证节点数，可以同时出现。

<a id="prescribed-edge-circular-words-en"></a>

## 固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities

This page defines the subprotocol. See the [combined specification](#english) for its entry point, command prefixes, limits, and tests.

Count valid circular words, rotation classes, and prefix completions for prescribed directed edge multiplicities. Queries can also inspect the canonical word.

### 1. Edge inventory and circular words

Vertices, also called colors, are numbered from 0 through V-1. Let M be a V-by-V nonnegative integer matrix and let `N=sum(M[u][v])`. An indexed word is a tuple `x=(x[0],...,x[N-1])`. It is valid when exactly M[u][v] positions satisfy:

```text
x[i] = u and x[(i+1) mod N] = v
```

Include the edge from the last position back to the first. Edges are directed, and loops are allowed. Parallel copies of an edge are indistinguishable. Distinct vertex sequences, without assignments of edge IDs, are distinct words.

Each vertex has equal in-degree and out-degree. Connectivity is not guaranteed, and isolated vertices are allowed. Queries have `1<=N<=200000`. A word of length 1 uses a loop.

### 2. Rotations, exact periods, and the canonical word

`R_k(x)[i]=x[(i+k) mod N]`. A necklace is a rotation class. Reflections and recolorings do not enter this equivalence.

The exact period is the smallest positive p such that `R_p(x)=x`. If the word repeats a smaller block r times, `p=N/r` and r divides every matrix entry.

Let G be the gcd of all entries, including zeros, equivalently the gcd of nonzero entries. For a query `G>=1`. Include a row in `periods` exactly for each `p=N/r` where r is a positive divisor of G. List the rows in strictly increasing p, including zero counts.

The canonical word is the lexicographically least valid indexed word, comparing integer vertex IDs. All starting positions participate.

### 3. Environment, protocol, and limits

Use UTF-8 NDJSON, with one valid command per line. Reply and flush immediately after each command. Standard output contains only LF-terminated protocol responses. Leave stderr empty and exit with status 0 at EOF. Blank input lines may be ignored.

Response fields, exact types, values, and array orders must match. Field order and whitespace can vary. No duplicate JSON fields. Integers cannot be represented as floats, strings, or Booleans.

- The benchmark environment is Windows with CPython 3.14.2. Implement `euler.py` with the standard library.
- `1<=V<=16`. Entries are nonnegative integers. After initialization or an update, `0<=N<=200000`. A `count` query has `N>=1`.
- At most 5000 commands per process and at most 64 `count` commands.
- `rotations` and `at` each contain at most 32 integers from 0 through 2^2048-1. Values may repeat, be out of order, or be out of range for a particular index query.
- `prefixes` contains at most 16 arrays of valid vertex IDs, each with length 0 through 32. A prefix may repeat, be empty, exceed N, or have no valid completion.
- At query time G has at most 64 positive divisors. Its complete prime factorization is supplied.
- The process budget is 60 seconds and 512 MiB peak working set. Each interactive response has a five-second bound (5 seconds). Timing includes startup, computation, and I/O.

Apart from the program and normal standard-library imports, do not read files, write persistent files, use the network, spawn subprocesses, or load external code through ctypes or an EXE/DLL. General-purpose caching is allowed.

### 4. init

`init` occurs exactly once as the first command.

```json
{"op":"init","vertices":2,"mod_factors":[[2,3],[3,2]],"edges":[[1,1],[1,1]]}
```

`vertices` is V and `edges` is M in vertex order. The sum of each row equals its corresponding column sum. The initial N may be 0.

`mod_factors` is the full prime factorization of the counting modulus m. Each pair `[p,a]` gives a prime p and a positive exponent a. Primes are strictly increasing and `m=product(p**a)`. The input guarantees:

```text
2 <= m <= 2^63-1
each p**a <= 65536
```

There is no need to factor or validate the input. The modulus may share factors with N, exact periods, and factorial terms. V and m remain constant. Initialization clears all snapshots and returns `{"ok":true}`.

### 5. Updates and snapshots

#### cycle

```json
{"op":"cycle","vertices":[0,1,0],"delta":2}
```

`vertices` has length 1 through 32, and entries may repeat. Add `delta` for each step of the closed walk, including the last-to-first edge:

```text
M[vertices[i]][vertices[(i+1) mod L]] += delta
```

`delta` is an integer from -200000 through 200000, possibly 0. Count each occurrence of a repeated edge. A length-1 walk changes one loop. The update preserves degree balance, and all entries remain nonnegative with `N<=200000`. Updates may leave N at 0 if no query follows.

For example, `[0,1,0]` adjusts `0->1`, `1->0`, and `0->0` once each. `[0,0]` adjusts `0->0` twice. Reply `{"ok":true}`.

#### save / load

```json
{"op":"save","slot":31}
{"op":"load","slot":31}
```

Slots range from 0 through 31. Save a copy of the whole matrix, overwriting the prior value. Load restores a previously saved value. Updates, other slots, and later loads leave saved snapshots intact. Queries do not change state. Both commands return `{"ok":true}`.

### 6. count

```json
{"op":"count","gcd_factors":[],"rotations":[0,1,4],
 "prefixes":[[],[0],[0,0],[0,0,1,1]],"at":[0,1,2,3,4]}
```

`gcd_factors` is the complete prime factorization of G, in the format of `mod_factors`. G=1 uses an empty list. G is distinct from the counting modulus m.

The response has exactly these fields:

```text
{
 "possible":P,
 "length":N,
 "words":W,
 "necklaces":K,
 "periods":[{"period":p,"words":W_p,"necklaces":K_p},...],
 "fixed_rotations":[...],
 "prefix_counts":[...],
 "witness":null or {"sha256":H,"at":[...]}
}
```

- `possible` is a JSON Boolean indicating whether a valid word exists. A count congruent to 0 modulo m does not imply infeasibility.
- `length` is the exact integer N.
- `words` and `necklaces` count all indexed words and rotation classes, respectively, modulo m.
- `periods` lists all candidate periods from Section 2. Each row counts only words and classes of exact period p, modulo m.
- `fixed_rotations` matches `rotations` in length and order. Its element for k counts valid words fixed by `R_k`, modulo m.
- `prefix_counts` matches `prefixes`. Each element counts length-N indexed words whose initial entries exactly match that prefix, modulo m. The empty prefix has count `words` and a prefix longer than N has count 0. Consume edges already used by the prefix, and count only completions closing back to the first vertex. Parallel copies remain indistinguishable.
- If infeasible, return every field and period row with all counts 0 and `witness=null`.
- Otherwise `witness` contains the canonical word's hash and answers to the index queries. Its `at` array follows the request order. Index 0 is the first vertex, and indices at least N yield null.

Define all counts over nonnegative integers before applying the modulus. Return integers in 0 through m-1. Integer division must remain valid when the denominator is a nonunit modulo m.

### 7. Witness hash

Hash the following bytes with SHA-256 and render the digest as 64 lowercase hexadecimal characters.

```text
b"EULER1"                      # 6 ASCII bytes, no NUL or newline
+ N.to_bytes(8, "little")      # unsigned little-endian
+ bytes(the N vertex IDs in the canonical word)   # one byte per ID, from 0 to 15
```

Do not encode edge copies, the modulus, snapshot data, separators, or decimal strings. Do not append the first vertex as a closing position.

### 8. Examples

1. `M=[[1,1],[1,1]]` gives 0011, 0110, 1100, and 1001. There are 4 words and 1 necklace, with only period 4 listed. The canonical word is 0011. Prefix counts for `[]`, `[0]`, `[0,0]`, and `[0,0,1,1]` are 4, 2, 1, and 1.
2. `M=[[0,2],[2,0]]` gives 0101 and 1010, both of exact period 2. With m=2, `words=0`, `possible=true`, and `necklaces=1`.
3. `M=[[2,0],[0,2]]` balances both vertices, but the two disconnected loop inventories cannot form one word. `possible=false`.
4. One copy each of `0->1`, `1->0`, `1->2`, and `2->1` gives canonical word 0121. Prefix `[0,1,0]` has no completion despite using valid edges locally.

<a id="prescribed-edge-circular-words-zh"></a>

## 固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities

本页定义子协议。组合后的入口、命令前缀、资源配额及自测方式见[总题面](#中文)。

根据有向边的使用次数统计合法环形词、旋转等价类与前缀完成数，并查询规范词。

### 1. 边库存与环形词

顶点（颜色）编号为0..V-1，给定V×V非负整数矩阵M。长度N的**带位置词**是元组x=(x[0],...,x[N-1])，N=sum(M[u][v])。它合法当且仅当，对所有u、v，恰好有M[u][v]个下标i满足：

```text
x[i] = u and x[(i+1) mod N] = v
```

首尾相邻也算一次。边有方向，自环允许；相同端点的多次出现没有独立编号。不同的顶点序列才是不同词，不按边副本的排列另算方案。

矩阵始终满足每个顶点的总出度=总入度；**不保证连通**，允许孤立顶点。查询时1<=N<=200000。长度1需要一个自环。

### 2. 旋转、精确周期、规范词

`R_k(x)[i]=x[(i+k) mod N]`。necklace是合法词按旋转划分的等价类，不允许反射或换色。

精确周期是使R_p(x)=x的最小正整数p。若合法词是短块重复r次，则p=N/r，每个M[u][v]都能被r整除。

令G为所有矩阵元素的最大公约数（零元素参与gcd，等价于对非零元素取gcd）。查询时G>=1。periods只为 **p=N/r，r为G的正因子** 列行，按p严格递增，即使计数为零也保留；不为其他p列行。

规范词是全部合法带位置词中按**整数顶点编号**比较字典序最小的一个；不是比较编号的十进制字符串。不同起点的词也参与比较。

### 3. 环境、协议、限制

UTF-8 NDJSON，每行一条合法JSON命令。每读一条立即回复一行并flush，不等EOF。stdout只含协议响应，LF行尾，stderr为空，EOF退出0。可忽略空白输入行。

字段顺序和空格不限；响应字段集合、精确类型、数值与数组顺序必须匹配。整数不能用浮点数、字符串或布尔代替，不接受重复JSON字段。

- 基准环境为 Windows / CPython 3.14.2。将解法写在 `euler.py` 中，仅使用 Python 标准库。
- 1<=V<=16，矩阵元素是非负整数；任一初始化或修改后0<=N<=200000，count保证N>=1。
- 每进程最多5000条命令，其中count最多64条。
- 每个count：rotations、at分别最多32项，元素为0..2^2048-1整数，可重复、乱序、超范围。
- prefixes最多16项，每项是长度0..32的有效顶点编号数组，可重复、为空、长度>N或无法完成。
- count时G的正因子数量最多64，G的完整质因数分解由输入提供。
- 每进程60秒、峰值工作集512 MiB，每条在线响应最多等待5秒。计时包括启动、计算、输入输出。

除本文件和正常标准库导入外，不读其他文件、不写持久化文件、不联网、不启动子进程、不使用ctypes或调用外部EXE/DLL。允许通用缓存。

### 4. init

第一条且仅第一条命令：

```json
{"op":"init","vertices":2,"mod_factors":[[2,3],[3,2]],"edges":[[1,1],[1,1]]}
```

vertices为V，edges为M，行列按编号排列。行和等于对应列和。初始N允许为0。

mod_factors是计数模数m的完整质因数分解：每项[p,a]，p是实际素数，严格递增，a是正整数，m=product(p**a)。保证：

```text
2 <= m <= 2^63-1
each p**a <= 65536
```

输入保证合法，无须做整数分解或合法性检查。**m可能与N、精确周期或阶乘项不互素。** V和m在进程中固定。init清空快照，响应 `{"ok":true}`。

### 5. 修改与快照

#### cycle

```json
{"op":"cycle","vertices":[0,1,0],"delta":2}
```

vertices是长度1..32的顶点数组，允许重复。沿该闭合游走的每一步（包括最后回到第一个顶点），给对应矩阵元素加delta：

```text
M[vertices[i]][vertices[(i+1) mod L]] += delta
```

delta是-200000..200000整数，可为0。重复有向边**按出现次数累计**，不能先去重；长度1给自环加一次。

输入保证修改后全部元素非负且N<=200000；闭合游走保持入出度平衡。没有查询时允许N=0。

例如[0,1,0]会改0->1、1->0、0->0各一次；[0,0]改0->0两次。响应 `{"ok":true}`。

#### save / load

```json
{"op":"save","slot":31}
{"op":"load","slot":31}
```

slot为0..31。save复制整个矩阵并覆盖该槽旧值；load恢复，输入保证已保存。之后的修改、其他槽和再次load不改变已保存快照。查询不改变状态。

均响应 `{"ok":true}`。

### 6. count

```json
{"op":"count","gcd_factors":[],"rotations":[0,1,4],
 "prefixes":[[],[0],[0,0],[0,0,1,1]],"at":[0,1,2,3,4]}
```

gcd_factors是当前G的完整质因数分解，格式同mod_factors；G=1时为空。G与计数模数m是不同对象。

响应字段恰为：

```text
{
 "possible":P,
 "length":N,
 "words":W,
 "necklaces":K,
 "periods":[{"period":p,"words":W_p,"necklaces":K_p},...],
 "fixed_rotations":[...],
 "prefix_counts":[...],
 "witness":null or {"sha256":H,"at":[...]}
}
```

- possible：是否存在合法词，JSON布尔。**计数模m为0不等于不可行。**
- length：当前N，精确JSON整数。
- words：全部合法带位置词数量，模m。
- necklaces：全部旋转等价类数量，模m。
- periods：第2节规定的候选周期全部列出。每行只计精确周期恰为p的合法词及旋转类，分别模m；不是周期整除p，也不是直接返回缩小库存后的总数。
- fixed_rotations：与请求rotations同长同序，每项是满足R_k(x)=x的合法带位置词数，模m。
- prefix_counts：与请求prefixes同长同序，每项是前len(prefix)个顶点恰为该前缀的**完整长度N带位置词**数量，模m。空前缀等于words；长度>N为0。前缀内部使用哪些边就消耗哪些库存；剩余部分还必须正确闭合回第一个顶点，边副本仍不可区分。
- 不可行时仍返回全部字段与全部periods行，所有计数为0，witness=null。
- 可行时witness为规范词哈希和下标查询；at与请求同长同序，下标从0开始，>=N返回null。

所有计数先在非负整数意义下定义，再取模，结果为0..m-1整数。不能把整数整除改成对非单位求模逆。

### 7. 见证哈希

对以下字节串取SHA256，输出64个小写十六进制字符：

```text
b"EULER1"                      # 6 ASCII bytes, no NUL or newline
+ N.to_bytes(8, "little")      # unsigned little-endian
+ bytes(the N vertex IDs in the canonical word)   # one byte per ID, from 0 to 15
```

不编码边副本、模数、快照、分隔符或十进制文本，也不重复末尾闭合起点。

### 8. 例子

1. M=[[1,1],[1,1]]：合法词为0011、0110、1100、1001；words=4，necklaces=1，只有候选周期4，规范词0011。前缀[]、[0]、[0,0]、[0,0,1,1]的数量依次4、2、1、1。
2. M=[[0,2],[2,0]]：合法词为0101、1010；精确周期都为2。m=2时words=0但possible=true、necklaces=1。
3. M=[[2,0],[0,2]]：入出度平衡，但两个分离自环库存无法组成单个合法词，possible=false。
4. 边0->1、1->0、1->2、2->1各一次：规范词0121；前缀[0,1,0]无法完成，不能把“下一步有边”当成“剩余全程可完成”。
