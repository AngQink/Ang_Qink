# 带索引的二进制账本编解码与恢复 / Encoding and Recovery of an Indexed Binary Ledger

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将文件分为头、数据块、索引和尾部。逐层验证字段边界与 CRC-32C，再解释压缩负载和记录。偏移报告应来自出错字段在文件中的实际位置，多个错误同时存在时按题面优先级选择。
2. 构建时规范化 Unicode 键，按题面排序和去重，再划分记录块。规范 LZ 编码的候选范围、并列规则、长度和标记字节共同决定输出；允许多种解码输入并不意味着编码结果可任意选择。
3. 查询利用索引定位块。恢复只接受完整有效的块前缀，再重建合法文件。合并使用与构建一致的记录冲突和规范化规则，因此同一逻辑输入应得到相同字节。

### 验证

[参赛提交](reference/ledger.py)。从本题目录运行 `python 答案/评测/grade.py` 执行 9 项公开测试。 对方原私有判据未留存。

## English

### Solution

1. Separate the header, data blocks, index, and footer. Validate field bounds and CRC-32C at each layer before interpreting compressed payloads or records. Report the actual file offset of a bad field and follow the prescribed precedence when multiple errors exist.
2. Normalize Unicode keys, sort and resolve duplicates as specified, then partition records into blocks. Canonical LZ output depends on the match window, tie-break, lengths, and token bytes. Accepting multiple valid decodings does not permit arbitrary canonical encodings.
3. Use the index to locate blocks for queries. Recovery accepts the complete valid block prefix and rebuilds a valid file. Merge uses the same record conflict and canonicalization rules as build, so equivalent logical input yields the same bytes.

### Verification

[Archived submission](reference/ledger.py). From this problem's directory, run `python 答案/评测/grade.py` to run 9 public tests. The original private suite is unavailable.
