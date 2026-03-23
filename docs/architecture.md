# AI Interview Simulator 架构基线（As-Is）

## 1. 文档定位

本文档描述当前已落地架构（As-Is），用于和 `docs/version.md`、`docs/requirements/*.md` 保持一致。

## 2. 当前系统上下文

1. 前端（React + TypeScript + Vite）
- 负责页面与路由框架（当前页面仍以占位为主）
- 通过 HTTP 调用后端 API

2. 后端（FastAPI + SQLAlchemy）
- 已落地会话创建与题目查询主链路
- 通过 services 层承载业务逻辑

3. 数据库（SQLite）
- 默认路径：`backend/data/app.db`
- 启动自动建表，包含可写性 fail-fast 保障

4. LLM 层（Provider Adapter）
- 结构已预留，当前 #0.1 仍以规则化题目生成为主

## 3. 分层职责

### 3.1 后端

- `app/main.py`
  - FastAPI 入口、lifespan 启动、建表初始化
- `app/api/routes/sessions.py`
  - 参数接收、响应组装、异常映射（404/422）
- `app/services/interview_service.py`
  - 会话创建、规则化出题、会话/题目查询、幂等处理
- `app/models/interview.py`
  - `InterviewSession` 与 `InterviewQuestion` ORM 模型及关系
- `app/schemas/interview.py`
  - 请求/响应 schema（含 `CreateSessionResponse`、`SessionResponse`、`QuestionResponse`）
- `app/db/session.py`
  - `engine`、`SessionLocal`、`get_db()`、SQLite 路径与可写性保障

### 3.2 前端

- `src/App.tsx`
  - 页面路由装配
- `src/pages/*`
  - 页面骨架（Create/Interview/Report/History）
- `src/services/api.ts`
  - API 请求封装（当前较轻量）

## 4. 当前已实现能力（#0.1 Done）

1. 数据底座
- `interview_sessions` 与 `interview_questions` 已建模并落库
- 关系：`Session (1) -> Questions (N)`，按 `order_no` 可稳定排序

2. 服务层
- `create_session`
- `generate_questions`（固定 5 题，按 `interview_type` 模板，幂等）
- `get_session`
- `get_questions`
- 不存在会话统一抛 `SessionNotFoundError`

3. API
- `GET /health`
- `POST /api/sessions`
- `GET /api/sessions/{session_id}`
- `GET /api/sessions/{session_id}/questions`

4. 测试
- 自动化测试：`backend/tests/test_sessions_api.py`（5 条核心用例）
- 手动 smoke 测试流程已沉淀在 `docs/testing.md`

## 5. 核心数据流（当前）

`Create Session -> Persist Session -> Generate Questions -> Persist Questions -> Query Session/Questions`

流程说明：

1. 调用 `POST /api/sessions` 创建会话
2. 服务层生成并持久化 5 条题目
3. 调用 `GET /api/sessions/{id}` 获取会话详情
4. 调用 `GET /api/sessions/{id}/questions` 获取有序题目列表

## 6. 当前边界

- 已完成：后端最小可用链路（创建会话 + 查询会话 + 查询题目）
- 未完成：回答提交、逐题反馈、总结报告、前端完整联调

## 7. 架构约束

1. 路由层不承载复杂业务逻辑
2. 业务逻辑收敛在 services 层
3. 先规则化稳定，再接入真实 LLM
4. 每次迭代同步维护：
- 需求：`docs/requirements/*.md`
- 版本：`docs/version.md`
- 测试：`docs/testing.md`
