# 模二的幂的二次同余计数 / Counting Solutions to Quadratic Congruences Modulo Powers of Two

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 平方同余的低位见证序 / Order square roots by low bits

模 16 下 x²=9 的根为 3、5、11、13。按低位优先取 5，锁定低两位为 3 后只剩 3、11，再取 3。

The roots of x²=9 modulo 16 are 3,5,11,13. Low-bit order chooses 5. Locking the low two bits to 3 leaves 3 and 11 and chooses 3.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[5],"sha256":"81d027ae9254b033b1fd59b124a56a3e83634dc702d86ab96ff0b733228b55f2"}}
{"possible":true,"count":2,"witness":{"values":[3],"sha256":"77a60479c153b19ca9703a713fc1f47af39a33c04b28759fe3a667db5877fd9e"}}
~~~

</details>

### 2. 跨变量交错比较位平面 / Compare interleaved bit planes

逐位固定顺序为先比较所有变量的低位，再比较所有变量的下一位。此例四个解中先到 [2,0]。

Compare the low bit of each variable before moving to the next bit plane. Among the four solutions, [2,0] comes first.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[2,0],"sha256":"c170447cf0457565f23ce588682397263fe301d96c35c09efbb10d9678f01060"}}
~~~

</details>

### 3. 乘积同余按 2 进赋值计数 / Count product congruences by valuations

对 xy 模 8，x 的 2 进赋值决定 y 是否可解及其自由提升数。目标 0、1、2 的解数依次为 20、4、8。

For xy modulo eight, the valuation of x determines feasibility and the free lifts of y. Targets 0,1,2 give counts 20,4,8.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":20,"witness":{"values":[0,0],"sha256":"70ed1cbe5b182a98182caa042c6940af09ef9aef01a3d0e5f7e26c4c95223b79"}}
{"possible":true,"count":4,"witness":{"values":[1,1],"sha256":"8da1cade54f7b06c7a3fab9005fe6ac8a7ea1adc4f96d4efdaeef2dd32f0b62b"}}
{"possible":true,"count":8,"witness":null}
~~~

</details>

### 4. 二元二次块的可达余数 / Find residues attainable by a binary block

先将一元平方余数按频数分组，再检查二元块对应的目标。该块给目标 0、1、2 的计数 4、12、0。

Group square residues by frequency and evaluate the two-variable form for each target. Counts for 0,1,2 are 4,12,0.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[0,0],"sha256":"70ed1cbe5b182a98182caa042c6940af09ef9aef01a3d0e5f7e26c4c95223b79"}}
{"possible":true,"count":12,"witness":{"values":[0,1],"sha256":"ac4be142f7e59f46cab8c680bcf3a377d93d45d63b6f8406afd75edb82d1005e"}}
{"possible":false,"count":0,"witness":null}
~~~

</details>

### 5. 二次多项式只取偶数 / Use the even image of x²+x

x²+x 总为偶数，所以目标 3 不可行。模 16 下目标 2 与 0 各有两个解，按低位序首解分别是 14 和 0。

The product x(x+1) is even, so target three is impossible. Modulo 16, targets two and zero have two solutions each, with first witnesses 14 and 0.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":2,"witness":{"values":[14],"sha256":"400c5d9c39974f115731b8009371579180092604b460a1bf125a2640930be298"}}
{"possible":false,"count":0,"witness":null}
{"possible":true,"count":2,"witness":{"values":[0],"sha256":"8e3522aef0a41204b1acf62e69409edb6996ec644be57bbaa7ade5fa69e04096"}}
~~~

</details>

### 6. 一元线性尾项按奇偶消元 / Eliminate an odd-coefficient linear tail

把线性系数是奇数的变量移到一边求其唯一余数，再枚举剩余变量。两个目标各有 8 解，首解由交错低位顺序确定。

Solve the odd-coefficient variable uniquely modulo eight for each assignment to the other variable. Both targets have eight solutions; use interleaved low bits for each witness.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":8,"witness":{"values":[0,1],"sha256":"ac4be142f7e59f46cab8c680bcf3a377d93d45d63b6f8406afd75edb82d1005e"}}
{"possible":true,"count":8,"witness":{"values":[6,0],"sha256":"f5112eaa810ad20007937273a4c99ce4a17e010e7ba92611bc58dd42b656c7c0"}}
~~~

</details>

### 7. 保留相关平方的自由度 / Keep the free direction in a correlated square

