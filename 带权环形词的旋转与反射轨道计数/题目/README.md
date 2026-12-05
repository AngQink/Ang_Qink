# 带权环形词的旋转与反射轨道计数

**Rotation and Reflection Orbit Counts for Weighted Circular Words**

## 作答与判分 / Submission and grading

1. 在 `workspace/mirror.py` 中作答。 / Implement your answer in `workspace/mirror.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.


[中文](#中文) · [English](#english)

## 中文

维护颜色邻接约束、权重和颜色置换。对给定长度与权重余数，统计合法环形词、旋转类、反射类及精确周期。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain color adjacency, weights, and a color involution. For a length and weight residue, count valid circular words and their rotation and reflection orbits, grouped by exact period.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words

维护颜色邻接与权重，统计合法环形词、旋转和换色镜像等价类，以及精确周期与不动词。

### 本地自测

在当前目录实现 `mirror.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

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

<a id="spec-en"></a>

## 带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words

Maintain color adjacency and weights, and count the number of valid cyclic words, rotation and color-swapping mirror equivalence classes, as well as exact periods and fixed words.

### Local Self-Test

Implement `mirror.py` in the current directory. The code provided with the problem is used for handling input and output, while the solving logic is left for implementation.

```sh
python -B -m unittest discover -s public_tests -v
```

This problem includes 16 public test scenarios. You can also refer to the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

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
