# Version Log

> 说明：本文件只记录“已经发生并完成验收的代码/文档更新”，不记录未来需求。

## Versioning Rules

- `#1` 表示 MVP 产品可用版本（完整主链路可演示）。
- `#0.x` 表示 MVP 之前的迭代版本（如 `#0.1`、`#0.15`、`#0.2`）。
- 每次更新完成后再追加记录；未完成事项不写入本文件。
- 每条记录应关联需求文档：`docs/requirements/*.md`。

## Entries

### #0.05 (Done)

- 日期：2026-03-16
- 类型：文档治理与迭代规范初始化
- 变更：
  - 新增版本记录文件 `docs/version.md`
  - 新增需求目录 `docs/requirements/`
  - 新增 `#0.1` 需求计划文档（按 phase 拆分、含测试点与验收指标）
- 关联需求文档：`docs/requirements/0.1.md`
- 备注：后续 #0.1 代码完成后，新增 `#0.1 (Done)` 记录，补充实际接口与测试结果。

### #0.1 (Done)

- 日期：2026-03-23
- 类型：后端最小可用链路落地（MVP 前版本）
- 关联需求文档：`docs/requirements/0.1.md`
- 变更摘要：
  - Phase 1：完成数据与模型底座
    - 新增 `InterviewQuestion` 模型
    - 建立 `InterviewSession (1) -> InterviewQuestion (N)` 关系
    - 增加 `get_db()` 依赖与生命周期管理
    - 启动阶段接入自动建表 `Base.metadata.create_all(...)`
    - 补齐会话/问题响应 schema
  - Phase 1 补丁：补齐 SQLite 可写性 fail-fast 检查
    - 目录可写/文件可写性异常时，启动即报错并阻断
  - Phase 2：完成服务层与规则化出题
    - 实现 `create_session` / `generate_questions` / `get_session` / `get_questions`
    - `interview_type` 模板化生成固定 5 题
    - `get_questions` 始终按 `order_no` 升序
    - 幂等处理：已有题目则直接返回，不重复写入
    - 新增 `SessionNotFoundError` 统一会话不存在行为
  - Phase 3：完成 API 接口落地
    - `POST /api/sessions`：创建会话并返回 `session_id`
    - `GET /api/sessions/{session_id}`：查询会话详情
    - `GET /api/sessions/{session_id}/questions`：查询有序题目列表
    - 将 `SessionNotFoundError` 统一映射为 404，参数校验错误保持 422
  - Phase 4：完成测试与回归验收
    - 新增 `backend/tests/test_sessions_api.py`
    - 自动化测试覆盖 5 条核心链路并通过
    - 手动 smoke test（`/health` + 3 个会话接口）通过
    - 同步更新 `docs/filepaths.md`
- 测试结论：
  - 自动化测试：`backend/tests/test_sessions_api.py` 5/5 通过
  - smoke test：通过（创建 -> 查询会话 -> 查询题目链路可用）
- 已知说明：
  - 当前测试以进程级 HTTP 集成为主，执行时间较单元测试更长
  - 并发重复生成场景未做数据库级唯一约束，后续版本可补强
