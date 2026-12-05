# 压缩持久化序列的区间查询

**Range Queries on Compressed Persistent Sequences**

## 作答与判分 / Submission and grading

1. 在 `workspace/loom.py` 中作答。 / Implement your answer in `workspace/loom.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 7 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 7 public subproblems, each run independently under the common formats and constraints below.

### 1. 共享版本仍可读取 / Preserve aliases through edits and deletion

把 [1,2,3] 与自身拼接，对新序列的 [1,5) 写入局部等差式 8+3i，再删除原版本。对比编辑前后两个版本。

Concatenate [1,2,3] with itself, replace [1,5) with the local progression 8+3i, and drop the original handle. Query both surviving versions.

### 2. 空区间和版本号 / Handle empty edits and version IDs

建立空序列，反转空区间，删除第一版，再切出空区间并查询。

Create an empty sequence, reverse an empty slice, drop version 1 and slice and query an empty range again.

### 3. 超长重复上的等差修改 / Edit a progression over a huge repeat

将单值 7 重复 2⁵⁵ 次，按下标写入 1+2i，反转后查询首尾及编辑前的版本。

Repeat 7 a total of 2⁵⁵ times, write 1+2i and query endpoints after reversal and before editing.

### 4. 局部下标与反转 / Use local coordinates and preserve snapshots

对 [2,5,7] 的 [1,3) 施加 2x+3+4i，再反转，并分别查询三个版本。

Apply 2x+3+4i to [1,3) in [2,5,7], reverse it, then query all three versions.

### 5. 重叠自拼接 / Splice overlapping slices from one version

在 [1,2,3,4] 中把 [1,3) 替换为同一旧版的 [0,3)，同时检查旧版本。

Replace [1,3) in [1,2,3,4] with [0,3) from the same old version and query both versions.

### 6. 持续输入时立即回应 / Respond before EOF

写入一条 new 命令后保持 stdin 打开，5 秒内读到 {"v":1,"n":1}，随后 EOF 正常退出。

Keep stdin open after new and receive {"v":1,"n":1} within five seconds. Finish cleanly at EOF.

### 7. 逐行重放序列样例 / Replay the sequence example

按 workspace/samples/demo.ndjson 执行命令，每条结果与同目录预期输出一致。

Process workspace/samples/demo.ndjson and match the paired expected output line by line.

[中文](#中文) · [English](#english)

## 中文

维护支持拼接、反转、裁剪和重复的不可变序列版本。对可能极长的虚拟序列回答点值和区间摘要。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 7 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 20 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain immutable sequence versions under concatenation, reversal, slicing, and repetition. Answer point and range-summary queries on potentially enormous virtual sequences.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 7 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 20 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 压缩持久化序列的区间查询 / Range Queries on Compressed Persistent Sequences

实现单文件 `loom.py`：一个维护超长整数序列和分支版本的流式进程。序列可以通过重复与引用增长到 **2^60 个元素**；后续编辑必须保持所有旧版本不变。不能把虚拟序列展开成数组。

本题没有要求使用特定数据结构。你的目标是同时满足下面的语义、协议和资源限制。

### 1. 运行环境

测试环境为 Windows 与 CPython 3.14.2。实现须集中在 `loom.py`，只使用 Python 标准库。除正常导入标准库和读取本程序外，不得读取其他文件、创建持久化文件、联网或启动子进程。

stdin、stdout 为 UTF-8 NDJSON，每行一个 JSON 对象，换行必须是 LF。stdout 只输出协议响应；对象成员顺序、分隔空格不影响判定。每读一个命令，必须立即输出并 flush **一个**响应，不能等 EOF 再回答。输入可能在收到上一条响应后才继续产生。EOF 正常退出，返回码 0；stderr 应为空。

输入保证是合法 JSON，且所有类型、版本引用、范围和规模均符合本规范；不考察无效输入的错误处理。JSON 数字均为整数，不使用布尔值冒充整数。不要把大整数转换成浮点数。

### 2. 数值、版本与坐标

模数 `P = 1000000007`；哈希基数 `B = 911382323`。

序列元素始终为 `[0,P)` 中的整数。初始值和变换系数是有符号 64 位整数（含两端），其运算结果取数学意义的非负模 P。

启动时只有版本 **0**，它是空序列，永久存在。每执行一次创建版本的命令，分配下一个整数版本号，从 1 开始严格递增，永不复用；即使操作结果为空、内容不变或仅引用旧内容，也必须分配新号。

所有旧版本不可变。一个版本可以引用同一个旧版本多次，也可以把自己的片段插入自己；任何引用都代表该命令开始时的值。`drop` 只移除一个版本句柄，不能破坏其他版本共享的内容。

范围均为 **0 起始、左闭右开 `[l,r)`**，保证 `0 <= l <= r <= n`。空范围、整段范围、末端空范围均合法。`at` 保证 `0 <= i < n`。长度和坐标是普通整数，不对 P 取模。

### 3. 创建版本的命令

以下命令统一响应 `{"v":新版本号,"n":结果长度}`，且不改变其输入版本。

| 输入 | 结果 |
|---|---|
| `{"op":"new","values":[x0,x1,...]}` | 给定元素分别模 P 后组成的新序列；允许空列表 |
| `{"op":"concat","left":u,"right":v}` | 版本 u 的全部元素，紧接版本 v 的全部元素；允许 u=v |
| `{"op":"repeat","v":v,"times":k}` | 版本 v 首尾连接 k 次；k=0 或 v 为空时结果为空 |
| `{"op":"slice","v":v,"l":l,"r":r}` | 版本 v 的子序列 `[l,r)` |
| `{"op":"splice","v":v,"l":l,"r":r,"src":u,"sl":a,"sr":b}` | 把 v 的 `[l,r)` 替换成 u 的 `[a,b)`；其余元素保持顺序；允许 u=v 且区间重叠 |
| `{"op":"reverse","v":v,"l":l,"r":r}` | 只反转 v 的 `[l,r)` |
| `{"op":"edit","v":v,"l":l,"r":r,"a":a,"b":b,"c":c}` | 对该范围原有的第 j 个元素执行 `y[j]=(a*x[j]+b+c*j) mod P`，范围外不变 |

`edit` 的 j 从所选区间的左端重新从 0 计数，与该区间在整个版本中的位置无关。变换在执行时得到固定数值；后续剪贴、复制、反转只移动这些数值，**不会按新坐标重新执行旧变换**。

例如 `[2,5,7]` 对 `[1,3)` 做 a=2,b=3,c=4，结果是 `[2,13,21]`；再整体反转得到 `[21,13,2]`。原版本仍是 `[2,5,7]`。

自我剪贴示例：v=`[1,2,3,4]`，`splice(v,1,3,src=v,sl=0,sr=3)` 的结果是 `[1,1,2,3,4]`。源是编辑前的完整版本。

### 4. 查询与释放

#### `{"op":"at","v":v,"i":i}`

响应 `{"value":该位置元素}`。

#### `{"op":"query","v":v,"l":l,"r":r}`

设所选子序列为 x[0..m-1]，响应中必须恰有以下六个成员：

```text
{"n":m,
 "sum":       sum(x[j]) mod P,
 "square":    sum(x[j]*x[j]) mod P,
 "moment":    sum(j*x[j]) mod P,
 "forward":   sum(x[j]*B^j) mod P,
 "backward":  sum(x[j]*B^(m-1-j)) mod P}
