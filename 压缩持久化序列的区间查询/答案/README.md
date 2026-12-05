# 压缩持久化序列的区间查询 / Range Queries on Compressed Persistent Sequences

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 共享版本仍可读取 / Preserve aliases through edits and deletion

拼接的两个引用仍指向持久化节点。写入覆盖区间得到 [1,8,11,14,17,3]；编辑前仍是 [1,2,3,1,2,3]。删除只移除版本句柄。

Path-copy the edited portion. The new sequence is [1,8,11,14,17,3], while the previous concatenation stays [1,2,3,1,2,3]. Dropping a handle leaves shared nodes reachable.

### 2. 空区间和版本号 / Handle empty edits and version IDs

反转和切片仍分别产生 v=2、v=3，长度均为 0。空查询使用统计量的零元，删除 v=1 不影响 v=2。

Give the reverse and slice fresh IDs 2 and 3 with length zero. An empty query returns neutral statistics; dropping v=1 leaves v=2 available.

### 3. 超长重复上的等差修改 / Edit a progression over a huge repeat

重复节点记录计数，标签记录局部线性式。反转把索引 i 映射到 2⁵⁵−1−i；首项是修改后末项，末项是 1，旧版仍是 7。

Use a repeat node and a local affine tag. Reversal maps i to 2⁵⁵−1−i, so its first value is the edited last value, its last is 1, and the old value remains 7.

### 4. 局部下标与反转 / Use local coordinates and preserve snapshots

i 从编辑区间的左端 0 开始，得到 [2,13,21]。反转版为 [21,13,2]，第一版保留 [2,5,7]。

Use i=0 at the edited interval's left endpoint. The edit gives [2,13,21], reversal gives [21,13,2], and the original stays [2,5,7].

### 5. 重叠自拼接 / Splice overlapping slices from one version

先从原版本截取 [1,2,3]，再与目标前缀和后缀拼接，结果为 [1,1,2,3,4]。

Read the source slice [1,2,3] from the old root, then concatenate it with the target prefix and suffix to obtain [1,1,2,3,4].

### 6. 持续输入时立即回应 / Respond before EOF

用逐行读取、逐行写入并 flush 的循环。版本创建后立即发送元数据，EOF 时退出 0 并保持 stderr 为空。

Use a line-by-line loop and flush each reply. Send version metadata immediately, then exit zero with empty stderr at EOF.

### 7. 逐行重放序列样例 / Replay the sequence example

每条修改从指定旧版本取根并产生新句柄。查询把截取片段的聚合量转为题面输出，整段输出按样例逐行核对。

Begin each edit from its chosen version and create a new handle. Convert the queried slice aggregates into the required fields and compare every reply with the sample.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 用持久化平衡二叉绳保存序列。每个节点记录虚拟长度和区间摘要，两个子树拼接时根据左侧长度移动右侧的下标权重。区间积累中要区分全局位置与区间相对位置。
2. 通过路径复制实现裁剪、拼接和版本更新，将反转与仿射变换作为惰性标记组合。下推反转时交换子树并重新解释坐标，组合变换时保留跨子树的下标偏移。
3. 重复使用二进制倍增拼接，共享已有子树。点查询按长度下降，区间查询尽量用整棵子树的摘要。释放只从版本表移除该版本，其他版本共享的节点继续有效。运行量由树高和实际访问节点决定。

## English

### Solution

1. Use a persistent balanced binary rope. Store virtual length and range aggregates at every node. When joining two subtrees, offset the right subtree's index weights by the left subtree's length. Keep global coordinates distinct from range-relative positions.
2. Use path copying for slicing, concatenation, and version updates. Compose reversals and affine transforms lazily. Pushing a reversal swaps the children and reinterprets coordinates. Composing transforms must preserve index offsets across children.
3. Build repetitions by binary doubling with shared subtrees. Descend by length for point queries and reuse aggregate data on complete subtrees for ranges. Dropping a version removes only its table entry, leaving shared nodes alive. Work depends on tree height and the nodes visited.

[完整解答 / Solution](loom.py)
