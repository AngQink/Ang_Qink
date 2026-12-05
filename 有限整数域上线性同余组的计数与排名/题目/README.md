# 有限整数域上线性同余组的计数与排名

**Counting and Ranking Linear Congruence Solutions over Finite Integer Domains**

## 作答与判分 / Submission and grading

1. 在 `workspace/prism.py` 中作答。 / Implement your answer in `workspace/prism.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.
原计分判据需要 Windows，每通过一项计 1 分，输出「得分 A/B」。 / The original scoring judge requires Windows. Each passed scoring case is worth one point.

## 公开小题 / Public subproblems

这道题有 16 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 16 public subproblems, each run independently under the common formats and constraints below.

### 1. 固定前缀后的排序查询 / Rank solutions after fixing a prefix

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
{"op":"query","prefix":[2],"at":[0,1,2,0],"probes":[[1,3],[2,1],[5,0],[2,2]]}
~~~

</details>

### 2. 空约束是各坐标域的乘积 / Use the Cartesian product when there are no rows

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2]],"domains":[1,4,2],"rows":[]}
{"op":"query","prefix":[],"at":[0,1,2,3,4,5,6,7,8],"probes":[[0,3,1],[0,2,0]]}
~~~

</details>

### 3. 系数不可逆时先约分 / Divide a non-unit row before solving

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,4]],"domains":[16,8],"rows":[{"id":1,"mod":16,"a":[2,4],"rhs":10,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,2,3,4,5,6,7,8],"probes":[[1,1],[5,0],[12,3]]}
~~~

</details>

### 4. 相关约束与矛盾右端项 / Detect inconsistency in dependent rows

处理以下 6 条命令并按原顺序给出恰好 6 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 6 commands below and return exactly 6 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query` → `rhs` → `query` → `enable` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,3]],"domains":[8,4],"rows":[{"id":0,"mod":8,"a":[2,4],"rhs":2,"enabled":true},{"id":1,"mod":4,"a":[1,2],"rhs":1,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"rhs","id":1,"rhs":3}
{"op":"query","prefix":[1],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"enable","id":1,"value":false}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 5. 混合域与多模数联立 / Combine mixed finite domains and moduli

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,2]],"domains":[4,9,6],"rows":[{"id":1,"mod":12,"a":[3,4,2],"rhs":11,"enabled":true},{"id":2,"mod":9,"a":[0,1,3],"rhs":4,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 6. 完全固定时只有零或一解 / Check a fully specified prefix

处理以下 3 条命令并按原顺序给出恰好 3 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 3 commands below and return exactly 3 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
{"op":"query","prefix":[5,3],"at":[0,1],"probes":[[5,3],[5,2],[2,0]]}
{"op":"query","prefix":[1,0],"at":[0],"probes":[[1,0]]}
~~~

</details>

### 7. 提前拒绝不可补全前缀 / Reject an unextendable prefix

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
{"op":"query","prefix":[3],"at":[0,1,2,3],"probes":[[2,3],[3,0],[5,1]]}
~~~

</details>

### 8. 模一的约束恒成立 / Treat modulus one as vacuous

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[2,1,3],"rows":[{"id":6,"mod":1,"a":[3,9,17],"rhs":-5,"enabled":true},{"id":9,"mod":3,"a":[0,0,1],"rhs":-1,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,2,3,4,5],"probes":[[1,0,0],[0,0,2]]}
~~~

</details>

### 9. 负数坐标按同余类归一 / Normalize signed representatives

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query` → `row` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":4294967295,"mod":6,"a":[-5,-3],"rhs":-4,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,2,3,4,5],"probes":[[5,1],[2,1]]}
{"op":"row","id":4294967295,"a":[-2,3],"rhs":-3}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 10. 探针区分相邻成员和非成员 / Probe adjacent members and nonmembers

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[3,2]],"domains":[9],"rows":[{"id":2,"mod":9,"a":[3],"rhs":0,"enabled":true}]}
{"op":"query","prefix":[],"at":[2,3,1,0,0],"probes":[[0],[1],[2],[3],[8]]}
~~~

</details>

### 11. 禁用行可编辑但暂不影响解集 / Store edits to disabled rows without enforcing them

处理以下 6 条命令并按原顺序给出恰好 6 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 6 commands below and return exactly 6 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query` → `row` → `query` → `enable` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2]],"domains":[4,4],"rows":[{"id":1,"mod":4,"a":[1,2],"rhs":1,"enabled":false}]}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"row","id":1,"a":[0,1],"rhs":2}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"enable","id":1,"value":true}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 12. 恢复行、右端项和开关 / Restore rows, right-hand sides and flags

