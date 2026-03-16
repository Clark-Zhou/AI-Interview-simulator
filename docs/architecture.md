# AI Interview Simulator 架构基线（As-Is）

## 1. 文档定位

本文档描述当前项目的系统架构基线（As-Is），用于：

- 与 `docs/version.md` 对齐已落地状态
- 与 `docs/requirements/*.md` 对齐后续迭代目标
- 在每次版本更新后快速判断“改了什么、影响哪里”

---

## 2. 系统上下文

当前系统采用前后端分离架构：

1. 前端（React + TypeScript + Vite）
- 负责页面路由、表单交互、结果展示
- 通过 HTTP 调用后端 API

2. 后端（FastAPI + SQLAlchemy）
- 负责业务编排、数据持久化、对接 LLM 抽象层
- 对外提供 REST API

3. 数据库（SQLite，开发期）
- 本地文件数据库，路径默认 `backend/data/app.db`

4. LLM 层（Provider Adapter）
- 当前仅有结构骨架，默认配置指向 SiliconFlow（OpenAI-compatible）
- 业务侧暂未接入真实调用流程

---

## 3. 目录与分层职责

### 3.1 后端分层

- `app/main.py`
  - FastAPI 应用入口，路由注册

- `app/api/routes/`
  - API 路由层：处理请求参数、调用服务层、返回响应

- `app/services/`
  - 业务服务层：承载面试流程编排逻辑（当前为占位）

- `app/models/`
  - ORM 模型层：定义数据库表结构（当前已有 `InterviewSession`）

- `app/schemas/`
  - Pydantic 模型层：定义请求/响应结构（当前有创建会话入参）

- `app/db/`
  - 数据访问基础设施：`engine`、`SessionLocal`、`Base`

- `app/llm/`
  - LLM 抽象与 provider 适配层（当前为占位骨架）

### 3.2 前端分层

- `src/main.tsx`
  - 前端应用挂载入口

- `src/App.tsx`
  - 路由装配（Create/Interview/Report/History）

- `src/pages/`
  - 页面级组件（当前多为占位页面）

- `src/components/`
  - 可复用 UI 组件（当前有 `Layout`）

- `src/services/api.ts`
  - API 请求封装（当前仅 `getHealth`）

- `src/types/`
  - TypeScript 类型定义（面试会话基础类型）

---

## 4. 当前实现状态（2026-03-16）

## 4.1 已实现

1. 后端服务骨架可运行
- FastAPI 应用可启动
- `GET /health` 可用

2. 会话 API 占位
- `POST /api/sessions` 已存在路由与请求模型
- 目前仅返回占位响应，未持久化

3. 数据与配置基础
- SQLAlchemy 基础设施已存在（engine/session/base）
- `InterviewSession` 模型已定义
- 默认环境配置（DB、LLM provider/base_url/model）已存在

4. 前端路由与页面框架
- 路由结构已搭好
- 页面大部分为占位文案

## 4.2 未实现（关键缺口）

1. 后端业务闭环未打通
- 会话创建未真正落库
- 问题生成未实现
- 会话详情/问题列表查询接口未实现

2. LLM 逻辑未落地
- client/provider 只有占位代码

3. 前端业务联调未落地
- 尚未实现创建会话表单提交与数据加载

4. 测试体系未建立
- 缺少面向业务流程的后端测试

---

## 5. 核心数据流（目标形态，#0.1）

`Create Session -> Persist Session -> Generate Questions -> Persist Questions -> Query Session/Questions`

详细流程：

1. 前端提交创建请求（role、job_description、resume_text、interview_type）
2. 后端创建 `interview_session`
3. 后端基于规则生成问题列表（MVP 阶段先不走真实 LLM）
4. 后端持久化问题并返回 `session_id`
5. 前端根据 `session_id` 拉取会话详情与问题列表

---

## 6. 当前数据模型基线

## 6.1 已存在

- `interview_sessions`
  - 字段：`id`、`role`、`job_description`、`resume_text`、`interview_type`、`status`

## 6.2 #0.1 计划新增

- `interview_questions`（命名可按实现调整）
  - 字段建议：`id`、`session_id`、`question_text`、`question_type`、`order_no`

---

## 7. API 基线

## 7.1 已有接口

- `GET /health`
- `POST /api/sessions`（当前占位）

## 7.2 #0.1 目标接口

- `POST /api/sessions`
  - 真正创建会话并生成问题

- `GET /api/sessions/{session_id}`
  - 查询会话详情

- `GET /api/sessions/{session_id}/questions`
  - 查询问题列表（有序）

---

## 8. 架构约束与原则

1. 分层约束
- 路由层不直接写复杂业务逻辑
- 业务逻辑统一收敛到 `services`
- LLM 调用统一通过 `llm` 适配层，避免业务层耦合具体厂商

2. 迭代约束
- 先规则化跑通，再接真实 LLM
- 每次版本更新后：
  - 在 `docs/requirements/<version>.md` 记录计划与 phase
  - 完成后在 `docs/version.md` 记录实际变更

3. 数据约束
- MVP 阶段优先确保“可追溯与可复盘”，所有关键对象应落库

---

## 9. 与版本文档的关系

- 需求计划：`docs/requirements/0.1.md`
- 版本记录：`docs/version.md`

本架构文档不替代需求文档；它只维护“当前系统长什么样”和“近期架构演进方向”。
