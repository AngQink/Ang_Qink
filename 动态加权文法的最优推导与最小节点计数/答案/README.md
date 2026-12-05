# 动态加权文法的最优推导与最小节点计数 / Optimal and Minimum-Node Derivations in a Dynamic Weighted Grammar

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 最小节点树中的重复孩子 / Count repeated children in minimum-size trees

最小树为 1 根加 2 叶，节点数 3。两叶分别选规则 1 或 2，给出四种方案，模 6 仍为 4。

Every optimum has one root and two leaves. Independent leaf choices give four trees modulo six, and the witness has three nodes.

### 2. 选左梳形见证 / Select the left comb

两棵树同价同大。左梳第二个编号 1 更小，先序为 [1,1,99,99,99]。

Both trees tie in cost and size. The left comb wins on its second ID 1, yielding [1,1,99,99,99].

### 3. 选右梳形见证 / Select the right comb

两棵树中右梳第二号 2 更小，序列为 [9,2,9,2,2]，第六个位置返回 null。

The right comb wins at its second ID 2, giving [9,2,9,2,2]. The sixth position is null.

### 4. 压缩巨大空串推导树 / Compress a huge epsilon tree

共享相同子树，递推 1+2N 得 2²⁴−1 个节点。用子树大小跳到目标位置，首尾编号为 0 和 23。

Share subtrees and use 1+2N to obtain 2²⁴−1 nodes. Skip entire subtrees by size; the first and last IDs are 0 and 23.

### 5. 较长的最优树也计数 / Count longer optimal trees

两棵同为费用最优，计数模 2 为零，仍可行；见证只选节点较少的规则 10。

Both are counted, giving zero modulo two while feasible. Only the shorter rule-10 tree is the witness.

### 6. 重复孩子独立计数 / Count repeated children independently

两个位置各自选择，共四棵树。最小见证按先序取 [9,1,1]，哈希包含两份叶哈希。

Independent choices give four trees. The minimum preorder is [9,1,1]; hash both leaf occurrences.

### 7. 大费用和无符号编号哈希 / Use exact costs and unsigned hash IDs

成本为 3(2⁶³−1)，用精确整数。叶编号用四字节无符号小端编码，按孩子顺序合成根哈希。

The exact cost is 3(2⁶³−1). Encode IDs as four unsigned little-endian bytes and combine child digests in order.

### 8. 从无限最优树中选最短见证 / Find a shortest witness among infinitely many optima

循环可反复插入，最优成本仍为 3，因此 infinite=true、ways=null。最小见证仅含规则 7。

Arbitrarily many loops preserve cost three, giving infinite=true and ways=null. The smallest witness is rule 7 alone.

### 9. 节点数优先于编号 / Prioritize node count over IDs

两棵树都计数。比较见证时先看节点数，单节点规则 100 胜出。

Count both trees. The witness minimizes node count first, so choose rule 100.

### 10. 按数值比较规则号 / Compare rule IDs numerically

共两个最优解。数字 2 更小，见证首号为 2。

Count two optima and choose ID 2 because it is numerically smaller.

### 11. 正代价循环不进入最优推导 / Exclude positive-cost loops

多绕一次都会增加费用。直接终结是唯一最优，费用 3。

Each loop adds cost. Direct termination is the unique optimum, of cost three.

### 12. 在线刷新文法输出 / Flush online grammar replies

初始化后确认，parse 的见证首号为 9。每条立即 flush，EOF 后正常退出。

Acknowledge initialization and return rule 9 at the first witness position. Flush each reply and exit cleanly.

### 13. 重放加权文法样例 / Replay the weighted grammar sample

在启用规则上计算最小代价和方案数，再根据树大小、先序规则号选见证。修改后的查询使用当前状态。

Compute costs and counts over enabled rules, then choose a witness by size and preorder IDs. Later queries use the updated state.

### 14. 禁用规则改权后恢复快照 / Restore a disabled rule's weight and flag

禁用后无解，启用后成本 7，恢复快照还原开关和成本，最后为 0。

The disabled state is infeasible, reenable gives cost seven, and restoring the snapshot brings back cost zero and the original flag.

### 15. 只有循环时无推导 / Reject an unproductive cycle

没有产生有限叶子的规则，递推无法启动，结果不可行。

No rule provides a finite leaf. There is no finite derivation, so the query is infeasible.

### 16. 目标之外的免费循环不影响计数 / Ignore free cycles outside the goal

从 A 的费用最优产生式出发，不会访问无关符号，只有一棵最优树。

The optimal derivation reachable from A never visits the other symbol. There is one finite optimum.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 用非终结符和目标串区间作为图表项目。以代价与节点数为字典序键传播最优候选。处理产生空串的规则时，两端点都是有效切分，而且二元规则的两个相同子项仍是两个独立选择。
2. 对所有最低代价推导的计数只限制代价，故相关零代价循环可以产生无穷多棵树。最少节点计数额外限制节点数，沿该子图每步规模严格下降，可以用动态规划求有限计数。
3. 规范见证在最小代价且最小节点的候选中按规则与子树顺序选择。将见证树压缩为 DAG，大树的指定位置也可通过子树大小快速访问。模意义下计数为零时仍可能存在可行树。

## English

### Solution

1. Index chart items by nonterminal and target span. Propagate candidates using the lexicographic key of cost and node count. Nullable rules make both endpoint splits valid, and two identical child items still represent two independent choices.
2. Counting every minimum-cost derivation constrains only cost, so a relevant zero-cost cycle can produce infinitely many trees. The minimum-node count also constrains size. Size decreases strictly along those dependencies, permitting finite dynamic-programming counts.
3. Choose the canonical witness from the minimum-cost, minimum-node candidates using the rule and subtree order. Represent witnesses as a DAG so subtree sizes permit indexed access into very large trees. A count of zero modulo the modulus can still describe feasible trees.

[完整解答 / Solution](ink.py)
