# 数值表达式求值器的字节级兼容

**Byte-Exact Compatibility for a Numeric Expression Evaluator**

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 乘法优先于加法 / Multiplication before addition

先计算 2×3 得 6，再加 1。标准输出是 7 加 CRLF，stderr 为空，退出码 0。

Evaluate 2×3 before adding 1. Stdout is 7 followed by CRLF, stderr is empty and the exit code is zero.

[标准输出 / stdout](../题目/workspace/samples/01_c01_basic/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/01_c01_basic/expected_stderr.bin)

### 2. 变量赋值与后续求值 / Assignments and subsequent evaluation

状态中依次存 x=5、y=11。赋值行只更新表；最后表达式 x+y 输出 16 加 CRLF。

Store x=5 and then y=11. Assignments update the environment; the final expression x+y outputs 16 followed by CRLF.

[标准输出 / stdout](../题目/workspace/samples/02_c05_assign/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/02_c05_assign/expected_stderr.bin)

### 3. 浮点解析与字节级输出 / Match floating-point output byte for byte

兼容小数点、科学计数法和浮点运算。保留 1000.0 的小数标记；0.1+0.2 输出 0.30000000000000004，指数写法也按样例保留前导零。

Support decimal and exponent notation with the required float formatting. Preserve 1000.0 and 0.30000000000000004, including the sample's exponent padding where applicable.

[标准输出 / stdout](../题目/workspace/samples/03_c09_float_fmt/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/03_c09_float_fmt/expected_stderr.bin)

### 4. 非整数取模的诊断 / Diagnose modulo with a noninteger operand

发现右操作数 2.5 后，按百分号的位置报第 1 行第 3 列错误。stdout 为空，诊断在 stderr，退出码为 2。

Reject operand 2.5 and report line 1, column 3 at the percent sign. Use stderr, leave stdout empty and exit two.

[标准输出 / stdout](../题目/workspace/samples/04_c29_err_modulo/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/04_c29_err_modulo/expected_stderr.bin)

<details>
<summary>诊断文本 / Diagnostic text</summary>

~~~text
error line 1: modulo requires integer operands at column 3
~~~

</details>

### 5. 读取 CRLF 行尾 / Read CRLF input lines

识别两条 CRLF 分隔的输入并分别求值。输出 2、4，每条都以 CRLF 结束。

Read two CRLF-delimited expressions and output 2 and 4, each followed by CRLF.

[标准输出 / stdout](../题目/workspace/samples/05_c18_crlf/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/05_c18_crlf/expected_stderr.bin)

## 参考解答

[解答源码](glyph.py)来自原对局的 ChatGPT 答案压缩包。

**公开样例通过。** 实际复跑为 **5/5** 组原始公开样例。原实现分别还原词法与表达式求值、64 位整数回绕和旧版浮点格式化。浮点幂运算部分采用扩展精度近似。历史差分记录在 27,184 项混合检查中记有 12 项已知差异。

## Reference solution

The [submitted source](glyph.py) is the file from the original ChatGPT contest answer archive.

**Public samples pass.** The recorded rerun is **5/5** original public samples. The submission reconstructs tokenization, expression evaluation, 64-bit integer wraparound, and legacy floating-point formatting. It approximates some extended-precision power operations. The historical differential log recorded 12 mismatches in 27,184 mixed checks.

[完整解答 / Solution](glyph.py)
