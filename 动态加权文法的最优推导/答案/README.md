# 动态加权文法的最优推导 / Optimal Derivations in a Dynamic Weighted Grammar

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 选左梳形见证 / Select the left comb

两棵树同价同大。左梳第二个编号 1 更小，先序为 [1,1,99,99,99]。

Both trees tie in cost and size. The left comb wins on its second ID 1, yielding [1,1,99,99,99].

### 2. 选右梳形见证 / Select the right comb

两棵树中右梳第二号 2 更小，序列为 [9,2,9,2,2]，第六个位置返回 null。

The right comb wins at its second ID 2, giving [9,2,9,2,2]. The sixth position is null.

### 3. 压缩巨大空串推导树 / Compress a huge epsilon tree

共享相同子树，递推 1+2N 得 2²⁴−1 个节点。用子树大小跳到目标位置，首尾编号为 0 和 23。

Share subtrees and use 1+2N to obtain 2²⁴−1 nodes. Skip entire subtrees by size; the first and last IDs are 0 and 23.

### 4. 较长的最优树也计数 / Count longer optimal trees

两棵同为费用最优，计数模 2 为零，仍可行；见证只选节点较少的规则 10。

Both are counted, giving zero modulo two while feasible. Only the shorter rule-10 tree is the witness.

### 5. 重复孩子独立计数 / Count repeated children independently

两个位置各自选择，共四棵树。最小见证按先序取 [9,1,1]，哈希包含两份叶哈希。

Independent choices give four trees. The minimum preorder is [9,1,1]; hash both leaf occurrences.

### 6. 大费用和无符号编号哈希 / Use exact costs and unsigned hash IDs

成本为 3(2⁶³−1)，用精确整数。叶编号用四字节无符号小端编码，按孩子顺序合成根哈希。

The exact cost is 3(2⁶³−1). Encode IDs as four unsigned little-endian bytes and combine child digests in order.

### 7. 从无限最优树中选最短见证 / Find a shortest witness among infinitely many optima

循环可反复插入，最优成本仍为 3，因此 infinite=true、ways=null。最小见证仅含规则 7。

Arbitrarily many loops preserve cost three, giving infinite=true and ways=null. The smallest witness is rule 7 alone.

### 8. 节点数优先于编号 / Prioritize node count over IDs

两棵树都计数。比较见证时先看节点数，单节点规则 100 胜出。

Count both trees. The witness minimizes node count first, so choose rule 100.

### 9. 按数值比较规则号 / Compare rule IDs numerically

共两个最优解。数字 2 更小，见证首号为 2。

Count two optima and choose ID 2 because it is numerically smaller.

### 10. 正代价循环不进入最优推导 / Exclude positive-cost loops

多绕一次都会增加费用。直接终结是唯一最优，费用 3。

Each loop adds cost. Direct termination is the unique optimum, of cost three.

### 11. 在线刷新文法输出 / Flush online grammar replies

初始化后确认，parse 的见证首号为 9。每条立即 flush，EOF 后正常退出。

Acknowledge initialization and return rule 9 at the first witness position. Flush each reply and exit cleanly.

### 12. 重放加权文法样例 / Replay the weighted grammar sample

在启用规则上计算最小代价和方案数，再根据树大小、先序规则号选见证。修改后的查询使用当前状态。

Compute costs and counts over enabled rules, then choose a witness by size and preorder IDs. Later queries use the updated state.

### 13. 禁用规则改权后恢复快照 / Restore a disabled rule's weight and flag

禁用后无解，启用后成本 7，恢复快照还原开关和成本，最后为 0。

The disabled state is infeasible, reenable gives cost seven, and restoring the snapshot brings back cost zero and the original flag.

### 14. 只有循环时无推导 / Reject an unproductive cycle

没有产生有限叶子的规则，递推无法启动，结果不可行。

No rule provides a finite leaf. There is no finite derivation, so the query is infeasible.

### 15. 目标之外的免费循环不影响计数 / Ignore free cycles outside the goal

从 A 的费用最优产生式出发，不会访问无关符号，只有一棵最优树。

The optimal derivation reachable from A never visits the other symbol. There is one finite optimum.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 把项目 `(A, i, j)` 表示为非终结符 A 推导目标子串 `[i,j)`。终结和空产生式给出基础项目。二元规则枚举所有切分，切分可在端点以容纳空串推导。超边非负权，按最小代价传播。
2. 从目标出发只保留达到最优代价的依赖。可达的循环可重复展开，得到无限多棵最优树。无环时按拓扑顺序累加，二元边乘两个子结果，重复规则按各自标识计数。
3. 在最优代价的边上再最小化节点数，按题目规定消解同长见证。将相同结构共享为 DAG，用整棵子树大小跳过节点以回答见证索引和摘要。主要成本取决于文法规则数和可用区间切分数。

## English

### Solution

1. Represent a chart item `(A, i, j)` as nonterminal A deriving the target substring `[i,j)`. Terminal and epsilon productions provide base items. A binary rule considers every split, including endpoints for nullable children. Propagate minimum costs on the resulting nonnegative hypergraph.
2. From the target, retain only dependencies that realize its minimum cost. A reachable cycle permits arbitrarily many optimal expansions. If the reachable graph is acyclic, accumulate counts in topological order, multiplying the child counts on binary edges and counting distinct rule identifiers separately.
3. Among minimum-cost edges, minimize witness size and apply the prescribed tie-break. Share repeated witness structures as a DAG, using subtree sizes to skip nodes for witness indexing and digests. The main cost comes from the number of rules and the available chart splits.

[完整解答 / Solution](ink.py)
