# 固定有向边重数的环形词计数

**Counting Circular Words with Prescribed Directed Edge Multiplicities**

## 作答与判分 / Submission and grading

1. 在 `workspace/euler.py` 中作答。 / Implement your answer in `workspace/euler.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.


[中文](#中文) · [English](#english)

## 中文

维护有向边库存，统计恰好用完库存的环形词及其旋转类。查询还要求前缀计数和字典序规范词。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain directed edge multiplicities. Count circular words that use the exact inventory and their rotation classes, and answer prefix-count and canonical-word queries.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities

根据有向边的使用次数统计合法环形词、旋转等价类与前缀完成数，并查询规范词。

### 本地自测

在当前目录实现 `euler.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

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

<a id="spec-en"></a>

## 固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities

Count valid circular words, rotation classes, and prefix completions for prescribed directed edge multiplicities. Queries can also inspect the canonical word.

### Local testing

Implement `euler.py` and run:

```sh
python -B -m unittest discover -s public_tests -v
```

The package contains 16 public test scenarios. See the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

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
