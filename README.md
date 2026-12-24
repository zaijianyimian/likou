# Likou · 算法刷题记录

个人算法题解与笔试练习仓库，主要使用 Python，同时维护 Java 实现。保留历次练习的不同版本，方便复习、对照思路与回顾进度。

## 目录导航

| 题库 / 分类 | Python | Java |
| --- | --- | --- |
| LeetCode | [251 个练习文件（含插件题目与重做版本）](python/leetcode/) | [6 个题解](java/src/main/java/com/ming/likou/leetcode/) |
| LCR | [194 个练习文件](python/lcr/) | — |
| NeetCode | [155 个练习文件](python/neetcode/)（14 本地 + 141 平台提交） | [5 个本地题解](java/src/main/java/com/ming/likou/neetcode/) + [136 个平台提交](java/neetcode/submissions/) |
| 企业笔试 | [29 个练习文件](python/interviews/) | [2 个练习文件](java/src/main/java/com/ming/likou/interviews/) |

> 文件数不等于独立题目数或通过数；部分文件是重做版本或尚未完成的草稿。

```text
likou/
├── python/
│   ├── leetcode/
│   │   ├── 0001-0500/       # 每 500 道题按题号划分
│   │   ├── 0501-1000/
│   │   ├── ...
│   │   ├── editor/          # LeetCode 插件生成的题解及题目文档
│   │   └── misc/            # 无法确定标准题号的练习
│   ├── lcr/                 # LCR 专题
│   ├── neetcode/            # 本地编号练习
│   │   └── submissions/    # NeetCode 平台提交（题库 / 题目 / 版本）
│   └── interviews/          # 公司 / 年份或场次
├── java/
│   ├── neetcode/
│   │   └── submissions/    # 原始 Java 平台提交，独立于 Maven 源码
│   ├── pom.xml
│   └── src/
│       ├── main/java/com/ming/likou/
│       │   ├── leetcode/    # 每道题一个独立的包
│       │   ├── neetcode/
│       │   └── interviews/
│       └── test/java/       # 单元测试与测试草稿
├── docs/                   # NeetCode 提交索引与来源说明
├── pyproject.toml           # Python 环境配置
├── uv.lock                 # Python 依赖锁文件
└── .gitignore
```

## 新增练习约定

- Python LeetCode：`python/leetcode/0001-0500/leetcode-42.py`。重做时另存为 `leetcode-42-YYMMDD.py` 或保留原有版本后缀，不覆盖旧解法。
- Python LCR / NeetCode 本地练习：分别使用 `lcr-001.py`、`neetcode-001.py` 的三位编号格式。平台提交保持原始 `submission-<序号>` 文件名。
- 企业笔试：`python/interviews/公司/年份或场次/code-1.py`；日期不详时使用 `undated`。
- Java LeetCode：`java/src/main/java/com/ming/likou/leetcode/p0042/Solution.java`，包名为 `com.ming.likou.leetcode.p0042`。NeetCode 使用 `neetcode/p010/Solution.java`；独立包让不同题目的 `Solution` 可以在同一个 Maven 模块中编译。
- 不提交 `.idea/`、`target/`、虚拟环境、缓存和本地工具配置。IDE 需要的配置可按本机环境重新生成。

## 本地使用

Python 环境沿用现有项目配置（Python 3.14+）：

```bash
uv sync
uv run python python/leetcode/0001-0500/leetcode-42.py
```

各题独立运行；一些练习使用标准输入，另一些仅提供 `Solution` 类，需自行添加调用或在题库平台提交。使用 LeetCode 插件时，请将本地题解目录调整为新的 `python/leetcode/` 路径并确认插件生成的子目录。

Java 使用 JDK 17+，在仓库根目录执行：

```bash
mvn -f java/pom.xml compile
mvn -f java/pom.xml test
```

Java 类提交至在线判题平台时，可去掉本地 `package` 声明；测试目录仅保留已有测试代码，不表示每题已有测试或验证通过。导入的 NeetCode 原始 Java 提交保存在 Maven 源码集之外，可能依赖平台提供的类型及导入，不改变现有 Maven 构建。

## NeetCode 平台提交

已将原 [neetcode-submissions](https://github.com/zaijianyimian/neetcode-submissions) 仓库的 137 道题、277 个原始提交文件归入本项目。保留全部提交版本及原始内容。参见 [题目索引与迁移说明](docs/neetcode-submissions.md)。原自动同步仓库保持不变；以后如有新提交，需再次同步至本项目。

## 维护说明

本次目录迁移只整理已有练习、依赖配置与 Java 包结构，不替换题解算法。原先未完成的 LeetCode 3933、10 和 30 已补全，并通过本地样例与随机对拍。历史 `.idea` 配置、编译产物和 IDE 示例脚本仍可通过 Git 历史查看。
