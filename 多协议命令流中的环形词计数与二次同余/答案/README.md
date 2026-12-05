# 多协议命令流中的环形词计数与二次同余 / Circular Word Counting and Quadratic Congruences in a Multiplexed Stream

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 四种协议各自产生正确结果 / Produce independent results across four modules

二次目标 5 无解，Euler 词数零余数但有一项链，文法 b 成本 0 且唯一，镜像余数 1 无词。分别计算这些结果。

The quadratic target five is impossible, Euler has a zero word residue with one necklace, grammar derives b uniquely at cost zero, and mirror residue one yields no words.

[预期输出 / Expected output](../题目/workspace/samples/sample_00.expected.ndjson)

### 2. 二次更新与循环更新独立处理 / Keep quadratic and edge updates independent

Euler 增广后有 3 个词、一条项链。二次项修改和重复存档后目标 7 仍无解，文法的存档不参与这两项计算。

Euler finds three words and one necklace after its cycle edit. Quadratic target seven remains impossible after its update and repeated saves; grammar snapshots do not affect either.

[预期输出 / Expected output](../题目/workspace/samples/sample_01.expected.ndjson)

### 3. 镜像边变动与二次恢复 / Apply mirror edits and restore the quadratic state

镜像先有两词一手链，边更新后下一次查询无词。二次恢复后目标 5 恰有一解；Euler 的零词余数仍代表一项链。

Mirror starts with two words and one bracelet and later yields none. Restored quadratic target five has one solution; Euler still has one necklace despite a zero word residue.

[预期输出 / Expected output](../题目/workspace/samples/sample_02.expected.ndjson)

### 4. 二次常数修改后可行计数 / Recount after changing a quadratic constant

文法不能生成 a 与 ab。镜像各数为 1，二次常数修改后目标 0 有 2 解，Euler 查询仍可行且有一项链。

Grammar cannot derive a or ab. Mirror counts one of each kind, changed quadratic target zero has two solutions, and Euler remains feasible with one necklace.

[预期输出 / Expected output](../题目/workspace/samples/sample_03.expected.ndjson)

### 5. 恢复边状态后继续其他查询 / Restore edge state and continue other queries

Euler load 后得到三词一项链。镜像库存更新后独立得到 2、4、2；二次常量更新后目标 0 有两解。

Euler load gives three words and one necklace. Updated mirror weights give 2,4,2, and updated quadratic constant gives two solutions for target zero.

[预期输出 / Expected output](../题目/workspace/samples/sample_04.expected.ndjson)

### 6. 多次存档与精确同余计数 / Keep snapshots independent across modules

各前缀的存档独立。Euler 得 7 个词、4 项链；二次线性更新后的目标 1 有且仅有一解。

Snapshots are independent by prefix. Euler returns seven words and four necklaces; the quadratic linear edit leaves exactly one solution for target one.

[预期输出 / Expected output](../题目/workspace/samples/sample_05.expected.ndjson)

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 对每行命令拆分模块命名空间，保留四套独立状态和可重用的预计算。新增的二次同余模块不要复用环形词的计数模数，因为它的结果是精确整数。
2. 二次同余先消去锁定位，再对余下二次式做保持可逆的块分解，用指数和计数。需要见证时按题目位序逐位固定，调用计数判断是否仍可完成。其他模块沿用图表、Euler 计数、转移矩阵三套方法。
3. 特别核对多个模块同号快照与锁定位边界。返回见证前应验证它满足原式与锁定位。查询失败不得污染任一模块状态。

## English

### Solution

1. Split each command into namespace and operation. Maintain four independent states and their reusable preprocessing. The quadratic-congruence module returns exact integers, so it must not reuse a circular-word counting modulus.
2. Eliminate locked bits in the quadratic congruence, decompose the remaining form by invertible transformations, and count with exponential sums. For a witness, fix bits in the prescribed order and use the counter to check extendibility. The other modules retain their chart, Euler-counting, and transfer-matrix algorithms.
3. Check reused snapshot numbers across modules and boundary cases for locked bits. Validate witnesses against the original equation and locks. A failed query must not corrupt any module state.

[完整解答 / Solution](quad.py)
