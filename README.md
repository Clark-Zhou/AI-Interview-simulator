# AI Interview Simulator

一个面向求职场景的 AI 面试模拟平台。

用户上传简历和目标岗位信息后，系统生成贴合岗位的面试题，模拟多轮问答，并在结束后输出结构化反馈报告，帮助用户发现回答中的问题并持续改进。

## Testing

Backend testing steps are documented in `docs/testing.md`.

- Automated regression: `python -m unittest tests.test_sessions_api -v`
- Manual smoke: verify `/health`, `POST /api/sessions`, `GET /api/sessions/{id}`, `GET /api/sessions/{id}/questions`

Run automated tests first after backend changes, then run one smoke test pass.

## Why This Project

很多面试练习工具只能“出题”，但很难给出真正有用的反馈。这个项目的目标不是做一个简单聊天机器人，而是做一个围绕真实面试流程设计的系统：

- 根据简历和 JD 生成更贴近目标岗位的问题
- 在面试过程中支持追问，而不是固定题库问答
- 对回答内容、表达质量和岗位匹配度做结构化分析
- 输出可复盘的面试报告，帮助用户进行下一轮练习

## MVP Goal

MVP 版本只验证一条最核心的主链路：

1. 用户提交简历内容和目标岗位信息
2. 系统生成一组面试问题
3. 用户逐题作答
4. 系统对每题回答生成反馈
5. 系统输出一次完整模拟面试的总结报告

这个版本先不追求复杂功能，而是优先验证：

- 用户是否能顺畅完成一次模拟面试
- 生成的问题是否足够贴合岗位
- 反馈是否具体到能帮助用户改进回答

## Target Users

- 正在准备实习或校招的本科生、研究生
- 想针对特定岗位进行面试训练的求职者
- 希望反复打磨项目介绍、自我介绍和行为题回答的人

## MVP Scope

### In Scope

- 简历文本输入
- 岗位名称与 JD 输入
- 基于输入生成 5 到 8 个面试问题
- 文本回答模式
- 每题反馈
- 整体面试总结报告
- 历史记录保存

### Out of Scope

以下内容不进入第一版，避免项目范围失控：

- 语音输入与语音评分
- 实时视频面试
- 多模型切换
- 复杂权限系统
- 社交、分享、排行榜
- 企业端面试官后台

## Core User Flow

### 1. Create Session

用户输入：

1. 简历内容
2. 目标岗位
3. 岗位描述（JD）
4. 面试类型（如项目面/行为面/综合面）

系统创建一场新的模拟面试。

### 2. Generate Questions

系统根据简历和 JD 生成问题，问题重点围绕：

- 自我介绍
- 项目经历深挖
- 技术细节追问
- 行为面试问题
- 岗位匹配相关问题

### 3. Answer Questions

用户按顺序回答问题，MVP 先支持文本输入。

### 4. Evaluate Answers

系统对每道题输出反馈，例如：

- 是否切题
- 是否有足够细节
- 是否体现个人贡献
- 是否贴近目标岗位
- 如何改进表达

### 5. Generate Report

一轮面试结束后，系统输出总结报告，包括：

- 总体评价
- 各题反馈汇总
- 用户优点
- 主要问题
- 后续练习建议

## Functional Requirements

### Frontend

- 首页介绍项目价值
- 创建模拟面试表单
- 面试问答页面
- 面试结果报告页面
- 历史记录页面

### Backend

- 接收简历/JD/岗位信息
- 生成问题
- 保存面试会话和回答
- 生成单题反馈与总结报告
- 提供历史记录查询接口

### AI Layer

- 简历与 JD 信息整理
- 问题生成
- 回答评估
- 总结报告生成

## Non-Functional Requirements

- 响应时间可接受，单次生成问题和反馈不应过慢
- 提示词和输出结构应尽量稳定
- 系统应保留历史记录，便于复盘
- 基础错误处理清晰，避免生成失败时页面卡死

## Technical Decisions

