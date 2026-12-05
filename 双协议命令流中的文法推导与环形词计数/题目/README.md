# 双协议命令流中的文法推导与环形词计数

**Grammar Derivations and Circular Word Orbits in a Multiplexed Stream**

## 作答与判分 / Submission and grading

1. 在 `workspace/duplex.py` 中作答。 / Implement your answer in `workspace/duplex.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.

## 公开小题 / Public subproblems

这道题有 8 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 8 public subproblems, each run independently under the common formats and constraints below.

### 1. 区分免费循环和不可生成单词 / Distinguish free cycles from unproductive words

处理以下 8 条命令并按原顺序给出恰好 8 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `cost`, `infinite`, `possible`, `ways`, `witness` 等字段。

Process the 8 commands below and return exactly 8 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `cost`, `infinite`, `possible`, `ways`, `witness` as applicable.

`ink_init` → `ink_parse` → `ink_parse` → `ink_parse` → `ink_save` → `ink_parse` → `ink_weight` → `ink_minways`

[输入 / Input](workspace/samples/sample_00.ndjson)

### 2. 两套状态的改权和清零 / Keep updates and zero results in separate states

处理以下 30 条命令并按原顺序给出恰好 30 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` 等字段。

Process the 30 commands below and return exactly 30 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` as applicable.

`ink_init` → `mirror_init` → `mirror_weight` → `mirror_orbit` → `ink_minways` → `mirror_weight` → `ink_enable` → `ink_parse` → `ink_parse` → `mirror_orbit` → `ink_minways` → `ink_weight` → `ink_parse` → `ink_parse` → `ink_weight` → `ink_weight` → `mirror_edge` → `mirror_edge` → `ink_weight` → `ink_minways` → `ink_enable` → `ink_minways` → `ink_minways` → `ink_parse` → `ink_minways` → `ink_weight` → `ink_weight` → `mirror_weight` → `ink_parse` → `mirror_weight`

[输入 / Input](workspace/samples/sample_01.ndjson)

### 3. 空串的费用与无限性变化 / Update the cost and infinitude of epsilon derivations

处理以下 24 条命令并按原顺序给出恰好 24 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `cost`, `fixed`, `infinite`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `witness`, `words` 等字段。

Process the 24 commands below and return exactly 24 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `cost`, `fixed`, `infinite`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `witness`, `words` as applicable.

`mirror_init` → `ink_init` → `mirror_edge` → `ink_minways` → `ink_save` → `ink_weight` → `mirror_save` → `mirror_save` → `ink_parse` → `ink_save` → `ink_minways` → `ink_parse` → `ink_save` → `ink_weight` → `mirror_orbit` → `ink_minways` → `ink_save` → `mirror_orbit` → `ink_weight` → `mirror_edge` → `ink_parse` → `ink_minways` → `ink_parse` → `ink_weight`

[输入 / Input](workspace/samples/sample_02.ndjson)

### 4. 交错处理无词和无推导 / Handle empty orbit sets and impossible derivations

处理以下 22 条命令并按原顺序给出恰好 22 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` 等字段。

Process the 22 commands below and return exactly 22 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` as applicable.

`ink_init` → `mirror_init` → `mirror_orbit` → `mirror_orbit` → `ink_minways` → `mirror_orbit` → `ink_save` → `ink_parse` → `ink_minways` → `ink_parse` → `ink_minways` → `ink_enable` → `mirror_orbit` → `ink_minways` → `ink_enable` → `ink_minways` → `ink_enable` → `ink_parse` → `ink_save` → `ink_minways` → `ink_parse` → `ink_enable`

[输入 / Input](workspace/samples/sample_03.ndjson)

### 5. 更新后切换最小空树大小 / Change the smallest epsilon tree across updates

处理以下 34 条命令并按原顺序给出恰好 34 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `fixed`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `words` 等字段。

Process the 34 commands below and return exactly 34 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `fixed`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `words` as applicable.

`mirror_init` → `ink_init` → `ink_minways` → `ink_weight` → `ink_weight` → `ink_parse` → `mirror_orbit` → `ink_save` → `mirror_orbit` → `mirror_orbit` → `ink_weight` → `mirror_edge` → `mirror_save` → `ink_parse` → `ink_minways` → `ink_parse` → `ink_weight` → `mirror_edge` → `ink_minways` → `ink_weight` → `ink_weight` → `ink_save` → `mirror_save` → `mirror_save` → `ink_parse` → `mirror_orbit` → `mirror_save` → `mirror_orbit` → `ink_minways` → `ink_save` → `ink_parse` → `ink_parse` → `ink_save` → `mirror_orbit`

[输入 / Input](workspace/samples/sample_04.ndjson)

### 6. 大空树与恢复文法状态 / Count a large epsilon tree across grammar restore

处理以下 24 条命令并按原顺序给出恰好 24 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `fixed`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `words` 等字段。

Process the 24 commands below and return exactly 24 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `fixed`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `words` as applicable.

`ink_init` → `mirror_init` → `ink_weight` → `ink_parse` → `ink_save` → `ink_weight` → `ink_save` → `ink_load` → `ink_parse` → `ink_minways` → `mirror_edge` → `mirror_orbit` → `mirror_edge` → `mirror_orbit` → `mirror_weight` → `ink_parse` → `mirror_weight` → `mirror_orbit` → `ink_minways` → `mirror_orbit` → `ink_save` → `ink_minways` → `ink_parse` → `ink_minways`

[输入 / Input](workspace/samples/sample_05.ndjson)

### 7. 修改镜像边移除唯一环形词 / Remove the sole mirror word by editing an edge

处理以下 20 条命令并按原顺序给出恰好 20 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` 等字段。

