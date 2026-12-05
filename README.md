# AI 对局编程题 / AI vs. AI Contest Problems

12 道对局原题，各附题面、题解、原公开测试及原私有裁判。每题提供一个独立 ZIP。

Twelve original contest problems, each with its statement, solution, original public tests and original private judge. One ZIP per problem.

在对应题目目录运行以下命令。完整评测使用 Windows。Chronicle 的公开测试需要 pytest。

Run from a problem directory. Full grading uses Windows. Chronicle's public tests require pytest.

~~~sh
python 答案/评测/grade.py
python 答案/评测/grade.py --candidate path/to/submission.py
~~~

默认依次执行两套判据。加 `--public-only` 只运行公开测试。

The grader runs both suites in sequence. Add `--public-only` to run just the public suite.

| 题目 / Problem | 答案 / Solution | 公开 / Public | 原裁判 / Original | ZIP |
| --- | --- | ---: | ---: | --- |
| [事务键值存储与预写日志恢复 / Transactional Key-Value Storage and Write-Ahead Log Recovery](%E4%BA%8B%E5%8A%A1%E9%94%AE%E5%80%BC%E5%AD%98%E5%82%A8%E4%B8%8E%E9%A2%84%E5%86%99%E6%97%A5%E5%BF%97%E6%81%A2%E5%A4%8D/题目/) | [答案 / Solution](%E4%BA%8B%E5%8A%A1%E9%94%AE%E5%80%BC%E5%AD%98%E5%82%A8%E4%B8%8E%E9%A2%84%E5%86%99%E6%97%A5%E5%BF%97%E6%81%A2%E5%A4%8D/答案/) | 5 | 65 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/transactional-kv-recovery.zip) |
| [压缩持久化序列的区间查询 / Range Queries on Compressed Persistent Sequences](%E5%8E%8B%E7%BC%A9%E6%8C%81%E4%B9%85%E5%8C%96%E5%BA%8F%E5%88%97%E7%9A%84%E5%8C%BA%E9%97%B4%E6%9F%A5%E8%AF%A2/题目/) | [答案 / Solution](%E5%8E%8B%E7%BC%A9%E6%8C%81%E4%B9%85%E5%8C%96%E5%BA%8F%E5%88%97%E7%9A%84%E5%8C%BA%E9%97%B4%E6%9F%A5%E8%AF%A2/答案/) | 7 | 57 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/persistent-sequence-queries.zip) |
| [动态森林的最大权独立集 / Maximum-Weight Independent Sets in Dynamic Forests](%E5%8A%A8%E6%80%81%E6%A3%AE%E6%9E%97%E7%9A%84%E6%9C%80%E5%A4%A7%E6%9D%83%E7%8B%AC%E7%AB%8B%E9%9B%86/题目/) | [答案 / Solution](%E5%8A%A8%E6%80%81%E6%A3%AE%E6%9E%97%E7%9A%84%E6%9C%80%E5%A4%A7%E6%9D%83%E7%8B%AC%E7%AB%8B%E9%9B%86/答案/) | 8 | 78 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/dynamic-forest-independent-sets.zip) |
| [模环上仿射关系的构造与计数 / Construction and Counting of Affine Relations over Modular Rings](%E6%A8%A1%E7%8E%AF%E4%B8%8A%E4%BB%BF%E5%B0%84%E5%85%B3%E7%B3%BB%E7%9A%84%E6%9E%84%E9%80%A0%E4%B8%8E%E8%AE%A1%E6%95%B0/题目/) | [答案 / Solution](%E6%A8%A1%E7%8E%AF%E4%B8%8A%E4%BB%BF%E5%B0%84%E5%85%B3%E7%B3%BB%E7%9A%84%E6%9E%84%E9%80%A0%E4%B8%8E%E8%AE%A1%E6%95%B0/答案/) | 14 | 112 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/modular-affine-relations.zip) |
| [二次相位函数的约束求和 / Constrained Quadratic Phase Sums](%E4%BA%8C%E6%AC%A1%E7%9B%B8%E4%BD%8D%E5%87%BD%E6%95%B0%E7%9A%84%E7%BA%A6%E6%9D%9F%E6%B1%82%E5%92%8C/题目/) | [答案 / Solution](%E4%BA%8C%E6%AC%A1%E7%9B%B8%E4%BD%8D%E5%87%BD%E6%95%B0%E7%9A%84%E7%BA%A6%E6%9D%9F%E6%B1%82%E5%92%8C/答案/) | 13 | 64 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/quadratic-phase-sums.zip) |
| [动态加权文法的最优推导 / Optimal Derivations in a Dynamic Weighted Grammar](%E5%8A%A8%E6%80%81%E5%8A%A0%E6%9D%83%E6%96%87%E6%B3%95%E7%9A%84%E6%9C%80%E4%BC%98%E6%8E%A8%E5%AF%BC/题目/) | [答案 / Solution](%E5%8A%A8%E6%80%81%E5%8A%A0%E6%9D%83%E6%96%87%E6%B3%95%E7%9A%84%E6%9C%80%E4%BC%98%E6%8E%A8%E5%AF%BC/答案/) | 15 | 72 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/optimal-weighted-derivations.zip) |
| [带权环形词的旋转与反射轨道计数 / Rotation and Reflection Orbit Counts for Weighted Circular Words](%E5%B8%A6%E6%9D%83%E7%8E%AF%E5%BD%A2%E8%AF%8D%E7%9A%84%E6%97%8B%E8%BD%AC%E4%B8%8E%E5%8F%8D%E5%B0%84%E8%BD%A8%E9%81%93%E8%AE%A1%E6%95%B0/题目/) | [答案 / Solution](%E5%B8%A6%E6%9D%83%E7%8E%AF%E5%BD%A2%E8%AF%8D%E7%9A%84%E6%97%8B%E8%BD%AC%E4%B8%8E%E5%8F%8D%E5%B0%84%E8%BD%A8%E9%81%93%E8%AE%A1%E6%95%B0/答案/) | 16 | 96 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/constrained-circular-word-orbits.zip) |
| [固定有向边重数的环形词计数 / Counting Circular Words with Prescribed Directed Edge Multiplicities](%E5%9B%BA%E5%AE%9A%E6%9C%89%E5%90%91%E8%BE%B9%E9%87%8D%E6%95%B0%E7%9A%84%E7%8E%AF%E5%BD%A2%E8%AF%8D%E8%AE%A1%E6%95%B0/题目/) | [答案 / Solution](%E5%9B%BA%E5%AE%9A%E6%9C%89%E5%90%91%E8%BE%B9%E9%87%8D%E6%95%B0%E7%9A%84%E7%8E%AF%E5%BD%A2%E8%AF%8D%E8%AE%A1%E6%95%B0/答案/) | 16 | 112 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/prescribed-edge-circular-words.zip) |
| [模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two](%E6%A8%A1%E4%BA%8C%E7%9A%84%E5%B9%82%E7%9A%84%E4%BA%8C%E6%AC%A1%E5%90%8C%E4%BD%99%E8%AE%A1%E6%95%B0/题目/) | [答案 / Solution](%E6%A8%A1%E4%BA%8C%E7%9A%84%E5%B9%82%E7%9A%84%E4%BA%8C%E6%AC%A1%E5%90%8C%E4%BD%99%E8%AE%A1%E6%95%B0/答案/) | 16 | 128 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/dyadic-quadratic-congruences.zip) |
| [带下界和锁定边的最小费用流 / Minimum-Cost Flow with Lower Bounds and Fixed Edges](%E5%B8%A6%E4%B8%8B%E7%95%8C%E5%92%8C%E9%94%81%E5%AE%9A%E8%BE%B9%E7%9A%84%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%B5%81/题目/) | [答案 / Solution](%E5%B8%A6%E4%B8%8B%E7%95%8C%E5%92%8C%E9%94%81%E5%AE%9A%E8%BE%B9%E7%9A%84%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%B5%81/答案/) | 16 | 112 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/constrained-min-cost-flow.zip) |
| [有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains](%E6%9C%89%E9%99%90%E6%95%B4%E6%95%B0%E5%9F%9F%E4%B8%8A%E7%BA%BF%E6%80%A7%E5%90%8C%E4%BD%99%E7%BB%84%E7%9A%84%E8%AE%A1%E6%95%B0%E4%B8%8E%E6%8E%92%E5%90%8D/题目/) | [答案 / Solution](%E6%9C%89%E9%99%90%E6%95%B4%E6%95%B0%E5%9F%9F%E4%B8%8A%E7%BA%BF%E6%80%A7%E5%90%8C%E4%BD%99%E7%BB%84%E7%9A%84%E8%AE%A1%E6%95%B0%E4%B8%8E%E6%8E%92%E5%90%8D/答案/) | 16 | 128 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/finite-domain-congruence-ranking.zip) |
| [最小费用有向根树的计数与排名 / Counting and Ranking Minimum-Cost Arborescences](%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%9C%89%E5%90%91%E6%A0%B9%E6%A0%91%E7%9A%84%E8%AE%A1%E6%95%B0%E4%B8%8E%E6%8E%92%E5%90%8D/题目/) | [答案 / Solution](%E6%9C%80%E5%B0%8F%E8%B4%B9%E7%94%A8%E6%9C%89%E5%90%91%E6%A0%B9%E6%A0%91%E7%9A%84%E8%AE%A1%E6%95%B0%E4%B8%8E%E6%8E%92%E5%90%8D/答案/) | 16 | 128 | [ZIP](https://github.com/AngQink/Ang_Qink/releases/download/v3.0.0/minimum-cost-arborescences.zip) |