二元式合并为 (x+y)²。和的四类根各有 16 对提升，得到 64 解；最小交错位见证为 [0,5]。

Rewrite the form as (x+y)². Each of four residues for the sum lifts to 16 pairs, yielding 64 solutions and least interleaved witness [0,5].

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":64,"witness":{"values":[0,5],"sha256":"62efb2a14e3940b6c55d5c1f46d425432eb21b83eda385f2d0024c4c241fbd43"}}
~~~

</details>

### 8. 各变量锁定位数不同 / Handle locks of unequal widths

分别代入 xᵢ=aᵢ+2ʳⁱyᵢ，并按剩余位宽计数。样例三次 query 的解数依次为 32、16、8。

Substitute xᵢ=aᵢ+2ʳⁱyᵢ independently and count over the remaining widths. The three queries have 32,16,8 solutions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":32,"witness":{"values":[0,2],"sha256":"ef7366d529d314cd9408322caa86ea6e755f90bb0437b0aa9fb07b9c0f10c748"}}
{"possible":true,"count":16,"witness":{"values":[5,1],"sha256":"685c770163d14b10b01b8a4767829eee9872b60a5d93dcbd951923c8330090a2"}}
{"possible":true,"count":8,"witness":{"values":[0,0],"sha256":"f14aadf64c31f11ac8f40a5d5400c5023b5fa48d6e0d88e890c08f4507b198e7"}}
~~~

</details>

### 9. 所有变量锁满时直接验值 / Check a fully locked vector directly

唯一候选为 [17,23]，代入给出余数 8，目标 8 有一解，目标 9 无解。

The only candidate is [17,23], whose residue is eight. That gives one solution for target eight and none for target nine.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":1,"witness":{"values":[17,23],"sha256":"88bbf7f40e76d958aedb469457ac02ff64bf20a0c5303a561e3e56b33cc3d430"}}
{"possible":false,"count":0,"witness":null}
~~~

</details>

### 10. 常值多项式的自由提升 / Count free lifts of a constant form

常值 −1 等价于 31 模 32。满足四分之一、全部及唯一的三个变量余数条件时，自由选择为 8×32×1=256，目标 0 无解。

The constant −1 equals 31 modulo 32. The three locked variables have 8×32×1=256 allowed assignments; target zero is impossible.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":256,"witness":{"values":[1,0,17],"sha256":"d950111e711e72e2f711a0afbea4ccf120dde8392a6198a4243cbd472984538b"}}
{"possible":false,"count":0,"witness":null}
~~~

</details>

### 11. 可行时也可省略见证 / Omit an unrequested witness

解 3x−7=3 模 64。3 可逆所以唯一解是 22；witness=false 时仍报一解，但见证字段为 null。

Solve 3x−7=3 modulo 64. Inverting three gives the unique solution 22; with witness=false, report one solution and a null witness.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":1,"witness":null}
{"possible":true,"count":1,"witness":{"values":[22],"sha256":"8609aa6ad79c41bd67e9758bccc626d0e6eee27cf74c5e69585e80c90175e384"}}
~~~

</details>

### 12. 修改系数与深复制快照 / Deep-copy coefficient snapshots

保存整张二次系数矩阵、线性项和常数；恢复后继续修改时避免污染同一槽。后续 load 应重现 24 解和见证 [4,1]。

Save the quadratic matrix, linear terms and constant. Changes after a restore must not mutate the saved slot. Later loads reproduce 24 solutions and witness [4,1].

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"ok":true}
{"possible":true,"count":24,"witness":{"values":[4,1],"sha256":"480629ac00a8ca36102e0841b172d41656a145acc6f45b02574d9db17b1d5fcc"}}
{"ok":true}
{"possible":true,"count":32,"witness":{"values":[1,2],"sha256":"d2299f6e38d7cb2cbdd3d187e056c4e46c9d3bda5736618af411552a210de139"}}
{"ok":true}
{"possible":true,"count":24,"witness":{"values":[4,1],"sha256":"480629ac00a8ca36102e0841b172d41656a145acc6f45b02574d9db17b1d5fcc"}}
{"ok":true}
{"possible":true,"count":24,"witness":{"values":[1,2],"sha256":"d2299f6e38d7cb2cbdd3d187e056c4e46c9d3bda5736618af411552a210de139"}}
{"ok":true}
{"possible":true,"count":24,"witness":{"values":[4,1],"sha256":"480629ac00a8ca36102e0841b172d41656a145acc6f45b02574d9db17b1d5fcc"}}
~~~

