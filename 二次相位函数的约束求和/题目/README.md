# 二次相位函数的约束求和

**Constrained Quadratic Phase Sums**

## 作答与判分 / Submission and grading

1. 在 `workspace/phase.py` 中作答。 / Implement your answer in `workspace/phase.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 13 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 13 public subproblems, each run independently under the common formats and constraints below.

### 1. 区分振幅抵消和无解 / Separate cancellation from inconsistency

对 Q(x)=2x 求和，再在矛盾约束 0·x=1 下求和。

Sum Q(x)=2x, then add the constraint 0·x=1.

### 2. 二次边的相位干涉 / Evaluate a quadratic edge

对 Q(x,y)=2xy 的四个向量求和。

Sum Q(x,y)=2xy over all four binary vectors.

### 3. 翻转变量后的相位 / Evaluate flipped phase

翻转 Q(x)=x 中的 x，查询 x=0 及总振幅。

Flip x in Q(x)=x and query phase at zero and the sum.

### 4. 整体相位修改 / Apply a global phase shift

常数相位从 1 减到 0，比较修改前后的和。

Reduce a constant phase from one to zero and compare both sums.

### 5. 按题面位序选见证 / Use displayed bit order

在两个零相位变量上施加 x₀⊕x₁=1，返回最小向量和自由维数。

Constrain two zero-phase variables by x₀⊕x₁=1 and report minimum and dimension.

### 6. 奇线性相位求和 / Sum an odd linear phase

对 Q(x)=x 的两个取值求和并返回见证。

Sum Q(x)=x over both bit values and return the witness.

### 7. 左右快照互换后的共轭 / Conjugate after swapping snapshots

保存 Q₀(x)=0 与 Q₁(x)=x，计算两个方向的重叠。

Save Q₀(x)=0 and Q₁(x)=x and query both overlap directions.

### 8. 在线刷新查询结果 / Flush phase responses online

保持 stdin 打开，依次发 init 和 ask，每步在 5 秒内响应。

Keep stdin open, send init and ask, and receive each reply within five seconds.

### 9. 逐条复算相位样例 / Replay the phase example

执行 workspace/samples/demo.ndjson，逐行核对成对的预期输出。

Run workspace/samples/demo.ndjson and match its expected output.

### 10. 快照与有符号增量边界 / Restore a snapshot across signed deltas

使用 63 号快照，恢复后分别施加 −2⁶³ 与 2⁶³−1 的全局增量。

Use snapshot slot 63 and apply −2⁶³ and 2⁶³−1 after restoring.

### 11. 交换两个变量 / Swap variables

交换 Q(x,y)=x+2y 的变量，查询 10 与 01 的相位。

Swap the variables in Q(x,y)=x+2y and query 10 and 01.

### 12. 异或代换产生二次项 / Keep the quadratic term in XOR substitution

在 Q(x,y)=x 中用 x⊕y 代换 x，求 11 的相位及总振幅。

Replace x by x⊕y in Q(x,y)=x, then query 11 and the sum.

### 13. 零变量的常数相位 / Evaluate a zero-variable form

零变量、常相位 3，查询空串的相位与振幅。

Use no variables and constant phase 3; query the empty vector and amplitude.

[中文](#中文) · [English](#english)

## 中文

维护定义在二元向量上的模 4 二次函数，处理变量替换和快照，并在 GF(2) 线性约束下计算精确复数和与重叠。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 13 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 30 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a quadratic function modulo 4 on binary vectors. Support variable substitutions and snapshots, and compute exact complex sums and overlaps under linear constraints over GF(2).

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 13 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 30 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 二次相位函数的约束求和 / Constrained Quadratic Phase Sums

实现一个在线处理命令的程序，维护二进制变量上的二次相位函数，并在给定线性约束下计算精确的复数求和结果。程序需要支持函数更新、快照、点值及快照间重叠查询。

入口为 `phase.py`。测试环境为 Windows 与 CPython 3.14.2，仅使用 Python 标准库。

### 1. 数学对象

固定n个二进制变量x[0],...,x[n-1]，每项为0或1。当前函数为：

`q(x) = c + sum(l[u]*x[u]) + 2*sum(x[u]*x[v] : {u,v} is an edge)  (mod 4)`。

c与每个l[u]在0..3内，边是无自环、无重边的无向图。
函数值q(x)用0..3表示。令i为虚数单位，i^0=1、i^1=i、i^2=-1、i^3=-i。

查询在给定二进制线性条件下，对每一个不同的合法x恰好求和一次：

`Z = sum(i^q(x) : A*x = b over GF(2))`。

Z是**复数之和**。不同x的贡献可能相消；存在合法x不代表Z非零。
没有概率采样、浮点误差容忍、绝对值化或归一化因子。

### 2. 协议与限制

输入输出是UTF-8 NDJSON，每行一个JSON对象，所有输入保证合法。
每读一条命令就必须立即输出并flush一条响应，不能等EOF。stdout只写响应，行尾LF；stderr为空，EOF退出码0。
字段顺序与分隔空格不限，字段集合、值与类型必须准确。整数不接受浮点数、字符串或布尔替代。

- 第一条且仅第一条为init；`0 <= n <= 512`，进程中固定。
- 初始 constant 字段与 linear 数组各项为0..3的整数；edges是合法简单图，每边出现一次，端点顺序任意。
- delta是有符号64位整数，更新按模4进行，负值也正常取模。
- u、v、dst、src为有效变量下标。cz及xor的两个下标保证不同；swap允许相同。
- 快照slot为0..63；load和overlap引用的快照保证已经保存。
- 每个a是最多128个十六进制字符串的数组，每个字符串表示0..2^n-1的非负整数；允许前导零及大小写，不带符号或0x前缀。
- 每个mask的**第u个二进制位**对应变量x[u]，该行条件为mask中所有变量的异或等于b对应项。
- b与a等长，项为整数0或1；零mask和重复/冗余条件都合法。
- 每进程最多20,000条命令；ask与overlap合计最多256条。
- 每个完整场景30秒、峰值工作集512 MiB；在线交互每条最多等待5秒。
- 运行时间包含解释器启动、JSON输入输出与计算，不包括测试输入的准备时间。

实现须集中在 `phase.py`。除标准库正常导入与本文件外，不读取其他文件、不创建持久化文件、不联网、不启动子进程、不使用ctypes或加载DLL。
允许使用通用缓存。程序需要正确处理全部满足约束的输入；公开测试仅用于自测。

### 3. 初始化

```json
{"op":"init","n":2,"linear":[0,0],"edges":[[0,1]],"constant":0}
```

建立q，清空快照。响应 `{"ok":true}`。

### 4. 更新当前函数

以下命令响应 `{"ok":true}`。

| 命令 | 含义 |
|---|---|
| `{"op":"phase","u":u,"delta":d}` | q(x)增加d*x[u]，模4 |
| `{"op":"global","delta":d}` | q(x)整体增加常数d，模4；全局相位必须保留 |
| `{"op":"cz","u":u,"v":v}` | q(x)增加2*x[u]*x[v]，即切换该边 |
| `{"op":"flip","u":u}` | 新函数q'(x)=q(y)，其中y[u]=x[u] XOR 1，其余y[j]=x[j] |
| `{"op":"xor","dst":u,"src":v}` | 新函数q'(x)=q(y)，其中y[u]=x[u] XOR x[v]，其余y[j]=x[j] |
| `{"op":"swap","u":u,"v":v}` | 在q的输入中交换这两个变量 |

flip/xor/swap是对**当前函数的输入替换**，不改变之后查询条件所用的坐标编号，也不改变n。
上述替换后的函数仍具有第1节的形式。所有表达式都读取该命令执行前的函数。
不能把xor误解为交换变量、增加函数值、修改某个固定输入样本或改写之后输入的约束行。

### 5. 快照

```json
{"op":"save","slot":3}
{"op":"load","slot":3}
```

save保存当前函数的值，覆盖该slot先前的快照；load把当前函数替换为指定快照的值。
后续更新不改变已有快照。load后再更新也不改变快照。保存和加载都响应 `{"ok":true}`。

### 6. ask：受限相位和

```json
{"op":"ask","a":["3"],"b":[1]}
```

先求满足线性条件的集合S。

若S为空，只输出 `{"possible":false}`，没有其他字段。

若S非空，响应恰好为：

```text
{"possible":true,"free":r,"first":s,"amplitude":T}
```

- r是S的仿射维数，所以S恰好有2^r个不同输入。
- s是S中字典序最小的长度n二进制字符串。**字符串第0项是x[0]**，然后是x[1]，以此类推；比较时'0'小于'1'，不是把mask作为一个整数取最小值。
- T编码Z。若Z=0，T恰好为 `{"zero":true}`。
- 若Z非零，T恰好为 `{"zero":false,"power":k,"phase":p}`，含义为：

`Z = 2^(k/2) * exp(i*pi*p/4)`。

k为0..2*r的整数，p为0..7的整数。**power是二倍的二进制幅度指数**，允许奇数；phase用八分之一整圈为单位。
本题的非零和都具有此形式，编码唯一。不能只返回|Z|、Z的实部、概率或内部实现的计数。

约束有解且Z=0时仍必须返回possible=true、free、first和zero=true。
n=0且无矛盾条件时，S只包含空输入：free=0，first=""，Z=i^c。

### 7. overlap：快照间的未归一化重叠

```json
{"op":"overlap","left":0,"right":1,"a":[],"b":[]}
```

只查询快照，不改变当前函数或快照。响应格式与ask相同，但求和项为：

`Z = sum(i^(q_left(x)-q_right(x)) : A*x=b over GF(2))`。

减法方向必须正确。交换left与right应使非零结果共轭。
同一个快照与自身重叠时，每项都是1；若条件可行，Z=2^r，对应power=2*r、phase=0。
没有2^(-n)或其他归一化因子；当前函数的值不参与这个查询。

### 8. value：点值

```json
{"op":"value","bits":"01"}
```

bits恰好n个0/1字符，第u项为x[u]。响应 `{"phase":v}`，v为当前q(x)在0..3中的值。
这里phase表示i的指数，单位是四分之一整圈；它与amplitude中phase的八分之一整圈单位不同。

### 9. 例子

1. n=1，q(x)=x，无条件：Z=1+i，free=1、first="0"，amplitude为 `{"zero":false,"power":1,"phase":1}`。
2. n=1，q(x)=2*x，无条件：两个输入贡献1和-1，possible=true、free=1、first="0"，amplitude为 `{"zero":true}`。
3. n=2，q(x)=2*x[0]*x[1]，无条件：四个贡献为1,1,1,-1，Z=2，对应power=2、phase=0，而不是power=4。
4. n=2，条件mask="3"、rhs=1表示x[0] XOR x[1]=1，最小字符串为"01"，不是"10"。

### 10. 完整样例

输入：

```json
{"op":"init","n":1,"linear":[1],"edges":[],"constant":0}
{"op":"ask","a":[],"b":[]}
{"op":"save","slot":0}
{"op":"phase","u":0,"delta":1}
{"op":"ask","a":[],"b":[]}
{"op":"overlap","left":0,"right":0,"a":[],"b":[]}
{"op":"ask","a":["0"],"b":[1]}
```

输出：

```json
{"ok":true}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":false,"power":1,"phase":1}}
{"ok":true}
{"ok":true}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":true}}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":false,"power":2,"phase":0}}
{"possible":false}
```

### 11. 公开测试

只需完成 `phase.py`；程序从标准输入逐行读取命令，向标准输出逐行写出响应。每条命令均须在收到后立即响应并刷新输出缓冲区。

在本题目录运行以下命令。

```text
python -B -m unittest discover -s public_tests -v
```

随附 13 个公开测试，覆盖样例、相消、全局相位、变量替换、快照、约束解的字典序以及在线响应等基础行为。程序仍须满足正文的全部数据范围和资源限制。

<a id="spec-en"></a>

## 二次相位函数的约束求和 / Constrained Quadratic Phase Sums

Implement a program for online command processing that maintains a quadratic phase function on binary variables and computes exact complex summation results under given linear constraints. The program must support function updates, snapshots, point values, and overlap queries between snapshots.

The entry point is `phase.py`. The test environment is Windows with CPython 3.14.2, using only the Python standard library.

### 1. Mathematical Objects

Fix $n$ binary variables $x[0], \dots, x[n-1]$, where each term is 0 or 1. The current function is:

`q(x) = c + sum(l[u]*x[u]) + 2*sum(x[u]*x[v] : {u,v} is an edge)  (mod 4)`.

$c$ and each $l[u]$ are in the range 0..3, and the edges form an undirected graph without self-loops or multi-edges.
The function value $q(x)$ is represented by 0..3. Let $i$ be the imaginary unit, with $i^0=1$, $i^1=i$, $i^2=-1$, $i^3=-i$.

The query sums over every distinct valid $x$ exactly once, under given binary linear conditions:

`Z = sum(i^q(x) : A*x = b over GF(2))`.

$Z$ is the **sum of complex numbers**. Contributions from different $x$ may cancel out; the existence of valid $x$ does not imply that $Z$ is non-zero.
There is no probabilistic sampling, floating-point error tolerance, absolute value operation, or normalization factor.

### 2. Protocol and Constraints

Input and output are UTF-8 NDJSON, with one JSON object per line. All inputs are guaranteed to be valid.
For every command read, a response must be immediately output and flushed; waiting for EOF is not allowed. stdout writes only responses, ending with LF; stderr is empty, and the exit code on EOF is 0.
The order of fields and separating spaces are unrestricted. The set of fields, values, and types must be accurate. Integers do not accept floats, strings, or boolean substitutes.

- The first and only the first command is `init`; `0 <= n <= 512`, fixed per process.
- The initial `constant` and entries of `linear` are integers from 0 to 3; `edges` is a valid simple graph, with each edge appearing exactly once, in arbitrary endpoint order.
- `delta` is a signed 64-bit integer; updates are performed modulo 4, with negative values handled correctly via modulo.
- `u`, `v`, `dst`, `src` are valid variable indices. The two indices for `cz` and `xor` are guaranteed to be distinct; `swap` allows identical indices.
- Snapshot slots range from 0 to 63; snapshots referenced by `load` and `overlap` are guaranteed to have been saved.
- Each `a` is an array of at most 128 hexadecimal strings, each representing a non-negative integer from 0 to $2^n-1$; leading zeros and mixed case are allowed, without sign or `0x` prefix.
- The **$u$-th bit** of each `mask` corresponds to variable $x[u]$, and the row condition states that the XOR of all variables specified by the mask equals the corresponding term in `b`.
- `b` has the same length as `a`, with terms being integers 0 or 1; zero masks and duplicate/redundant conditions are valid.
- Each process has at most 20,000 commands; the total number of `ask` and `overlap` commands combined is at most 256.
- Each complete scenario allows 30 seconds and a peak working set of 512 MiB; for online interaction, each command waits at most 5 seconds.
- Execution time includes interpreter startup, JSON input/output, and computation, excluding the time required to prepare test inputs.

Implementation must be concentrated in `phase.py`. Except for standard library imports and this file, do not read other files, create persistent files, connect to the network, spawn subprocesses, use ctypes, or load DLLs.
General caching is allowed. The program must correctly handle all inputs satisfying the constraints; public tests are for self-testing only.

### 3. Initialization

```json
{"op":"init","n":2,"linear":[0,0],"edges":[[0,1]],"constant":0}
```

Establish q, clear snapshots. Responds with `{"ok":true}`.

### 4. Update the current function

The following commands respond with `{"ok":true}`.

| Command | Meaning |
|---|---|
| `{"op":"phase","u":u,"delta":d}` | q(x) increases by d*x[u], modulo 4 |
| `{"op":"global","delta":d}` | q(x) increases by a constant d, modulo 4; global phase must be preserved |
| `{"op":"cz","u":u,"v":v}` | q(x) increases by 2*x[u]*x[v], i.e., toggles this edge |
| `{"op":"flip","u":u}` | New function q'(x)=q(y), where y[u]=x[u] XOR 1, and y[j]=x[j] for all other j |
| `{"op":"xor","dst":u,"src":v}` | New function q'(x)=q(y), where y[u]=x[u] XOR x[v], and y[j]=x[j] for all other j |
| `{"op":"swap","u":u,"v":v}` | Swaps these two variables in the input of q |

flip/xor/swap are **input substitutions for the current function**; they do not change the coordinate numbering used in subsequent query conditions, nor do they change n.
The functions after substitution still have the form described in Section 1. All expressions read the function prior to the execution of the command.
Do not misunderstand xor as swapping variables, increasing function values, modifying a fixed input sample, or rewriting the constraint rows for subsequent inputs.

### 5. Snapshots

```json
{"op":"save","slot":3}
{"op":"load","slot":3}
```

save saves the current function's value, overwriting the previous snapshot in that slot; load replaces the current function with the value from the specified snapshot.
Subsequent updates do not alter existing snapshots. Updates after a load also do not alter the snapshot. Both save and load respond with `{"ok":true}`.

### 6. ask: Restricted phase sum

```json
{"op":"ask","a":["3"],"b":[1]}
```

First, find the set $S$ that satisfies the linear conditions.

If $S$ is empty, output only `{"possible":false}`, with no other fields.

If $S$ is non-empty, the response is exactly:

```text
{"possible":true,"free":r,"first":s,"amplitude":T}
```

- r is the affine dimension of S, so S has exactly $2^r$ distinct inputs.
- s is the lexicographically smallest length-n binary string in S. **The 0th element of the string is x[0]**, followed by x[1], and so on; when comparing, '0' is less than '1', meaning the mask is not minimized as an integer.
- T encodes Z. If Z=0, T is exactly `{"zero":true}`.
- If Z is non-zero, T is exactly `{"zero":false,"power":k,"phase":p}`, which means:

`Z = 2^(k/2) * exp(i*pi*p/4)`.

k is an integer from 0 to 2*r, and p is an integer from 0 to 7. **power is twice the binary magnitude exponent**, allowing for odd values; phase is measured in units of one-eighth of a full circle.
All non-zero sums in this problem have this form, and the encoding is unique. You must not return only |Z|, the real part of Z, the probability, or internal implementation counters.

The constraints guarantee a solution, and even when Z=0, you must still return possible=true, free, first, and zero=true.
When n=0 and there are no contradictory conditions, S contains only the empty input: free=0, first="", and Z=i^c.

### 7. overlap: Unnormalized overlap between snapshots

```json
{"op":"overlap","left":0,"right":1,"a":[],"b":[]}
```

Query only the snapshot, without modifying the current function or snapshot. The response format is the same as `ask`, but the summation term is:

`Z = sum(i^(q_left(x)-q_right(x)) : A*x=b over GF(2))`.

The direction of subtraction must be correct. Swapping left and right should conjugate the non-zero result.
When the same snapshot overlaps with itself, each term is 1; if the condition is feasible, Z=2^r, corresponding to power=2*r, phase=0.
There are no normalization factors such as 2^(-n); the value of the current function does not participate in this query.

### 8. value: Point Value

```json
{"op":"value","bits":"01"}
```

bits exactly $n$ 0/1 characters, the $u$-th item is $x[u]$. The response `{"phase":v}` contains $v$, which is the current value of $q(x)$ in the range 0..3.
Here, phase represents the exponent of $i$, in units of quarter turns; it differs from the phase in amplitude, which is in units of eighth turns.

### 9. Examples

1. $n=1$, $q(x)=x$, unconditional: $Z=1+i$, free=1, first="0", amplitude is `{"zero":false,"power":1,"phase":1}`.
2. $n=1$, $q(x)=2*x$, unconditional: two inputs contribute 1 and -1, possible=true, free=1, first="0", amplitude is `{"zero":true}`.
3. $n=2$, $q(x)=2*x[0]*x[1]$, unconditional: four contributions are 1, 1, 1, -1, $Z=2$, corresponding to power=2, phase=0, rather than power=4.
4. $n=2$, conditional mask="3", rhs=1 means $x[0]$ XOR $x[1]=1$, the lexicographically smallest string is "01", not "10".

### 10. Complete Example

Input:

```json
{"op":"init","n":1,"linear":[1],"edges":[],"constant":0}
{"op":"ask","a":[],"b":[]}
{"op":"save","slot":0}
{"op":"phase","u":0,"delta":1}
{"op":"ask","a":[],"b":[]}
{"op":"overlap","left":0,"right":0,"a":[],"b":[]}
{"op":"ask","a":["0"],"b":[1]}
```

Output:

```json
{"ok":true}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":false,"power":1,"phase":1}}
{"ok":true}
{"ok":true}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":true}}
{"possible":true,"free":1,"first":"0","amplitude":{"zero":false,"power":2,"phase":0}}
{"possible":false}
```

### 11. Public Testing

You only need to complete `phase.py`; the program reads commands line by line from standard input and writes responses line by line to standard output. Each command must be responded to immediately upon receipt, with the output buffer flushed.

Run the following command in this problem's directory.

```text
python -B -m unittest discover -s public_tests -v
```

Attached are 13 public tests covering basic behaviors such as examples, cancellation, global phase, variable substitution, snapshots, lexicographic order of constraint solutions, and online responses. The program must still satisfy all data ranges and resource constraints specified in the main text.
