# 变体指令集模拟器的协议与行为重建

**Protocol and Behavior Reconstruction for a Variant Virtual Machine**

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 执行变体的停机指令 / Execute the variant HALT

变体使用 07000000 停机，成功状态的 PC 和周期都为 4。输出寄存器和变体自己的内存哈希。

Decode the variant's 07000000 as HALT with PC four and four cycles. Emit the registers and the variant's memory digest.

[标准输出 / stdout](../题目/workspace/samples/01_c_halt/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/01_c_halt/expected_stderr.bin)

### 2. 报告变体的非法操作码 / Report an invalid variant opcode

用变体的指令表检查 0b000000，立即报告 bad_opcode，PC 为 0，周期 1，初始内存状态用于哈希。

Decode 0b000000 with the variant's instruction table. Report bad_opcode at PC zero after one cycle and hash the initialized memory.

[标准输出 / stdout](../题目/workspace/samples/02_c_bad_opcode/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/02_c_bad_opcode/expected_stderr.bin)

### 3. 变体的零周期上限 / Handle the variant's zero-cycle limit

16000000 的周期成本在 RUN 0 下触发 limit。按变体计数，PC 为 0、周期为 5。

The cost of 16000000 reaches the RUN 0 bound. Report limit at PC zero and five cycles using the variant's timing.

[标准输出 / stdout](../题目/workspace/samples/03_c_limit/expected_stdout.bin) · [标准错误 / stderr](../题目/workspace/samples/03_c_limit/expected_stderr.bin)

## 参考解答

[解答源码](ghost.py)来自原对局的 ChatGPT 答案压缩包。

**公开样例通过。** 实际复跑为 **3/3** 组原始公开样例。当时单独为变体编写了解码与执行逻辑。提交实现保留 64 位寄存器语义，在每次 RUN 时重建设备状态，按协议输出陷阱、周期和内存摘要。

## Reference solution

The [submitted source](ghost.py) is the file from the original ChatGPT contest answer archive.

**Public samples pass.** The recorded rerun is **3/3** original public samples. The submission has its own decoder and execution semantics for this variant. It preserves 64-bit registers, reconstructs machine state for every RUN, and formats trap, cycle, and memory-hash results.

[完整解答 / Solution](ghost.py)
