# 带索引的二进制账本编解码与恢复 / Encoding and Recovery of an Indexed Binary Ledger

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 构建空账本 / Build an empty ledger

零记录仍需完整文件头、空索引和尾部校验信息。该样例产物共 60 字节。

Zero records still require a complete header, empty index and checksum footer. The sample is 60 bytes.

### 2. 构建 Unicode 账本 / Build a Unicode ledger

按格式排序记录，把键和值编码为 UTF-8；长度、偏移和校验值都以字节为单位计算。

Sort records as specified, encode UTF-8 and compute lengths, offsets and checksums in bytes.

### 3. 扫描 Unicode 记录 / Scan Unicode records

按索引顺序解码块，按题面序列化 JSON 记录。Unicode 转义和换行也影响字节对比。

Decode blocks in index order and serialize each record as specified. Unicode escaping and line endings matter.

### 4. 验证完整账本 / Verify a complete ledger

依次核对文件头、索引、块边界和校验值。样例完整，进入成功分支。

Validate header, index, block boundaries and checksums. The sample passes and takes the success branch.

### 5. 检测头部错误魔数 / Detect invalid magic

先在偏移 0 比对文件魔数。全零首部直接命中 BAD_MAGIC，无需继续解析块。

Compare magic at byte zero first. The zero header fails immediately before any block parsing.

### 6. 查询不存在的键 / Look up a missing key

索引只能定位候选块，仍要核对完整键。找不到匹配时输出 JSON null。

Use the index to find candidate blocks, then compare full keys. Emit JSON null when none match.

### 7. 账本统计输出 / Report ledger statistics

读取头部和索引得到记录数、块数，用文件的实际长度作为 bytes。

Read the record and block counts from the header and index. Set bytes from the actual file length.

### 8. 恢复损坏账本 / Recover a torn ledger

从可恢复记录重建 blocks 和索引，最后输出 RECOVERED 加计数。样例验证二进制结果也验证恢复报告。

Rebuild blocks and the index from recoverable records. Emit RECOVERED and the count; verify both file bytes and the report.

### 9. 命令缺失时的退出行为 / Handle a missing command

开始先解析子命令和参数；缺子命令走用法错误分支。

Validate the subcommand and arguments before processing data. Missing a subcommand takes the usage error branch.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 将文件分为头、数据块、索引和尾部。逐层验证字段边界与 CRC-32C，再解释压缩负载和记录。偏移报告应来自出错字段在文件中的实际位置，多个错误同时存在时按题面优先级选择。
2. 构建时规范化 Unicode 键，按题面排序和去重，再划分记录块。规范 LZ 编码的候选范围、并列规则、长度和标记字节共同决定输出；允许多种解码输入并不意味着编码结果可任意选择。
3. 查询利用索引定位块。恢复只接受完整有效的块前缀，再重建合法文件。合并使用与构建一致的记录冲突和规范化规则，因此同一逻辑输入应得到相同字节。

## English

### Solution

1. Separate the header, data blocks, index, and footer. Validate field bounds and CRC-32C at each layer before interpreting compressed payloads or records. Report the actual file offset of a bad field and follow the prescribed precedence when multiple errors exist.
2. Normalize Unicode keys, sort and resolve duplicates as specified, then partition records into blocks. Canonical LZ output depends on the match window, tie-break, lengths, and token bytes. Accepting multiple valid decodings does not permit arbitrary canonical encodings.
3. Use the index to locate blocks for queries. Recovery accepts the complete valid block prefix and rebuilds a valid file. Merge uses the same record conflict and canonicalization rules as build, so equivalent logical input yields the same bytes.

[完整解答 / Solution](ledger.py)
