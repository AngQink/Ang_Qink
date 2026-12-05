# 事务键值存储与预写日志恢复 / Transactional Key-Value Storage and Write-Ahead Log Recovery

## 小题解析 / Solutions by subproblem

逐题解析与题面编号对应。完整可运行实现见本目录的 Python 文件。

The numbered explanations follow the problem statement. The runnable solution is the Python file in this directory.

### 1. 重启后读取空字符串 / Read an empty value after restart

首次提交版本应为 1。WAL 中照常记录空字符串及键的 UTF-8 字节，重启时重放已提交记录，返回空字符串。缺失键才返回 null。

The first commit is version 1. Record the empty string and the UTF-8 key in the WAL; replay the commit on restart and return the empty string. A missing key yields null.

### 2. 固定事务的读取快照 / Keep a transaction snapshot stable

A 按 begin 时的版本读取。B 的提交版本晚于 A 的快照，A 的查询仍返回 null。

Use A's begin version for visibility. B commits after that version, so A still reads null.

### 3. 记录空区间扫描 / Track phantoms in an empty scan

空扫描也登记整个范围。moon 落在已读区间且在快照之后被提交，A 的 commit 返回 conflict。

Register the scanned interval even if it returned nothing. The newer moon write intersects it, so A reports conflict.

### 4. 保存点回滚与读依赖 / Keep read dependencies after rollback

保存点恢复私有写入；已观察的读依赖不会被撤销。B 的删除留下新版本，触发 A 的 conflict。

Restore staged writes from the savepoint and retain observed reads. B's deletion records a newer version, so A reports conflict.

### 5. 截掉半写日志再提交 / Trim a torn tail before appending

恢复时扫描到最后一个完整有效帧，保留原前缀并截掉残缺长度字段。新提交从该位置追加，再次恢复能读到 b=2。

Preserve the prefix through the last valid frame and truncate the torn length field before appending. The next replay recovers b=2.

[中文](#中文) · [English](#english)

## 中文

### 解析

1. 每次事务起始记录当前提交版本。键的历史为按版本排序的值及删除标记，用二分查找快照中的可见值，并让事务自己的写入覆盖历史读。区间扫描合并自己的写集合与快照视图。
2. 提交前检查已读键、扫描区间及要写入的键是否发生题面规定的冲突。区间外的更新不能导致冲突，区间内新出现的键可能形成幻读。先写入并同步完整 WAL 帧，再发布内存状态。
3. 恢复时按顺序解析帧，验证长度、校验和、版本与事务体。只重放完整的合法前缀，按题面处理无效尾帧；删除记录仍作为版本历史。参考实现的扫描成本取决于访问的键数，点查询随该键的历史长度对数增长。

## English

### Solution

1. Record the current commit version at transaction start. Keep each key's values and tombstones in version order, then use binary search to read the snapshot, overlaying the transaction's own writes. Range scans merge the write set with the snapshot view.
2. Before committing, check read keys, scanned intervals, and written keys for the conflicts defined in the specification. An update outside a scanned range must not conflict, whereas an insertion inside the range may be a phantom. Append and sync the complete WAL frame before publishing in-memory changes.
3. During recovery, parse frames in order and validate length, checksum, version, and transaction body. Replay the longest valid prefix and handle an invalid suffix as specified. Retain deletions as versioned records. Range-scan cost depends on the number of keys visited, while point lookup is logarithmic in the key's history length.

[完整解答 / Solution](chronicle.py)
