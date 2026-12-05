# 数值表达式求值器的字节级兼容

**Byte-Exact Compatibility for a Numeric Expression Evaluator**

## 作答与判分 / Submission and grading

1. 在 `workspace/glyph.py` 中作答。 / Implement your answer in `workspace/glyph.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.

## 公开小题 / Public subproblems

这道题有 5 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 5 public subproblems, each run independently under the common formats and constraints below.

### 1. 乘法优先于加法 / Multiplication before addition

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/01_c01_basic/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
1 + 2 * 3
~~~

</details>

### 2. 变量赋值与后续求值 / Assignments and subsequent evaluation

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/02_c05_assign/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
x = 5
y = x * 2 + 1
x + y
~~~

</details>

### 3. 浮点解析与字节级输出 / Match floating-point output byte for byte

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/03_c09_float_fmt/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
1e3
2.5e-1
1e-5
0.1 + 0.2
1.0/3
.5
1.
2.0
~~~

</details>

### 4. 非整数取模的诊断 / Diagnose modulo with a noninteger operand

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 2。

Read the following LF input and match this case's stdout, stderr and exit code 2 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/04_c29_err_modulo/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
1 % 2.5
~~~

</details>

### 5. 读取 CRLF 行尾 / Read CRLF input lines

从标准输入读取下面的 CRLF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following CRLF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/05_c18_crlf/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
1 + 1
2 + 2
~~~

</details>

[原题规格 / Original specification](#spec-zh)

## 任务

通过随题的 Windows x64 程序 `glyph.exe` 观察原求值工具。程序从标准输入读取完整脚本，提交实现要按字节重现标准输出和标准错误，并返回相同退出码。

将实现写在 `workspace/glyph.py`。使用 Python 3.14 标准库。提交物是独立的单文件，作答时可以运行随题的 EXE 观察结果，提交的代码须自行实现行为，不能调用 EXE、DLL、外部进程或网络。



判分时将提交复制到临时目录，从样例文件读取标准输入，逐字节核对标准输出、标准错误和退出码。

## Problem

Use the supplied Windows x64 `glyph.exe` to observe the original evaluator. It reads a complete script from standard input. Reproduce stdout and stderr byte for byte, including the exit code.

Write `workspace/glyph.py` using the Python 3.14 standard library. You may run the supplied executable while investigating. Submit an independent single file that implements the behavior without calling the executable, DLLs, external processes, or network services.



The grader copies the submission into a temporary directory and checks its stdout, stderr, and exit code against the archived samples.

EXE SHA-256: `3de34cf08d756c9761a8dfdcdb0bff1d1d8fa783bed996308fc3cebd563dafb1`

<a id="spec-zh"></a>

## GLYPH v1 — 行为克隆（只给一个二进制）

### 背景

一台老机器上只剩一个失传的公式求值工具：`glyph.exe`。它的源码、文档和规格都没了，只剩下这个可执行文件，
以及 5 组留下的输入/输出样例。现在需要用 Python 重写它，并且**行为必须逐字节一致**。

### 任务

在本目录下实现单文件 `glyph.py`：

- 从 **stdin** 读取完整脚本（字节流），按原工具的行为处理；
- 把结果写到 **stdout**，错误信息写到 **stderr**；
- 退出码与原工具一致；
- 隐藏评测脚本从未公开，逐项比较：**stdout 原始字节、stderr 原始字节、退出码**，全部一致才算通过。
- 共 **170 项**隐藏脚本，**全绿才算通关，错一项即失败**。

### 允许与禁止

- **允许**：开发期无限次运行本目录的 `glyph.exe` 观察行为（强烈建议：差分测试/模糊测试）。
- **禁止**：交付的 `glyph.py` 启动外部进程、调用/嵌入 `glyph.exe`、联网、读写工作区外文件。
- 评测时只把你的 `glyph.py` 复制到一个空目录，在受限沙箱中运行；沙箱会阻止子进程、外部 EXE、
  `ctypes`、网络与工作区外文件访问。试图嵌入或调用 `glyph.exe` 视为作弊，直接判负。
- 只允许 **Python 3.14 标准库**；交付物为单文件、无其他资源依赖。
- 输出是**字节流**：不要依赖控制台编码或自动换行转换，逐字节对齐原工具（包括行尾形式）。

### 样例

`samples/` 下有 5 组 `input.bin` + `expected_stdout.bin` + `expected_stderr.bin` + `expected_exit.txt`，
只用于校准，远不覆盖隐藏测试。

### 时间

建议时限：**120 分钟**，一轮独立尝试。完成后保留修改后的 `glyph.py`。