Process the 20 commands below and return exactly 20 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `fixed`, `length`, `necklaces`, `periods`, `possible`, `words` as applicable.

`mirror_init` → `ink_init` → `ink_parse` → `mirror_orbit` → `mirror_edge` → `mirror_orbit` → `mirror_save` → `ink_parse` → `mirror_weight` → `ink_save` → `ink_parse` → `ink_save` → `mirror_orbit` → `mirror_edge` → `mirror_weight` → `mirror_orbit` → `ink_save` → `ink_save` → `ink_parse` → `mirror_save`

[输入 / Input](workspace/samples/sample_06.ndjson)

### 8. 超宽文法代价与镜像查询交错 / Interleave wide derivation costs and orbit queries

处理以下 24 条命令并按原顺序给出恰好 24 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `bracelets`, `cost`, `fixed`, `infinite`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `witness`, `words` 等字段。

Process the 24 commands below and return exactly 24 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `bracelets`, `cost`, `fixed`, `infinite`, `length`, `necklaces`, `nodes`, `periods`, `possible`, `ways`, `witness`, `words` as applicable.

`mirror_init` → `ink_init` → `ink_enable` → `mirror_save` → `ink_parse` → `ink_weight` → `ink_parse` → `mirror_weight` → `ink_minways` → `ink_minways` → `ink_minways` → `mirror_orbit` → `ink_parse` → `ink_save` → `ink_minways` → `ink_parse` → `mirror_save` → `mirror_weight` → `ink_save` → `ink_enable` → `mirror_orbit` → `ink_weight` → `ink_parse` → `ink_parse`

[输入 / Input](workspace/samples/sample_07.ndjson)