```

所有求和均遍历 `j=0..m-1`；这里的 j 也相对于**所查询的子序列**从 0 开始。空区间响应为 `{"n":0,"sum":0,"square":0,"moment":0,"forward":0,"backward":0}`。

查询只要求按公式输出这些哈希值，无需额外判定两段序列是否精确相等。

#### `{"op":"drop","v":v}`

移除活动版本 v，响应 `{"ok":true}`；不分配新版本号。不会要求 drop 0、重复 drop 或在之后使用已 drop 的版本。即使内容等价，其他版本也仍然有效。允许利用释放回收内存。

### 5. 输入规模与验收边界

- 每个独立进程最多 60,000 条命令。
- 单条 new 最多 4,096 个元素；一个进程所有 new 的元素数之和最多 100,000。
- 同时活动版本最多 12,000 个，包含版本 0；创建的版本总数可更多。
- 所有版本长度均不超过 2^60。repeat 的 k 在 `[0,2^60]`，并保证结果长度不超限。
- 进程峰值工作集上限为 **512 MiB**。每个场景限时 **20 秒**，包含解释器启动、输入输出与命令处理。流式交互场景中每个响应最多等待 5 秒。
- 压力场景包括大量存活的分支版本、重复引用同一大段内容、持续剪贴形成的碎片、交错反转与位置相关变换、很深的编辑历史、以及大量创建后释放的版本。

只维护一个可变副本、不正确地传播坐标变换、错误处理共享节点、按虚拟长度循环、只在 EOF 后计算、或永久保留已释放的全部历史，均可能无法完成这些场景。实现方式由你决定；公开测试仅提供基本反馈。

### 公开测试

在本题目录完成 `loom.py` 后运行以下命令。

```text
python -B -m unittest discover -s public_tests -v
```

样例输入和对应输出位于 [samples](workspace/samples/)。

<a id="spec-en"></a>

## 压缩持久化序列的区间查询 / Range Queries on Compressed Persistent Sequences

Implement `loom.py` as a streaming process that maintains branches of persistent integer sequences. References and repetitions can give a sequence up to 2^60 elements. Updates must preserve older versions. The limits rule out expanding the whole virtual sequence into an array. Any data structure that meets the contract is allowed.

### 1. Environment and protocol

The test environment is Windows with CPython 3.14.2. Use the Python standard library and a single file, `loom.py`. Apart from normal imports and reading that same file, the program cannot read other files, write persistent state, use the network, or launch subprocesses.

Input and output are UTF-8 NDJSON, one JSON object per LF-terminated line. Standard output contains only responses. Field order and whitespace do not affect judging. Emit and flush exactly one response immediately after each command. The next input may wait for this response. Exit normally with status 0 at EOF and leave stderr empty.

All JSON inputs, types, version references, ranges, and sizes conform to the specification. JSON numbers are integers, never Booleans. Preserve large integers exactly.

### 2. Values, versions, and coordinates

The modulus is `P = 1000000007` and the hash base is `B = 911382323`. Elements lie in `[0,P)`. Initial values and update coefficients are signed 64-bit integers. Reduce computed values to their nonnegative residues.

Version 0 exists at startup, is empty, and remains active. Each version-creating command assigns the next strictly increasing integer ID, starting at 1. IDs are never reused. Assign a new ID even if the result is empty, unchanged, or entirely references another version.

Old versions are immutable. A command can refer to the same version multiple times or splice a slice of a version into itself. All such references use values at command start. Dropping a handle does not invalidate data shared by other versions.

Indices are zero-based and ranges are half-open `[l,r)` with `0 <= l <= r <= n`. Empty ranges, the whole range, and the empty range at the end are valid. A point query guarantees `0 <= i < n`. Lengths and indices are exact integers without reduction modulo P.

### 3. Version-creating commands

Each command below returns `{"v":version_id,"n":result_length}` and preserves its input versions.

| Input | Result |
| --- | --- |
| `{"op":"new","values":[x0,x1,...]}` | A sequence of these values reduced modulo P. The list may be empty. |
| `{"op":"concat","left":u,"right":v}` | Version u followed by version v. The input versions may be the same. |
| `{"op":"repeat","v":v,"times":k}` | The concatenation of k copies of v. An empty v or k=0 yields an empty version. |
| `{"op":"slice","v":v,"l":l,"r":r}` | The subsequence `[l,r)` of v. |
| `{"op":"splice","v":v,"l":l,"r":r,"src":u,"sl":a,"sr":b}` | Replace `[l,r)` of v with `[a,b)` of u, preserving the order of the unaffected elements. The source and destination may be the same, with overlapping ranges. |
| `{"op":"reverse","v":v,"l":l,"r":r}` | Reverse only `[l,r)` of v. |
| `{"op":"edit","v":v,"l":l,"r":r,"a":a,"b":b,"c":c}` | Update the j-th element inside the range to `y[j]=(a*x[j]+b+c*j) mod P`. Other elements are unchanged. |

In an edit, j starts at 0 at the selected range's left endpoint. Later splices, copies, and reversals move the resulting values without reevaluating any older transform at the new coordinates.

For `[2,5,7]`, edit `[1,3)` with a=2, b=3, c=4 to get `[2,13,21]`. Reverse the whole result to get `[21,13,2]`. The original remains `[2,5,7]`.

For v=`[1,2,3,4]`, `splice(v,1,3,src=v,sl=0,sr=3)` gives `[1,1,2,3,4]`. The source is the complete pre-command version.

### 4. Queries and version removal

#### `{"op":"at","v":v,"i":i}`

Return `{"value":element}`.

#### `{"op":"query","v":v,"l":l,"r":r}`

Let x[0..m-1] be the selected subsequence. Return exactly these six fields:

```text
{"n":m,
 "sum":       sum(x[j]) mod P,
 "square":    sum(x[j]*x[j]) mod P,
 "moment":    sum(j*x[j]) mod P,
 "forward":   sum(x[j]*B^j) mod P,
 "backward":  sum(x[j]*B^(m-1-j)) mod P}