这一部分不是“可能会用什么”，而是先把 MVP 默认方案定下来，后续实现尽量按这个版本推进。

### MVP Default Stack

- Frontend: React + TypeScript
- Frontend build tool: Vite
- Frontend routing: React Router
- UI: Tailwind CSS
- Backend language: Python
- Backend framework: FastAPI
- Database for local development: SQLite
- Database for deployment: PostgreSQL
- ORM: SQLAlchemy
- Authentication: 暂不做完整登录系统，MVP 可先使用本地匿名会话或简单 demo 用户
- AI provider for MVP: SiliconFlow
- AI integration protocol: OpenAI-compatible API
- Deployment:
  - Frontend: Vercel
  - Backend: Render 或 Railway
  - Database: Neon / Supabase Postgres / Railway Postgres

### Why This Stack

- `React + TypeScript`
  - 适合做表单、问答、报告页这类交互型前端
  - 前端岗位和全栈项目里都非常常见，长期可用性强
  - 生态成熟，适合个人项目快速上线
- `Vite`
  - 现在 React 项目中非常主流，开发体验好
  - 适合 MVP 快速开发，不需要为了第一版承担额外复杂度
- `Python + FastAPI`
  - 写 AI 工作流接口、表单接口和 CRUD 都比较直接
  - 文档生成和调试体验好
  - Python 在 AI 应用开发里仍然是最主流语言之一
- `SQLite`
  - 适合当前单人使用的 MVP，配置简单，开发成本低
  - 数据可以直接落到本地数据库文件，便于先把产品跑通
- `PostgreSQL`
  - 作为后续部署目标数据库，更适合线上托管和扩展
- `SQLAlchemy`
  - 让代码同时兼容本地 SQLite 和后续 PostgreSQL
  - 在 Python 后端生态里足够主流、稳定，长期维护风险低
- `SiliconFlow + OpenAI-compatible API`
  - 先使用你现有余额，能更快验证 MVP
  - 接口层保持兼容，后续切换其他提供商成本更低

### Stack Selection Principle

这套技术栈遵循几个原则：

- 足够主流，能在招聘市场和开源社区里被广泛识别
- 未来几年仍然大概率有持续使用价值
- 不选明显过时、只在旧项目里常见的方案
- 不选过于超前、生态和资料都还不稳定的方案

按这个标准，MVP 当前不考虑：

- 过重的全栈框架和复杂微服务拆分
- 只在少数团队中试验的新工具链
- 对个人项目收益不高的炫技型基础设施

## Model Strategy

MVP 不建议一开始就上多模型编排。第一版先用一个主模型打通完整链路，再根据效果决定是否拆分。

### Tasks The Model Handles

MVP 里模型主要负责三件事：

1. 根据简历 + JD 生成问题
2. 根据用户回答生成单题反馈
3. 在整场面试结束后生成总结报告

### MVP Default Model Choice

第一版建议采用：

- 一个通用文本模型，统一负责问题生成、回答评估和总结报告
- 接口层使用 provider adapter，业务代码不直接耦合具体厂商 SDK

默认可以按下面的思路实现：

- `LLM_PROVIDER`: siliconflow
- `LLM_BASE_URL`: `https://api.siliconflow.cn/v1`
- `LLM_MODEL`: 先选择一个通用聊天模型，后续按成本和效果再替换

也就是说，代码层面要把“调用谁”做成配置，而不是写死在业务逻辑里。

### Why Not Multi-Model In MVP

- 会显著增加提示词、路由和调试复杂度
- 你很难判断问题到底出在 prompt、模型选择还是业务逻辑
- 对个人项目第一版来说，最重要的是把完整体验做出来，而不是堆复杂架构

### Model Output Requirements

无论底层接哪个模型，MVP 都应该要求输出尽量结构化，便于前端展示和后端存储。

例如可以要求模型输出：

- `question_text`
- `question_type`
- `feedback_summary`
- `strengths`
- `issues`
- `improvement_suggestion`
- `overall_summary`

### Prompting Principle