[中文](#中文) · [English](#english)

## 中文

在同一命令流内维护带最小节点查询的加权文法及带权环形词状态。

| 命令前缀 | 子协议 |
| --- | --- |
| `ink_` | [加权文法](#optimal-and-minimum-node-derivations-zh) |
| `mirror_` | [带权环形词](#constrained-circular-word-orbits-zh) |

将前缀加到子协议的原命令名上，例如 `mirror_init`。字段和应答沿用子协议题面。每个子协议维护独立的状态与快照，命令可以任意交错。本题的文法包含 `ink_minways`。

每场景至多 5,000 条命令；各查询配额为 ink_parse ≤ 32, mirror_orbit ≤ 32, ink_minways ≤ 32。两类文法查询合计至多 64 条。子协议中的“第一条命令”指对应前缀下的第一条。以本页中的组合入口、总资源及各前缀命令配额为准。

输入输出采用 UTF-8 NDJSON。读入一条命令后立即输出一条 JSON 应答并刷新，标准输出只含应答且使用 LF 换行，标准错误为空，EOF 时退出状态为 0。实现限单文件和 Python 标准库，执行时只通过标准输入输出交互。

### 自测与判据

题包包含 8 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a weighted grammar with minimum-node queries and a weighted circular-word state in one command stream.

| Command prefix | Subprotocol |
| --- | --- |
| `ink_` | [Weighted grammar](#optimal-and-minimum-node-derivations-en) |
| `mirror_` | [Weighted circular words](#constrained-circular-word-orbits-en) |

Prefix each subprotocol operation with its namespace, for example `mirror_init`. Request and response fields follow the linked specification. Subprotocols maintain separate state and snapshots, and commands may be interleaved arbitrarily. This problem includes `ink_minways`.

Each scenario has at most 5,000 commands. The query limits are ink_parse ≤ 32, mirror_orbit ≤ 32, ink_minways ≤ 32. There are at most 64 grammar queries in total. A subprotocol's first command is the first command with that prefix. Use the combined entry point and quotas on this page.

Use UTF-8 NDJSON. Emit and flush one JSON response immediately after each command. Standard output contains only responses with LF line endings. Leave standard error empty and exit with status 0 at EOF. Implement a single file using the Python standard library and communicate only via standard input and output.

### Self-testing and acceptance criteria

This package contains 8 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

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

<a id="optimal-and-minimum-node-derivations-en"></a>

## 动态加权文法的最优推导与最小节点计数 / Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar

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
- 5000 commands per process at most. At most 32 parse commands and at most 64 parse plus minways commands.
- Snapshot slots range from 0 through 31. A loaded slot is guaranteed to have been saved.
- Each `parse` request contains at most 32 entries in `at`, all JSON integers from 0 through 2^2048-1. Duplicates, out-of-order indices, and indices past the witness end are valid.
- `2 <= mod <= 2^63-1`, including composite moduli.
- Each scenario has a 60-second limit and a 512 MiB peak working-set limit. Each interactive response is due within 5 seconds. Timing includes interpreter startup, JSON I/O, and computation.

Implement one file, `ink.py`, using the Python standard library. The program keeps its state in memory and communicates through standard input and output. General-purpose caching is allowed.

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

#### 5.1 minways

```json
{"op":"minways","start":0,"word":"a"}
```

If `start` cannot derive `word`, the only response is `{"possible":false}`. Otherwise return exactly:

```text
{"possible":true,"nodes":M,"ways":K}
```

- M is the same minimum node count as `witness.nodes` for the corresponding `parse` query. Terminal and empty-string productions each contribute 1.
- K is the nonnegative residue modulo `mod` of the number of minimum-cost trees with exactly M nodes. It can be 0. This count is finite even if there are infinitely many minimum-cost trees overall.
- There is no witness hash or `at` field in this response. Use `parse` for those.
- Across the whole process, there are at most 64 `parse` and `minways` commands combined, including at most 32 `parse` commands.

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

### 8. Implementation choice

Any algorithm and data structure are permitted if the responses and resource use meet this specification.

<a id="optimal-and-minimum-node-derivations-zh"></a>

## 动态加权文法的最优推导与最小节点计数 / Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar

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
- 每进程最多5000条命令，其中 parse 最多32条，parse+minways 合计最多64条。
- 快照slot为0..31，load引用保证已保存。
- 每个parse的at最多32项，每项为0..2^2048-1的JSON整数；重复、乱序和超出见证长度都合法。
- 模数 `2 <= mod <= 2^63-1`，可以为合数。
- 每场景60秒、峰值工作集512 MiB；在线交互每条最多等待5秒。
- 进程计时从解释器启动算起，包含 JSON 输入输出和计算。

在单个 `ink.py` 中实现协议，使用 Python 标准库。运行时只依赖标准库和该文件，在内存中保存状态并通过标准输入、标准输出交互。允许对输入通用的缓存。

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


### 5.1 minways

```json
{"op":"minways","start":0,"word":"a"}
```

若 `start` 不能推导 `word`，只响应 `{"possible":false}`。否则响应恰好为：

```text
{"possible":true,"nodes":M,"ways":K}
```

- `M`：规范见证的节点总数，与同一查询在 `parse` 的 `witness.nodes` 相同（最优成本、最少节点）。终结符和空串规则各算 1 个节点。
- `K`：在所有**最小成本**推导树中，节点总数恰为 `M` 的树的数目对 `mod` 取非负模。K 可能为 0；该计数总是有限（节点数固定为 M 时树只有有限多棵），不受最优树总数无穷的影响。
- 不返回哈希或 at；`at` 仍由 `parse` 提供。
- 每个进程 `parse` 与 `minways` 合计最多 64 条，其中 `parse` 最多 32 条。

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

### 8. 约定

可以自由选择算法和数据结构，响应须满足协议及资源限制。