</details>

### 13. 负系数归一与哈希位宽 / Normalize signed coefficients and hash the correct width

模 512 化简大有符号系数，唯一见证为 [1]。每个 9 位值按题面用两个小端字节编码后计算哈希。

Reduce the large signed coefficients modulo 512 to obtain the unique witness [1]. Encode each nine-bit value in two little-endian bytes for hashing.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":1,"witness":{"values":[1],"sha256":"bc95dd1873eff741b40cd1ce75758af498f5e44bd91f3c1be722405df095d525"}}
~~~

</details>

### 14. 一位域的二次项 / Evaluate the one-bit domain

模 2 下每个变量都是一位，平方等于该位。枚举 8 个向量，两个目标分别有 6 解和 2 解。

Over modulus two, each variable is one bit and its square equals itself. Enumerate eight vectors to get counts six and two.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":6,"witness":{"values":[0,0,0],"sha256":"c9ec2d299f94d6918de12d4d6be4025cb57e6407edd4900268cfbb5a83a77ba7"}}
{"possible":true,"count":2,"witness":{"values":[0,1,1],"sha256":"ee8a3da336d49606db97c76173d20482b944b610fe347241863211655bbfa002"}}
~~~

</details>

### 15. 模等价更新不改变解集 / Keep equivalent coefficients invariant

系数和常数修改前后仍同余模 16，因此三次查询保留相同的四个解、见证 5 及哈希。

The coefficient changes are congruent modulo 16. All three queries retain the four roots, witness 5 and its digest.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[5],"sha256":"81d027ae9254b033b1fd59b124a56a3e83634dc702d86ab96ff0b733228b55f2"}}
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[5],"sha256":"81d027ae9254b033b1fd59b124a56a3e83634dc702d86ab96ff0b733228b55f2"}}
{"ok":true}
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[5],"sha256":"81d027ae9254b033b1fd59b124a56a3e83634dc702d86ab96ff0b733228b55f2"}}
~~~

</details>

### 16. 交叉项与线性项的独立更新 / Update one off-diagonal term and affine shifts

交叉项系数决定乘积的可达性；更新一个非对角项时按题面只计一次，再加两次线性修改，目标解数按查询变为 0、4、8、12。

The cross coefficient determines attainable products. Apply a single mixed term, then the two linear updates. The queries have 0,4,8,12 solutions.

<details>
<summary>预期输出 / Expected output</summary>

~~~ndjson
{"ok":true}
{"possible":false,"count":0,"witness":null}
{"ok":true}
{"possible":true,"count":4,"witness":{"values":[1,1],"sha256":"8da1cade54f7b06c7a3fab9005fe6ac8a7ea1adc4f96d4efdaeef2dd32f0b62b"}}
{"ok":true}
{"ok":true}
{"possible":true,"count":8,"witness":{"values":[0,1],"sha256":"ac4be142f7e59f46cab8c680bcf3a377d93d45d63b6f8406afd75edb82d1005e"}}
{"possible":true,"count":12,"witness":{"values":[0,3],"sha256":"3e3634d6ed1fe037262ec90ad74a74a7c89bc2897c10245929c1e96123315799"}}
~~~

</details>

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 把锁定低位的变量写成 `x = a + 2^r y`，将代入造成的常数和低次项一并吸收。y 的有效位数随变量变化，恢复总计数时要校正各变量的自由提升倍数。
2. 在二次幂环上用保持可逆的替换将二次部分拆为一元块和二元块。按 2-adic 层次评估各块的指数和，用单位根正交性从特征和中提取目标同余的精确计数。
3. 见证按指定低位次序逐位固定。尝试 0 后复用计数器验证可行性，否则取 1。零多项式、域只含一个值和多重解都必须保留精确整数结果。

## English

### Solution

1. Write each low-bit-locked variable as `x = a + 2^r y`, adjusting the constant and lower-degree terms after substitution. The useful width of y varies by variable, so account for free lifts when recovering the total count.
2. Use invertible substitutions over the power-of-two ring to separate the quadratic part into one- and two-variable blocks. Evaluate their exponential sums by 2-adic level, then extract the exact target congruence count via orthogonality of roots of unity.
3. Construct a witness by fixing bits in the prescribed order. Try 0 and reuse the counter to test feasibility, otherwise use 1. Keep exact integers for the zero polynomial, singleton domains, and repeated solutions.

[完整解答 / Solution](veil.py)
