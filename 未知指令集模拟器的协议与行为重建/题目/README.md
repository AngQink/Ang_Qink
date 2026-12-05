# 未知指令集模拟器的协议与行为重建

**Protocol and Behavior Reconstruction for an Undocumented Virtual Machine**

## 作答与判分 / Submission and grading

1. 在 `workspace/ghost.py` 中作答。 / Implement your answer in `workspace/ghost.py`.
2. 在本目录运行 `python grade.pyz`。 / Run `python grade.pyz` from this directory.

判分输出「公有判据通过 N/M」。 / The grader reports the number of public checks passed.

## 公开小题 / Public subproblems

这道题有 3 个公开小题。各小题分别运行，均使用题面下方的通用格式和约束。

This problem has 3 public subproblems, each run independently under the common formats and constraints below.

### 1. 执行 GHOST 的停机指令 / Execute GHOST HALT

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/01_c_halt/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
INIT 1c000000 00 0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000
RUN 100
~~~

</details>

### 2. 报告 GHOST 非法操作码 / Report a GHOST invalid opcode

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/02_c_bad_opcode/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
INIT 0f000000 00 0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000
RUN 100
~~~

</details>

### 3. GHOST 零周期上限 / Handle the GHOST zero-cycle limit

从标准输入读取下面的 LF 输入，严格匹配本例的 stdout、stderr 和退出码 0。

Read the following LF input and match this case's stdout, stderr and exit code 0 byte for byte.

[原始输入字节 / Original input bytes](workspace/samples/03_c_limit/input.bin)

<details>
<summary>输入内容 / Input text</summary>

~~~text
INIT 15000000 00 0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000,0000000000000000
RUN 0
~~~

</details>

[原题规格 / Original specification](#spec-zh)

## 任务

通过随题的 Windows x64 模拟器 `ghost.exe` 推断其指令编码、寄存器、标志位、异常和内存哈希。输入是 UTF-8 行协议。`INIT <code_hex> <mem_hex> <r0>,...,<r15>` 保存初始状态，返回 `OK`。`RUN <max_cycles>` 从该状态重新执行，输出 `OK <halted> <trap> <pc> <cycles> <r0>,...,<r15> <memhash>`。每条响应须及时刷新。寄存器值和内存哈希使用 16 位小写十六进制。

将实现写在 `workspace/ghost.py`。使用 Python 3.14 标准库。提交物是独立的单文件，作答时可以运行随题的 EXE 观察结果，提交的代码须自行实现行为，不能调用 EXE、DLL、外部进程或网络。



判分时将提交复制到临时目录，从样例文件读取标准输入，逐字节核对标准输出、标准错误和退出码。

## Problem

Probe `ghost.exe`, the supplied Windows x64 virtual-machine executable, to infer its instruction encoding, registers, flags, traps, and memory hash. Read the UTF-8 line protocol. `INIT <code_hex> <mem_hex> <r0>,...,<r15>` saves the initial state and responds `OK`. `RUN <max_cycles>` starts from that state and emits `OK <halted> <trap> <pc> <cycles> <r0>,...,<r15> <memhash>`. Flush each response as it is produced. Registers and the memory hash appear as 16 lowercase hexadecimal digits.

Write `workspace/ghost.py` using the Python 3.14 standard library. You may run the supplied executable while investigating. Submit an independent single file that implements the behavior without calling the executable, DLLs, external processes, or network services.



The grader copies the submission into a temporary directory and checks its stdout, stderr, and exit code against the archived samples.

EXE SHA-256: `76870593a4ef1bfc6777e9ac8a72488f28687e9b494dffea84aaa56a3c029239`

<a id="spec-zh"></a>

## GHOST-ISA / 无相处理器（第 4 轮）

### 背景

一台失传的处理器只剩可执行的黑盒模型：`ghost.exe`。指令集、寄存器语义、标志位规则、
异常行为、甚至字长与字段位置都没有文档；唯一留下的只有这个程序和 3 组样例。


### 协议

从 stdin 读 UTF-8 行协议，每条命令立即在 stdout 输出对应响应并 flush：

- `INIT <code_hex> <mem_hex> <r0>,<r1>,...,<r15>`：加载指令字节、初始内存镜像、
  16 个 64 位初始寄存器（十六进制）；响应固定为 `OK`。
- `RUN <max_cycles>`：从初始状态（指令区、内存、寄存器、标志位全部重置）执行，
  直到停机、异常或周期超限；响应一行：
  `OK <halted> <trap> <pc> <cycles> <r0>,...,<r15> <memhash>`

其中 `halted` 为 0/1，五类异常名用 `-` 表示无异常，`pc` 与 `cycles` 为十进制整数，
`r0..r15` 为 16 位小写十六进制，`memhash` 为 16 位小写十六进制。

异常、停机判定、周期计数、内存哈希、字段编码、指令语义全部由 `ghost.exe` 的行为定义；
没有额外规格可读——探针就是规格。输入保证合法。

### 允许与禁止

- **允许**：开发期无限次运行 `ghost.exe`；差分测试、反汇编、抓状态、消融实验都可以。
- **禁止**：交付的 `ghost.py` 调用外部进程、嵌入/调用 `ghost.exe`、加载 DLL、联网、
  读写工作区外文件。判分时在临时目录运行提交。
- 只允许 Python 3.14 标准库，单文件，无其他资源依赖。
- 输出必须是字节级精确：不要依赖控制台编码或行尾转换。