MVP 阶段先把 prompt 设计成 3 类：

- 问题生成 prompt
- 单题评估 prompt
- 总结报告 prompt

每类 prompt 都应尽量做到：

- 输入字段明确
- 输出字段固定
- 尽量避免自由发挥式长文本

## Suggested Deployment Strategy

为了降低部署复杂度，MVP 推荐：

- 前端单独部署
- 后端单独部署
- 数据库托管
- 模型调用只走后端，不在前端暴露 key

这套方案的优点是实现成本低、资料多、适合个人项目快速迭代。

## Storage Strategy

当前 MVP 虽然只有你一个人使用，但历史记录仍然建议落数据库，而不是只放在前端内存或零散文件里。

- 本地开发阶段使用 `SQLite`
- 数据库存储路径默认是 `backend/data/app.db`
- 存储内容包括：
  - 每一场模拟面试
  - 生成的问题
  - 你的回答
  - AI 返回的逐题反馈
  - 最终总结报告

这意味着：即使只有一个用户，历史记录和报告依然会被长期保存，后面也可以自然扩展到“历史回顾”和“趋势分析”。

## Data Model Draft

MVP 可以先围绕下面几个核心实体设计：

- `users`
  - 用户基础信息
- `interview_sessions`
  - 一次模拟面试的配置与状态
- `questions`
  - 某次面试生成的问题
- `answers`
  - 用户对问题的回答
- `feedback_reports`
  - 单题反馈和最终总结

## API Draft

MVP 可以先按下面的接口拆分：

- `POST /sessions`
  - 创建一场模拟面试
- `POST /sessions/{id}/generate-questions`
  - 生成问题
- `GET /sessions/{id}/questions`
  - 获取问题列表
- `POST /questions/{id}/answer`
  - 提交回答并生成反馈
- `GET /sessions/{id}/report`
  - 获取本场面试总结报告
- `GET /sessions`
  - 获取历史面试记录

## Success Criteria

如果 MVP 达到下面这些标准，就说明第一版是成立的：

- 用户可以独立完成一次完整模拟面试
- 生成的问题与简历/JD 有明显相关性
- 每题反馈不是空话，能指出至少 1 到 2 个具体问题
- 最终报告能给出明确改进建议
- 整个流程可以稳定重复使用

## Roadmap

### Phase 1: MVP

- 文本版模拟面试
- 问题生成
- 单题反馈
- 总结报告
- 历史记录

### Phase 2

- 追问机制
- 更细粒度评分维度
- STAR 行为题分析
- 更好的报告结构

### Phase 3

- 语音输入
- 语速/停顿分析
- 不同岗位模板
- 面试表现趋势分析

## Project Structure

当前项目骨架如下：

```text
.
├─ .gitignore
├─ README.md
├─ frontend/
│  ├─ .env.example
│  ├─ index.html
│  ├─ package.json
│  ├─ tsconfig.json
│  └─ src/
│     ├─ App.tsx
│     ├─ main.tsx
│     ├─ styles.css
│     ├─ components/
│     │  └─ Layout.tsx
│     ├─ pages/
│     │  ├─ CreateSessionPage.tsx
│     │  ├─ HistoryPage.tsx
│     │  ├─ InterviewPage.tsx
│     │  └─ ReportPage.tsx
│     ├─ services/
│     │  └─ api.ts
│     └─ types/
│        └─ interview.ts
├─ backend/
│  ├─ .env.example
│  ├─ pyproject.toml
│  ├─ data/
│  │  └─ .gitkeep
│  ├─ tests/
│  │  └─ __init__.py
│  └─ app/
│     ├─ __init__.py
│     ├─ main.py
│     ├─ api/
│     │  ├─ __init__.py
│     │  └─ routes/
│     │     ├─ __init__.py
│     │     ├─ health.py
│     │     └─ sessions.py
│     ├─ core/
│     │  ├─ __init__.py
│     │  └─ config.py
│     ├─ db/
│     │  ├─ __init__.py
│     │  ├─ base.py
│     │  └─ session.py
│     ├─ llm/
│     │  ├─ __init__.py
│     │  ├─ client.py
│     │  └─ providers/
│     │     ├─ __init__.py
│     │     └─ siliconflow.py
│     ├─ models/
│     │  ├─ __init__.py
│     │  └─ interview.py
│     ├─ schemas/
│     │  ├─ __init__.py
│     │  └─ interview.py
│     └─ services/
│        ├─ __init__.py
│        ├─ interview_service.py
│        └─ report_service.py
└─ docs/
   └─ architecture.md
```

