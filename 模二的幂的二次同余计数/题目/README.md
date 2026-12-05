# 模二的幂的二次同余计数

**Counting Solutions to Quadratic Congruences Modulo Powers of Two**

## 作答与判分 / Submission and grading

1. 在 `workspace/veil.py` 中作答。 / Implement your answer in `workspace/veil.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 16 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 16 public subproblems, each run independently under the common formats and constraints below.

### 1. 平方同余的低位见证序 / Order square roots by low bits

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":1,"bits":4,"q":[[1]],"linear":[0],"constant":0}
{"op":"solve","target":9,"locks":[[0,0]],"witness":true}
{"op":"solve","target":9,"locks":[[2,3]],"witness":true}
~~~

</details>

### 2. 跨变量交错比较位平面 / Compare interleaved bit planes

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":2,"q":[[0,0],[0,0]],"linear":[1,2],"constant":0}
{"op":"solve","target":2,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

### 3. 乘积同余按 2 进赋值计数 / Count product congruences by valuations

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":3,"q":[[0,1],[0,0]],"linear":[0,0],"constant":0}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":2,"locks":[[0,0],[0,0]],"witness":false}
~~~

</details>

### 4. 二元二次块的可达余数 / Find residues attainable by a binary block

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":3,"q":[[1,1],[0,1]],"linear":[0,0],"constant":0}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":2,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

### 5. 二次多项式只取偶数 / Use the even image of x²+x

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":1,"bits":4,"q":[[1]],"linear":[1],"constant":0}
{"op":"solve","target":2,"locks":[[0,0]],"witness":true}
{"op":"solve","target":3,"locks":[[0,0]],"witness":true}
{"op":"solve","target":0,"locks":[[0,0]],"witness":true}
~~~

</details>

### 6. 一元线性尾项按奇偶消元 / Eliminate an odd-coefficient linear tail

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":3,"q":[[1,0],[0,1]],"linear":[1,0],"constant":0}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":2,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

### 7. 保留相关平方的自由度 / Keep the free direction in a correlated square

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":4,"q":[[1,2],[0,1]],"linear":[0,0],"constant":0}
{"op":"solve","target":9,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

### 8. 各变量锁定位数不同 / Handle locks of unequal widths

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":4,"q":[[1,2],[0,3]],"linear":[2,4],"constant":1}
{"op":"solve","target":5,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":5,"locks":[[0,0],[1,1]],"witness":true}
{"op":"solve","target":1,"locks":[[2,0],[0,0]],"witness":true}
~~~

</details>

### 9. 所有变量锁满时直接验值 / Check a fully locked vector directly

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":5,"q":[[3,1],[0,2]],"linear":[1,2],"constant":-3}
{"op":"solve","target":8,"locks":[[5,17],[5,23]],"witness":true}
{"op":"solve","target":9,"locks":[[5,17],[5,23]],"witness":true}
~~~

</details>

### 10. 常值多项式的自由提升 / Count free lifts of a constant form

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":3,"bits":5,"q":[[0,0,0],[0,0,0],[0,0,0]],"linear":[0,0,0],"constant":-1}
{"op":"solve","target":31,"locks":[[2,1],[0,0],[5,17]],"witness":true}
{"op":"solve","target":0,"locks":[[0,0],[0,0],[0,0]],"witness":true}
~~~

</details>

### 11. 可行时也可省略见证 / Omit an unrequested witness

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":1,"bits":6,"q":[[2]],"linear":[3],"constant":-7}
{"op":"solve","target":3,"locks":[[0,0]],"witness":false}
{"op":"solve","target":3,"locks":[[0,0]],"witness":true}
~~~

</details>

### 12. 修改系数与深复制快照 / Deep-copy coefficient snapshots

处理以下 11 条命令并按原顺序给出恰好 11 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 11 commands below and return exactly 11 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `save` → `solve` → `quad` → `solve` → `load` → `solve` → `linear` → `solve` → `load` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":4,"q":[[1,1],[0,3]],"linear":[2,0],"constant":1}
{"op":"save","slot":31}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"quad","i":0,"j":1,"value":0}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"load","slot":31}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"linear","i":1,"value":7}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
{"op":"load","slot":31}
{"op":"solve","target":0,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

### 13. 负系数归一与哈希位宽 / Normalize signed coefficients and hash the correct width

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":1,"bits":9,"q":[[-9223372036854775808]],"linear":[-9223372036854775807],"constant":9223372036854775807}
{"op":"solve","target":0,"locks":[[0,0]],"witness":true}
~~~

</details>

### 14. 一位域的二次项 / Evaluate the one-bit domain

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":3,"bits":1,"q":[[1,1,0],[0,0,1],[0,0,1]],"linear":[1,0,1],"constant":0}
{"op":"solve","target":0,"locks":[[0,0],[0,0],[0,0]],"witness":true}
{"op":"solve","target":1,"locks":[[0,0],[0,0],[0,0]],"witness":true}
~~~

</details>

### 15. 模等价更新不改变解集 / Keep equivalent coefficients invariant

处理以下 7 条命令并按原顺序给出恰好 7 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。

Process the 7 commands below and return exactly 7 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable.

`init` → `solve` → `quad` → `solve` → `linear` → `constant` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":1,"bits":4,"q":[[1]],"linear":[0],"constant":0}
{"op":"solve","target":9,"locks":[[0,0]],"witness":true}
{"op":"quad","i":0,"j":0,"value":17}
{"op":"solve","target":9,"locks":[[0,0]],"witness":true}
{"op":"linear","i":0,"value":32}
{"op":"constant","value":-16}
{"op":"solve","target":9,"locks":[[0,0]],"witness":true}
~~~

</details>

### 16. 交叉项与线性项的独立更新 / Update one off-diagonal term and affine shifts

处理以下 8 条命令并按原顺序给出恰好 8 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `count`, `possible`, `witness` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 8 commands below and return exactly 8 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `count`, `possible`, `witness` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `solve` → `quad` → `solve` → `linear` → `linear` → `solve` → `solve`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","variables":2,"bits":3,"q":[[0,0],[0,0]],"linear":[0,0],"constant":0}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"quad","i":0,"j":1,"value":1}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"linear","i":0,"value":1}
{"op":"linear","i":1,"value":1}
{"op":"solve","target":1,"locks":[[0,0],[0,0]],"witness":true}
{"op":"solve","target":3,"locks":[[0,0],[0,0]],"witness":true}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

维护整数多元二次式，在变量低位受限时精确统计同余解，并按指定的逐位顺序给出规范解。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a multivariate integer quadratic form. Count solutions under low-bit restrictions exactly and produce a canonical solution under the specified bit ordering.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two

维护模 2 的幂的二次式，在变量低位受限时精确计数并寻找规范解。

### 本地自测

在当前目录实现 `veil.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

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

<a id="spec-en"></a>

## 模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two

Maintain quadratic expressions modulo powers of 2, precisely counting under constraints on the lower bits of variables and finding canonical solutions.

### Local Self-Testing

Implement `veil.py` in the current directory. The code provided with the problem handles input and output; the solving logic is left for implementation.

```sh
python -B -m unittest discover -s public_tests -v
```

This problem includes 16 public test scenarios. You can also refer to the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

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
