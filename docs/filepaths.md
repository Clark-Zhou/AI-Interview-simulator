# AI-interview 项目目录结构（当前基线）

```text
AI-interview/                                # 项目根目录，包含前后端代码与文档
├─ .git/                                     # Git 元数据目录，用于版本管理
├─ .gitignore                                # Git 忽略规则配置
├─ README.md                                 # 项目总览、目标范围与技术选型
├─ docs/                                     # 文档目录（架构、版本、需求计划）
│  ├─ architecture.md                        # 当前系统架构基线（As-Is）与近期演进方向
│  ├─ version.md                             # 已完成更新记录（只记录落地变更）
│  ├─ filepaths.md                           # 项目目录结构与职责说明（本文件）
│  ├─ testing.md                             # 后端自动化与手动测试说明
│  ├─ 三步实施计划.md                         # 三步总计划（宏观路线）
│  └─ requirements/                          # 按版本拆分的需求与阶段计划
│     └─ 0.1.md                              # #0.1 需求文档（按 phase 拆分，含测试与验收）
├─ backend/                                  # 后端服务（FastAPI + SQLAlchemy）
│  ├─ .env.example                           # 后端环境变量示例
│  ├─ pyproject.toml                         # Python 依赖与构建配置
│  ├─ data/                                  # 本地运行数据目录（SQLite 文件位置）
│  │  └─ .gitkeep                            # 占位文件，保证空目录可被 Git 跟踪
│  ├─ tests/                                 # 后端测试目录
│  │  ├─ __init__.py                         # 测试包初始化文件
│  │  └─ test_sessions_api.py                # 会话 API 关键流程自动化测试
│  └─ app/                                   # 后端应用核心代码
│     ├─ __init__.py                         # 应用包初始化文件
│     ├─ main.py                             # FastAPI 入口与路由注册
│     ├─ api/                                # API 层
│     │  ├─ __init__.py                      # API 包初始化
│     │  └─ routes/
│     │     ├─ __init__.py                   # 路由包初始化
│     │     ├─ health.py                     # 健康检查接口
│     │     └─ sessions.py                   # 面试会话接口（当前为基础骨架）
│     ├─ core/
│     │  ├─ __init__.py
│     │  └─ config.py                        # 系统配置（DB、LLM provider、model 等）
│     ├─ db/
│     │  ├─ __init__.py
│     │  ├─ base.py                          # SQLAlchemy Base
│     │  └─ session.py                       # engine / SessionLocal
│     ├─ llm/                                # LLM 抽象层
│     │  ├─ __init__.py
│     │  ├─ client.py                        # 统一客户端骨架
│     │  └─ providers/
│     │     ├─ __init__.py
│     │     └─ siliconflow.py                # SiliconFlow provider 占位适配
│     ├─ models/
│     │  ├─ __init__.py
│     │  └─ interview.py                     # 面试相关 ORM 模型（当前含 InterviewSession）
│     ├─ schemas/
│     │  ├─ __init__.py
│     │  └─ interview.py                     # 请求/响应 schema（当前含创建会话请求）
│     └─ services/
│        ├─ __init__.py
│        ├─ interview_service.py             # 面试流程业务层（当前占位）
│        └─ report_service.py                # 报告业务层（当前占位）
└─ frontend/                                 # 前端应用（React + TypeScript + Vite）
   ├─ .env.example                           # 前端环境变量示例
   ├─ index.html                             # HTML 模板入口
   ├─ package.json                           # 前端依赖与脚本
   ├─ tsconfig.json                          # TypeScript 配置
   └─ src/
      ├─ main.tsx                            # 前端挂载入口
      ├─ App.tsx                             # 应用路由装配
      ├─ styles.css                          # 全局样式
      ├─ components/
      │  └─ Layout.tsx                       # 通用布局组件
      ├─ pages/
      │  ├─ CreateSessionPage.tsx            # 创建会话页（当前占位）
      │  ├─ InterviewPage.tsx                # 面试进行页（当前占位）
      │  ├─ ReportPage.tsx                   # 报告页（当前占位）
      │  └─ HistoryPage.tsx                  # 历史页（当前占位）
      ├─ services/
      │  └─ api.ts                           # 前端 API 调用封装（当前含 health）
      └─ types/
         └─ interview.ts                     # 面试相关 TS 类型定义
```

## 维护规则

- 目录结构发生变化后，同步更新本文件。
- `docs/version.md` 只记录已完成更新；计划内容放在 `docs/requirements/`。
- 架构层面的变化需要同步更新 `docs/architecture.md`。