```

Each sum ranges over `j=0..m-1`, using coordinates relative to the queried subsequence. An empty range returns `{"n":0,"sum":0,"square":0,"moment":0,"forward":0,"backward":0}`. The hashes are defined by these formulas. Exact equality testing between segments is outside this query.

#### `{"op":"drop","v":v}`

Drop the active version and return `{"ok":true}`. Do not allocate a new ID. Inputs never drop version 0, drop an ID twice, or refer to a dropped version again. Other versions remain valid even when their contents are identical. Unreferenced data may be reclaimed.

### 5. Input scale and resource limits

- At most 60,000 commands per process.
- A single `new` contains at most 4,096 elements. All `new` calls together contain at most 100,000 elements per process.
- At most 12,000 live versions, including version 0. More versions may be created over the lifetime.
- A version length cannot exceed 2^60. For `repeat`, `k∈[0,2^60]` and the result stays within that length bound.
- Peak working set is at most 512 MiB. Each scenario has a 20-second budget including startup, I/O, and command processing. A streamed response is due within 5 seconds.
- Stress inputs include many live branches, repeated references to a large segment, fragmentation from repeated splicing, interleaved reversals and position-dependent edits, deep histories, and many dropped versions.

Avoid scaling work with virtual sequence length and retaining inaccessible version history indefinitely. Handle shared nodes and coordinate changes correctly. Public tests give basic feedback.

### Public tests

Complete `loom.py` and run:

```text
python -B -m unittest discover -s public_tests -v
```

See [samples](workspace/samples/) for paired inputs and expected outputs.
