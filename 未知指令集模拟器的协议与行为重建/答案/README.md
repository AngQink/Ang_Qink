# 未知指令集模拟器的协议与行为重建

**Protocol and Behavior Reconstruction for an Undocumented Virtual Machine**

## 参考解答

[解答源码](ghost.py)来自原对局的 ChatGPT 答案压缩包。

**公开样例通过。** 实际复跑为 **3/3** 组原始公开样例。参考解答按一步一条指令解释指令区和寄存器状态，并单独处理陷阱、周期上限与内存摘要。每次 RUN 从 INIT 保存的初态重新开始。

## Reference solution

The [submitted source](ghost.py) is the file from the original ChatGPT contest answer archive.

**Public samples pass.** The recorded rerun is **3/3** original public samples. The submission interprets instructions against the saved initial code and register state and implements trap reporting, cycle accounting, and memory hashing. Each RUN replays from the state saved by INIT.

[完整解答 / Solution](ghost.py)
