# AGENTS 统一规范

本文件用于约束 Agent 在当前工作区内的行为。

## 项目路径

- `./src`: 项目源代码目录。
- `./tests`: 项目测试代码目录,按照 `units`, `integration` 和 `e2e` 文件夹分类存放。
- `./docs`: 项目文档目录
  - `./docs/agent_guide`: ai 代理工作时的指导性文件
    - `code_style.md`: 用于定义代码的质量标准，review 代码时的参考； 
    - `develop_guide.md`: 文件，定义了具体的 harness 规范和代码层级，是整个项目的顶层指导和必须始终遵守的规范。
  - `./docs/project`: 项目相关文档目录，存放设计文档
  - `./docs/ref`: 项目相关文档目录，存放参考文档
- `./todo.md`: 短期待讨论与待明确事项清单，不进入版本控制。

## 短期 todo 维护职责

- Agent 应维护工作区根目录下的 `./todo.md`。
- `./todo.md` 只记录短期内会回到讨论或处理的“稍后讨论”“稍后明确”事项，通常应是几个小时以内工作量会轮到的内容。
- 长期或暂不进入近期工作的事项，应记录到 `./docs/project/00-长期计划.md`，不要堆积在 `./todo.md`。
- Agent 在推进需求、设计或实现时，应主动提醒用户回顾 `./todo.md` 中仍未处理的事项。
- `./todo.md` 应加入 `.gitignore`，避免提交到仓库。

## Commit 格式要求

- 提交信息必须使用多行 `-m` 参数。
- 第 1 行 `-m` 用于宏观介绍整体变更，便于快速识别本次提交目的。
- 后续 `-m` 用于简要列出关键改动点与影响范围，便于追踪，避免过于冗长。

**示例:**

```bash
git commit -m "feat: 新增XXX能力" -m "docs: ..." -m "chore: ..."
```

## Python 与依赖安装强约束（uv）

- 所有 Python 相关操作**必须**通过 `uv` 执行，包括子代理（sub agents）。
- 禁止直接使用 `python`、`pip`、`pip3`、`poetry`、`conda` 等命令进行安装或运行。
- Python 依赖必须依赖 `uv` 本身管理，禁止 Agent 手动编辑 `pyproject.toml` 中的依赖列表来新增、删除或调整依赖。
- 如需新增、移除或更新 Python 依赖，Agent 应给出或执行对应的 `uv add`、`uv remove`、`uv sync` 等命令，让 `uv` 负责修改 `pyproject.toml` 与锁文件。

**常用命令:**

| 用途     | 命令              |
| -------- | ----------------- |
| 运行脚本 | `uv run xxx.py`   |
| 安装依赖 | `uv add <pkg>`    |
| 移除依赖 | `uv remove <pkg>` |
| 同步环境 | `uv sync`         |

**依赖安装范围限制:**

- skill 中涉及的依赖与外部工具，仅允许 Python 生态依赖通过 `uv` 安装与管理。
- 也仅允许通过 `npm` 或 `npx` 安装到工作区根目录的依赖。
- 禁止全局安装（如 `npm -g`）以及系统级安装（如 `apt`、`yum`、`brew`），除非用户明确批准。
- 若依赖需要系统级工具且当前环境未安装，Agent 应先告知用户并提出替代方案或等待用户指示，不得自行越界安装。

## 开发过程中的代码检查（Task）

- 每次修改代码后（新增文件、编辑文件、重构等），Agent **必须**主动执行 `check-code` task 进行代码检查，确保代码质量。
- `check-code` task 定义在 `.vscode/tasks.json` 中，按顺序执行：
  1. `ruff format` — 自动格式化代码
  2. `ruff check` — lint 检查
  3. `basedpyright` — 类型检查
- 执行方式：使用 `run_task` 工具运行 `check-code` task。
- 若 task 执行失败（如存在 lint 错误或类型错误），Agent 应修复问题后重新运行，直至全部通过。
- 不可跳过程序运行或提交前省略代码检查。
- 若项目尚未创建 `src` 或 `tests` 目录导致 task 报错，属于正常情况，创建源代码后即恢复。
