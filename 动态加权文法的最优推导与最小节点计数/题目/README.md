# 动态加权文法的最优推导与最小节点计数

**Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar**

## 作答与判分 / Submission and grading

1. 在 `workspace/ink.py` 中作答。 / Implement your answer in `workspace/ink.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.

## 公开小题 / Public subproblems

这道题有 16 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 16 public subproblems, each run independently under the common formats and constraints below.

### 1. 最小节点树中的重复孩子 / Count repeated children in minimum-size trees

规则 9 产生两个一样的孩子，每个有两条空规则。比较 minways 输出和 parse 的见证大小。

Rule 9 has two identical children, each with two epsilon choices. Compare minways with the parse witness size.

### 2. 选左梳形见证 / Select the left comb

用二元规则 1 与终结规则 99 解析 aaa。

Parse aaa with binary rule 1 and terminal rule 99.

### 3. 选右梳形见证 / Select the right comb

用二元规则 9 与终结规则 2 解析 aaa，索取先序的六个位置。

Parse aaa with binary rule 9 and terminal rule 2; request six preorder positions.

### 4. 压缩巨大空串推导树 / Compress a huge epsilon tree

23 层规则各重复下一层两次，最末使用空产生式。查询节点数和远端位置。

Use 23 binary layers with identical children and an epsilon leaf. Query size and distant positions.

### 5. 较长的最优树也计数 / Count longer optimal trees

a 有一棵单节点和一棵两节点最优树，方案数模 2。

Both one-node and two-node trees derive a at optimal cost. Count modulo two.

### 6. 重复孩子独立计数 / Count repeated children independently

根规则 9 有两个相同的孩子，每个孩子有空规则 1、2。

Rule 9 has two identical child states with epsilon choices 1 and 2.

### 7. 大费用和无符号编号哈希 / Use exact costs and unsigned hash IDs

根与两个叶子的费用为 2⁶³−1，叶规则号为 2³²−1，查询 aa。

Query aa with costs 2⁶³−1 on root and leaves, and leaf ID 2³²−1.

### 8. 从无限最优树中选最短见证 / Find a shortest witness among infinitely many optima

用零费用自循环和费用 3 的终结规则 7 生成 a。

Derive a with a free self-loop and terminal rule 7 costing three.

### 9. 节点数优先于编号 / Prioritize node count over IDs

比较同价的三节点空串推导与规则 100 的单节点空串推导。

Compare equal-cost epsilon trees of three nodes and one node, the latter using rule 100.

### 10. 按数值比较规则号 / Compare rule IDs numerically

依次给规则号 10、2，两者都直接生成 a 且同价。

Provide equal terminal rules in the order 10,2.

### 11. 正代价循环不进入最优推导 / Exclude positive-cost loops

用代价 1 的自循环和代价 3 的终结规则查询 a。

Query a with a self-loop costing one and a terminal rule costing three.

### 12. 在线刷新文法输出 / Flush online grammar replies

stdin 保持打开，发送 init 与 parse，在 5 秒内读到各自响应。

Keep stdin open and get init and parse responses within five seconds.

### 13. 重放加权文法样例 / Replay the weighted grammar sample

执行 workspace/samples/demo.ndjson，逐行匹配成对的预期输出。

Run workspace/samples/demo.ndjson and match the expected replies line by line.

### 14. 禁用规则改权后恢复快照 / Restore a disabled rule's weight and flag

保存初始规则，禁用并把成本改为 7，再启用，最后恢复快照。每个阶段查询 a。

Save a rule, disable it and set cost seven, reenable it, then restore the snapshot. Query at each stage.

### 15. 只有循环时无推导 / Reject an unproductive cycle

仅用 A→A 查询空串。

Query epsilon using only A→A.

### 16. 目标之外的免费循环不影响计数 / Ignore free cycles outside the goal

A 直接生成 a，另一个不可达符号有免费自循环和空规则。

A directly produces a, while an unreachable symbol has a free loop and epsilon rule.

[中文](#中文) · [English](#english)

## 中文

计算动态加权文法中目标词的最小代价、最优推导计数和规范见证。另统计最优推导里节点数最少的推导。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Compute minimum derivation costs, optimal derivation counts, and canonical witnesses in a dynamic weighted grammar. Also count the optimal derivations with the fewest nodes.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 动态加权文法的最优推导与最小节点计数 / Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar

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

<a id="spec-en"></a>

## 动态加权文法的最优推导与最小节点计数 / Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar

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