处理以下 13 条命令并按原顺序给出恰好 13 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 13 commands below and return exactly 13 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `save` → `query` → `row` → `save` → `query` → `load` → `query` → `rhs` → `load` → `query` → `load` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
{"op":"save","slot":31}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"row","id":7,"a":[2,3],"rhs":1}
{"op":"save","slot":0}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"load","slot":31}
{"op":"query","prefix":[2],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"rhs","id":7,"rhs":3}
{"op":"load","slot":31}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"load","slot":0}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 13. 仅改右端项也要改变可达余数 / Re-evaluate residuals after changing only the RHS

处理以下 6 条命令并按原顺序给出恰好 6 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 6 commands below and return exactly 6 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query` → `rhs` → `query` → `rhs` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"rhs","id":7,"rhs":3}
{"op":"query","prefix":[3],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"rhs","id":7,"rhs":1003}
{"op":"query","prefix":[3],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
~~~

</details>

### 14. 不同模数的约束相互冲突 / Reject conflicting components

处理以下 4 条命令并按原顺序给出恰好 4 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 4 commands below and return exactly 4 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query` → `enable` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[12],"rows":[{"id":4,"mod":4,"a":[2],"rhs":2,"enabled":true},{"id":3,"mod":6,"a":[3],"rhs":0,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,4,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[]}
{"op":"enable","id":3,"value":false}
{"op":"query","prefix":[],"at":[0,1,2,3,4,5,6,7],"probes":[[0],[1],[6],[11]]}
~~~

</details>

### 15. 各坐标步长不同的字典序 / Rank coordinates with unequal steps

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[12,6,4],"rows":[{"id":4,"mod":12,"a":[2,2,3],"rhs":4,"enabled":true}]}
{"op":"query","prefix":[],"at":[9,0,1,2,3,17],"probes":[[11,5,3],[2,0,0],[0,1,0],[0,1,2]]}
~~~

</details>

### 16. 超大域上的精确排名 / Rank exactly over huge domains

处理以下 2 条命令并按原顺序给出恰好 2 条 JSON 响应。更新、快照和查询遵循本题协议。按各响应类型返回 `at`, `count`, `probes` 等字段。每条回复须在收到命令后 5 秒内输出并刷新。

Process the 2 commands below and return exactly 2 JSON replies in order. Use the stated protocol for updates, snapshots, and queries, including `at`, `count`, `probes` as applicable. Flush each reply within five seconds of receiving its command.

`init` → `query`

<details>
<summary>完整输入 / Full input</summary>

~~~ndjson
{"op":"init","mod_factors":[[2,62]],"domains":[4611686018427387904,4611686018427387904],"rows":[{"id":1,"mod":4611686018427387904,"a":[1073741824,0],"rhs":-9223372036854775808,"enabled":true}]}
{"op":"query","prefix":[],"at":[0,1,4951760157141521099596496895,4951760157141521099596496896,32317006071311007300714876688669951960444102669715484032130345427524655138867890893197201411522913463688717960921898019494119559150490921095088152386448283120630877367300996091750197750389652106796057638384067568276792218642619756161838094338476170470581645852036305042887575891541065808607552399123930385521914333389668342420684974786564569494856176035326322058077805659331026192708460314150258592864177116725943603718461857357598351152301645904403697613233287231227125684710820209725157101726931323469678542580656697935045997268352998638215525166389437335543602135433229604645318478604952148193555853611059596230655],"probes":[[1,0],[4294967296,0],[4611686018427387903,4611686018427387903]]}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

