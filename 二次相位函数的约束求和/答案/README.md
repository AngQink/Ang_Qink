# 二次相位函数的约束求和 / Constrained Quadratic Phase Sums

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 区分振幅抵消和无解 / Separate cancellation from inconsistency

前一次有两个合法向量，1−1=0，最小见证仍是 0。第二次没有可行向量。

The first sum cancels to zero with two feasible vectors and minimum 0. The second system has no feasible vector.

### 2. 二次边的相位干涉 / Evaluate a quadratic edge

只有 11 的贡献是 −1，另外三项是 1，所以振幅为 2，最小见证为 00。

Only 11 contributes −1. The other three contribute 1; the sum is 2 and the minimum is 00.

### 3. 翻转变量后的相位 / Evaluate flipped phase

代入 1−x，得到相位 1 和 0。总和仍是 1+i。

Substitute 1−x. The phases are 1 and 0, with sum 1+i.

### 4. 整体相位修改 / Apply a global phase shift

两个向量本来各贡献 i，和为 2i。修改后各贡献 1，和为 2。

Each vector initially contributes i, giving 2i; afterward each contributes 1, giving 2.

### 5. 按题面位序选见证 / Use displayed bit order

解是 01、10，按输出顺序选 01。维数为 1，振幅为 2。

The vectors are 01 and 10. Compare displayed bits to obtain 01; dimension is one and amplitude two.

### 6. 奇线性相位求和 / Sum an odd linear phase

相位 0 和 1 分别贡献 1、i，和为 √2·ζ₈。最小见证是 0。

Add 1 and i to obtain √2·ζ₈. The least witness is 0.

### 7. 左右快照互换后的共轭 / Conjugate after swapping snapshots

左减右得到相位 x 或 −x。振幅分别为 1+i 和 1−i，对应八次单位根指数 1、7。

Subtract right from left to get x or −x. The amplitudes are 1+i and 1−i, with eighth-root indices 1 and 7.

### 8. 在线刷新查询结果 / Flush phase responses online

逐行处理并立即 flush。init 确认状态，ask 返回 Q(x)=x 的振幅 1+i。

Flush each result immediately. Acknowledge init and return amplitude 1+i for the query.

### 9. 逐条复算相位样例 / Replay the phase example

从当前相位和约束计算振幅；状态更新后再进入下一条查询。按样例验证相位、见证和幅度编码。

Use the current form and constraints for each sum, applying updates before later queries. Check phases, witnesses and amplitude encoding.

### 10. 快照与有符号增量边界 / Restore a snapshot across signed deltas

系数改为 2 时相消；恢复后 −2⁶³ 模 4 等于 0，故和为 1+i。最后 x=1 的相位为 0。

Coefficient 2 cancels the sum. After restore, −2⁶³ is zero modulo four and the sum stays 1+i. The final phase at x=1 is zero.

### 11. 交换两个变量 / Swap variables

交换后为 2x+y，按顺序得到相位 2 与 1。

The result is 2x+y, yielding phases 2 and 1 in order.

### 12. 异或代换产生二次项 / Keep the quadratic term in XOR substitution

保留 x+y−2xy 中的二次项。11 的相位为 0，四点总振幅为 2+2i。

Keep the term −2xy in x+y−2xy. At 11 the phase is zero, and the full amplitude is 2+2i.

### 13. 零变量的常数相位 / Evaluate a zero-variable form

只有一个空向量，维数 0，相位 3 的贡献是 −i。

There is one empty vector of dimension zero. Phase 3 contributes −i.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将二次式表示为模 4 的常数和线性系数，加上一张二次项为 2 的对称邻接位图。换元必须保留模 4 进位。例如 `a xor b = a + b - 2ab (mod 4)`，奇数系数的线性项会因此产生二次项。快照复制可变系数和邻接数据。
2. 对约束做 GF(2) 消元，按最高位选主元；零行右侧为 1 表示无解。将主元替换进二次式。将自由位设为 0，再从低位向高位求主元，得到按题目位序比较的最小可行向量。
3. 逐步对自由变量求和。奇数线性系数给出一个 `1+i` 或 `1-i` 型因子，邻居奇偶性对余式产生符号及二次项修正。偶数系数则得到倍数或奇偶约束。没有自由变量后，用 2 的平方根幂次与八次单位根指数表示结果。有可行解但振幅相消为零，与无可行解是两种不同输出。

## English

### Solution

1. Represent the form with a constant and linear coefficients modulo 4, plus symmetric bitsets for terms with quadratic coefficient 2. Keep modulo-4 carries during substitution. For instance, `a xor b = a + b - 2ab (mod 4)`, so an odd linear coefficient can generate a quadratic term. Clone mutable coefficients and adjacency data when saving a snapshot.
2. Eliminate constraints over GF(2), taking the highest set bit as pivot. A zero row with right-hand side 1 is infeasible. Substitute each pivot into the quadratic form. Set free bits to zero and solve pivots from low to high to obtain the lexicographically first feasible vector under the specified order.
3. Sum out free variables one at a time. An odd linear coefficient yields a factor of the form `1+i` or `1-i`, with phase and quadratic corrections determined by the parity of neighboring bits. An even coefficient yields a multiplicative factor or a parity constraint. With no free variables left, encode the result using a power of the square root of 2 and an eighth root of unity. A feasible sum can cancel to zero, which differs from infeasibility.

[完整解答 / Solution](phase.py)
