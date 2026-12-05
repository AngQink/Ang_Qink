# 变体指令集模拟器的协议与行为重建

**Protocol and Behavior Reconstruction for a Variant Virtual Machine**

## 参考解答

[解答源码](ghost.py)来自原对局的 ChatGPT 答案压缩包。

**公开样例通过。** 实际复跑为 **3/3** 组原始公开样例。当时单独为变体编写了解码与执行逻辑。提交实现保留 64 位寄存器语义，在每次 RUN 时重建设备状态，按协议输出陷阱、周期和内存摘要。

## Reference solution

The [submitted source](ghost.py) is the file from the original ChatGPT contest answer archive.

**Public samples pass.** The recorded rerun is **3/3** original public samples. The submission has its own decoder and execution semantics for this variant. It preserves 64-bit registers, reconstructs machine state for every RUN, and formats trap, cycle, and memory-hash results.

[完整解答 / Solution](ghost.py)