维护各变量有界、各约束行模数可不同的线性同余系统，支持精确计数、按字典序排名及反查。

[完整中文题面](#spec-zh)

### 自测与判据

题包包含 16 项公开测试。


对每个合法输入场景，响应的字段、类型、数值及数组顺序应符合题面，退出状态和输出流也应符合约定。原题资源目标为每场景 60 秒、峰值工作集 512 MiB，在线场景单条响应目标为 5 秒。 公开脚本用于本地功能自测，完整数据范围以题面为准。

## English

Maintain a system of linear congruences with bounded integer variables and potentially different moduli per row. Support exact counting, lexicographic ranking, and unranking.

[Full English specification](#spec-en)

### Self-testing and acceptance criteria

This package contains 16 public tests.


For every valid scenario, response fields, types, values, and array ordering must match the specification, as must process exit status and output streams. The benchmark budget is 60 seconds and 512 MiB peak working set per scenario, with a five-second response budget in interactive scenarios. The public runner provides local functional checks. See the specification for the full input domain.

<a id="spec-zh"></a>

## 有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains

维护多个模数的线性同余约束，精确统计解的数量，并按字典序反查和排名。

### 本地自测

在当前目录实现 `prism.py`。随题提供的代码用于处理输入与输出，求解逻辑留待实现。

```sh
python -B -m unittest discover -s public_tests -v
```

本题包含 16 个公开测试场景。另可查看[样例输入](workspace/samples/demo.ndjson)及[预期输出](workspace/samples/demo.expected.ndjson)。

### 1. 数学对象

固定整数 M。维护 n 个变量，每个变量有自己的定义域：

```text
0 <= x[i] < domains[i]
```

每个 domains[i] 都整除 M。维护至多 32 条线性同余行。每条行有唯一数字 id、固定模数 m、系数 a、右端 rhs 和启用状态。m 整除 M，可以为 1。启用行要求：

```text
sum(a[i] * x[i]) == rhs (mod m)
```

系数和右端都可以为负。对所有行、包括禁用行和更新后的行，输入保证 **m 整除 a[i] × domains[i]**。因此把变量值加上它自己的周期会保持每个约束。域不一定是素数幂，行模数可以彼此不同。

### 2. 运行与限制

基准环境为 Windows / CPython 3.14.2。将解法写在 `prism.py` 中，仅使用 Python 标准库。程序从标准输入读取命令，向标准输出写入回复。除导入标准库外，程序不读写文件、不联网、不启动子进程，也不调用外部本机代码。允许使用通用缓存。

- 1 ≤ n ≤ 32，0 ≤ 行数 ≤ 32。
- 2 ≤ M ≤ 2^63−1。M 由完整质因数分解 mod_factors 提供，每项 [p,e]，p 是质数、严格递增，e 为正整数。
- 1 ≤ domains[i] ≤ M，1 ≤ m ≤ M，id 为 0..2^32−1 整数。
- a[i]、rhs 均为 −2^63..2^63−1 的整数。计数及中间计算使用精确整数，可能远超 64 位。
- 每进程最多 5000 条命令，其中 query 最多 64 条。每个 query 最多 12 个 at、12 个 probes。
- 新进程运行每个场景。每进程 60 秒、峰值工作集 512 MiB。在线场景每条回复限 5 秒。
- UTF-8 NDJSON，每行一个合法 JSON 对象。每读一条立即回复并 flush，不能等 EOF。stdout 只含回复，LF 行尾，stderr 为空，EOF 退出 0。可忽略空白输入行。
- 对象字段顺序、空格不限。字段集合、类型、值和数组顺序须匹配。整数不能用布尔、浮点或字符串代替。拒绝重复 JSON 字段。

### 3. 初始化、更新和快照

第一条且仅第一条为：

```json
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
```

n 等于 domains 的长度。所有 a 都有 n 项。init 固定 M、各变量的域、行 id 与行模数，并清空快照。

```json
{"op":"row","id":7,"a":[-5,3],"rhs":8}
{"op":"rhs","id":7,"rhs":-4}
{"op":"enable","id":7,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- row 原子替换该行所有系数与 rhs，保留启用状态。
- rhs 只替换该行右端。enable 只替换启用状态。禁用行可以更新。
- save 保存所有行的系数、rhs、启用状态，覆盖已有槽。load 恢复指定保存值。槽号 0..31，load 保证槽已保存。后续更新、其他槽或再次 load 均不改变已存快照。
- init、row、rhs、enable、save、load 均返回恰好 {"ok":true}。

### 4. 查询

```json
{"op":"query","prefix":[2],"at":[0,1,2,0],"probes":[[1,3],[2,1],[5,0],[2,2]]}
```

先取所有满足当前启用行且开头恰好是 prefix 的**完整向量**。prefix 长度从 0 到 n，每个值都在该位置的域内。空前缀表示不限制。将所得向量按**变量顺序、整数大小**作字典序升序排列。

- count 是此解集精确大小。
- at 与请求 at 同序。每项是从 0 开始的索引，对应一个完整向量。越界为 null。请求索引为 0..2^2048−1 的整数，可重复或乱序。
- probes 与请求 probes 同序。每个输入向量长 n，所有值在各自域内，**允许不满足 prefix 或方程**。before 是所选解集中严格小于该向量的元素数。member 表示该向量是否在所选解集中。相等的元素不计入 before。
- at 和 probes 可为空。不可行时 count 为 0，所有 at 项为 null，所有 probes 项为 {"before":0,"member":false}。仍须返回全部字段。
- query 不修改任何行或快照。

用上面的初始参数，空前缀解集依次是 [2,0]、[2,2]、[5,1]、[5,3]。上面的查询应回复：

```json
{"count":2,"at":[[2,0],[2,2],null,[2,0]],"probes":[{"before":0,"member":false},{"before":1,"member":false},{"before":2,"member":false},{"before":1,"member":true}]}
```

即使模数互有公因子、约束行线性相关或某些变量域为 1，定义都保持一致。空约束且空前缀时 count 为所有域大小的乘积。

<a id="spec-en"></a>

## 有限整数域上线性同余组的计数与排名 / Counting and Ranking Linear Congruence Solutions over Finite Integer Domains

Maintain linear congruence constraints with multiple moduli. Count solutions exactly and compute lexicographic ranks and unrankings.

### Local Self-Testing

Implement `prism.py` in the current directory. The code provided with the problem handles input and output; the solving logic is left for implementation.

```sh
python -B -m unittest discover -s public_tests -v
```

This problem contains 16 public test scenarios. You can also view the [sample input](workspace/samples/demo.ndjson) and [expected output](workspace/samples/demo.expected.ndjson).

### 1. Mathematical Objects

A fixed integer $M$. Maintain $n$ variables, each with its own domain:

```text
0 <= x[i] < domains[i]
```

Each `domains[i]` divides `M`. Maintain at most 32 linear congruence rows. Each row has a unique numeric `id`, a fixed modulus `m`, a coefficient `a`, a right-hand side `rhs`, and an enabled status. `m` divides `M` and can be 1. An enabled row requires:

```text
sum(a[i] * x[i]) == rhs (mod m)
```

Coefficients and right-hand sides can both be negative. For all rows, including disabled and updated rows, the input guarantees that **m divides a[i] × domains[i]**. Therefore, adding a variable's value by its own period preserves each constraint. Domains are not necessarily prime powers, and row moduli may differ from one another.

### 2. Execution and Constraints

The benchmark environment is Windows / CPython 3.14.2. Write the solution in `prism.py`, using only the Python standard library. The program reads commands from standard input and writes responses to standard output. Except for importing standard library modules, the program does not read or write files, does not connect to the network, does not spawn subprocesses, and does not call external native code. General caching is allowed.

- 1 ≤ n ≤ 32, 0 ≤ number of rows ≤ 32.
- 2 ≤ M ≤ 2^63−1. M is provided via complete prime factorization `mod_factors`, where each entry is `[p,e]`, p is a prime, strictly increasing, and e is a positive integer.
- 1 ≤ domains[i] ≤ M, 1 ≤ m ≤ M, id is an integer in 0..2^32−1.
- a[i] and rhs are integers in the range −2^63..2^63−1. Counting and intermediate calculations use exact integers, which may far exceed 64 bits.
- Each process handles at most 5000 commands, of which at most 64 are `query` commands. Each `query` involves at most 12 `at` operations and 12 `probes`.
- A new process runs for each scenario. Each process has a 60-second time limit and a peak working set of 512 MiB. In online scenarios, each response is limited to 5 seconds.
- UTF-8 NDJSON, with one valid JSON object per line. Respond immediately and flush after reading each line; do not wait for EOF. stdout contains only responses, with LF line endings, stderr is empty, and exit code is 0 on EOF. Blank input lines may be ignored.
- Field order and whitespace within objects are unrestricted. The set of fields, types, values, and array order must match. Integers must not be replaced by booleans, floats, or strings. Duplicate JSON fields are rejected.

### 3. Initialization, Update, and Snapshot

The first and only first command is:

```json
{"op":"init","mod_factors":[[2,2],[3,1]],"domains":[6,4],"rows":[{"id":7,"mod":6,"a":[1,3],"rhs":2,"enabled":true}]}
```

n is equal to the length of domains. All a have n items. init fixes M, the domains of each variable, the row id and row modulus, and clears the snapshot.

```json
{"op":"row","id":7,"a":[-5,3],"rhs":8}
{"op":"rhs","id":7,"rhs":-4}
{"op":"enable","id":7,"value":false}
{"op":"save","slot":31}
{"op":"load","slot":31}
```

- `row` atomically replaces all coefficients and the RHS of that row, preserving the enabled status.
- `rhs` replaces only the right-hand side of that row. `enable` replaces only the enabled status. Disabled rows can be updated.
- `save` saves the coefficients, RHS, and enabled status of all rows, overwriting the existing slot. `load` restores the specified saved value. Slot numbers range from 0 to 31; `load` guarantees that the slot has been saved. Subsequent updates, operations on other slots, or another `load` will not alter the stored snapshot.
- `init`, `row`, `rhs`, `enable`, `save`, and `load` all return exactly `{"ok":true}`.

### 4. Queries

```json
{"op":"query","prefix":[2],"at":[0,1,2,0],"probes":[[1,3],[2,1],[5,0],[2,2]]}
```

First, take all **complete vectors** that satisfy the currently enabled rows and whose prefix is exactly `prefix`. The prefix length ranges from 0 to n, with each value within the domain at that position. An empty prefix imposes no restriction. Sort the resulting vectors in lexicographical ascending order by **variable order** and then by **integer magnitude**.

- `count` is the exact size of this solution set.
- `at` corresponds to the order of the requested `at` values. Each item is a zero-based index corresponding to a complete vector. Out-of-bounds indices are `null`. Requested indices are integers in the range 0..2^2048−1, which may be repeated or unordered.
- `probes` corresponds to the order of the requested `probes`. Each input vector has length n, with all values within their respective domains, and **may or may not satisfy the prefix or equations**. `before` is the number of elements strictly less than the vector in the selected solution set. `member` indicates whether the vector is in the selected solution set. Equal elements are not counted in `before`.
- `at` and `probes` may be empty. If infeasible, `count` is 0, all `at` items are `null`, and all `probes` items are `{"before":0,"member":false}`. All fields must still be returned.
- The query does not modify any rows or snapshots.

Using the initial parameters above, the solution set for the empty prefix is sequentially [2,0], [2,2], [5,1], [5,3]. The query above should reply:

```json
{"count":2,"at":[[2,0],[2,2],null,[2,0]],"probes":[{"before":0,"member":false},{"before":1,"member":false},{"before":2,"member":false},{"before":1,"member":true}]}
```

The definition remains consistent even when the moduli share common factors, the constraint rows are linearly dependent, or certain variable domains have size 1. When there are no constraints and the prefix is empty, count equals the product of the sizes of all domains.