### File Responsibilities

- `.gitignore`
  - 忽略依赖目录、本地环境变量和本地 SQLite 数据库文件
- `README.md`
  - 项目总说明、MVP 边界、技术决策和目录说明
- `frontend/.env.example`
  - 前端本地环境变量示例，当前主要是后端 API 地址
- `frontend/package.json`
  - 前端依赖和运行脚本定义
- `frontend/tsconfig.json`
  - 前端 TypeScript 编译配置
- `frontend/index.html`
  - Vite 前端入口 HTML
- `frontend/src/main.tsx`
  - React 应用挂载入口
- `frontend/src/App.tsx`
  - 前端路由总入口
- `frontend/src/styles.css`
  - 当前全局样式占位文件
- `frontend/src/components/Layout.tsx`
  - 页面公共布局，例如头部导航
- `frontend/src/pages/CreateSessionPage.tsx`
  - 创建模拟面试的页面
- `frontend/src/pages/InterviewPage.tsx`
  - 面试问答主页面
- `frontend/src/pages/ReportPage.tsx`
  - 单场面试总结报告页面
- `frontend/src/pages/HistoryPage.tsx`
  - 历史记录页面
- `frontend/src/services/api.ts`
  - 前端请求后端 API 的封装入口
- `frontend/src/types/interview.ts`
  - 前端共享类型定义
- `backend/.env.example`
  - 后端环境变量示例，包括数据库地址和 SiliconFlow 配置
- `backend/pyproject.toml`
  - 后端依赖和 Python 项目配置
- `backend/data/.gitkeep`
  - 保留本地数据库目录，后续 `app.db` 会默认落在这里
- `backend/tests/__init__.py`
  - 后端测试目录占位
- `backend/app/main.py`
  - FastAPI 应用入口
- `backend/app/api/routes/health.py`
  - 健康检查接口
- `backend/app/api/routes/sessions.py`
  - 面试会话相关接口入口
- `backend/app/core/config.py`
  - 项目配置中心，读取数据库和模型相关配置
- `backend/app/db/base.py`
  - SQLAlchemy 模型基类
- `backend/app/db/session.py`
  - 数据库引擎和会话工厂
- `backend/app/models/interview.py`
  - 面试会话等数据库模型定义
- `backend/app/schemas/interview.py`
  - 接口请求/响应的数据结构定义
- `backend/app/services/interview_service.py`
  - 面试流程相关业务逻辑
- `backend/app/services/report_service.py`
  - 报告生成与汇总逻辑
- `backend/app/llm/client.py`
  - 统一的 LLM 调用入口
- `backend/app/llm/providers/siliconflow.py`
  - SiliconFlow 提供商适配层
- `docs/architecture.md`
  - 后续架构说明文档存放处

## Current Status

当前处于项目定义阶段，下一步优先事项：

1. 明确 MVP 功能边界
2. 设计页面与接口
3. 定义数据库表结构
4. 搭建前后端项目骨架

## Notes

README 不一定是你写的“第一个文档”，但它通常应该是最先完成的核心文档之一。

原因很简单：

- README 定义项目要解决什么问题
- README 帮你收敛 MVP 边界
- README 也是之后 GitHub 展示时别人最先看到的内容

对个人项目来说，比较合理的启动顺序通常是：

1. README
2. MVP 功能清单
3. 页面/API/数据库草图
4. 项目初始化和编码

所以先写 README 是对的，而且很有必要。


