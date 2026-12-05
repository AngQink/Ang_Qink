# 未知指令集模拟器的协议与行为重建

**Protocol and Behavior Reconstruction for an Undocumented Virtual Machine**

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 执行 GHOST 的停机指令 / Execute GHOST HALT

以 1c000000 初始化指令区，识别 HALT，周期计数为 7，程序计数器推进到 4。保存原寄存器并按规定宽度输出内存哈希。

Decode 1c000000 as HALT. Advance PC to four and report seven cycles. Preserve the registers and emit the fixed-width memory digest.

[标准输出 / stdout](../题目/workspace/samples/01_c_halt/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/01_c_halt/expected_stderr.bin)

### 2. 报告 GHOST 非法操作码 / Report a GHOST invalid opcode

0f000000 对应非法操作码，返回 bad_opcode，PC 为 0，周期为 1。其余寄存器和内存保持初始化状态。

Decode 0f000000 as bad_opcode. Report PC zero and one cycle, preserving the initialized registers and memory.

[标准输出 / stdout](../题目/workspace/samples/02_c_bad_opcode/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/02_c_bad_opcode/expected_stderr.bin)

### 3. GHOST 零周期上限 / Handle the GHOST zero-cycle limit

15000000 对应的执行使周期达到 3 并触发 RUN 0 的上限。按样例报告 limit，PC 保持 0。

The execution of 15000000 reaches three cycles and hits the RUN 0 bound. Report limit with PC zero as in the sample.

[标准输出 / stdout](../题目/workspace/samples/03_c_limit/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/03_c_limit/expected_stderr.bin)

## 参考解答

[解答源码](ghost.py)来自原对局的 ChatGPT 答案压缩包。

**公开样例通过。** 实际复跑为 **3/3** 组原始公开样例。参考解答按一步一条指令解释指令区和寄存器状态，并单独处理陷阱、周期上限与内存摘要。每次 RUN 从 INIT 保存的初态重新开始。

## Reference solution

The [submitted source](ghost.py) is the file from the original ChatGPT contest answer archive.

**Public samples pass.** The recorded rerun is **3/3** original public samples. The submission interprets instructions against the saved initial code and register state and implements trap reporting, cycle accounting, and memory hashing. Each RUN replays from the state saved by INIT.

[完整解答 / Solution](ghost.py)
