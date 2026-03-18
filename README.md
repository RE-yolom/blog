# 智能博客项目

一个基于 RAG（检索增强生成）技术的智能博客平台，支持 AI 驱动的内容检索和智能对话功能。

## 技术栈

### 前端
- **框架**: Vue 3 + Vite
- **UI 组件**: Element Plus
- **状态管理**: Pinia
- **路由**: Vue Router
- **HTTP 客户端**: Axios

### 后端
- **框架**: Flask
- **数据库**: PostgreSQL
- **向量数据库**: ChromaDB
- **缓存**: Redis
- **AI**: 兼容 OpenAI API 格式的 LLM

## 功能特性

### 前台功能
- 🏠 **首页**: 展示个人博客标题和项目列表
- 👤 **关于页面**: 个人介绍和技术栈展示
- 📁 **项目详情**: 图书馆管理、AI 客服、个人博客项目介绍
- 💬 **AI 聊天**: 底部悬浮聊天框，支持智能对话

### 后台功能
- 📝 博客文章管理（CRUD）
- 🏷️ 分类和标签管理
- 🔍 RAG 语义检索
- 🤖 AI 智能对话（支持引用来源）

## 快速开始

### 方法一：Docker Compose（推荐）

```bash
# 1. 克隆项目
cd blog

# 2. 配置环境变量（可选）
cp backend/.env.example backend/.env
# 编辑 .env 文件，设置 LLM_API_KEY 等配置

# 3. 启动所有服务
docker-compose up -d

# 4. 访问应用
# 前端：http://localhost:5173
# 后端 API: http://localhost:5000
```

### 方法二：本地开发

#### 前端

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev

# 访问 http://localhost:5173
```

#### 后端

```bash
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件

# 启动服务器
python run.py

# 访问 http://localhost:5000
```

## 项目结构

```
blog/
├── frontend/              # 前端项目
│   ├── src/
│   │   ├── api/          # API 接口
│   │   ├── components/   # 公共组件
│   │   │   └── ChatBox.vue
│   │   ├── views/        # 页面视图
│   │   │   ├── Home.vue
│   │   │   ├── About.vue
│   │   │   └── Project.vue
│   │   ├── router/       # 路由配置
│   │   └── App.vue
│   ├── package.json
│   └── vite.config.ts
│
├── backend/              # 后端项目
│   ├── app/
│   │   ├── api/         # API 路由
│   │   │   ├── blog.py
│   │   │   ├── rag.py
│   │   │   └── chat.py
│   │   ├── services/    # 业务逻辑
│   │   │   ├── rag_service.py
│   │   │   └── chat_service.py
│   │   ├── db/          # 数据库
│   │   │   └── chroma.py
│   │   ├── utils/       # 工具函数
│   │   │   ├── embedding.py
│   │   │   └── llm.py
│   │   └── __init__.py
│   ├── config.py
│   ├── run.py
│   └── requirements.txt
│
├── docker-compose.yml
└── PDR.md               # 产品设计文档
```

## API 接口

### 博客 API
- `GET /api/blog/articles` - 获取文章列表
- `GET /api/blog/articles/:id` - 获取文章详情
- `POST /api/blog/articles` - 创建文章
- `PUT /api/blog/articles/:id` - 更新文章
- `DELETE /api/blog/articles/:id` - 删除文章

### RAG 检索 API
- `POST /api/rag/search` - 语义搜索
- `POST /api/rag/embed` - 文本向量化
- `GET /api/rag/chunks` - 获取文章分块

### AI 对话 API
- `POST /api/chat/completions` - 对话完成
- `GET /api/chat/sessions` - 获取会话列表
- `DELETE /api/chat/sessions` - 删除会话

## 配置说明

在 `backend/.env` 文件中配置以下环境变量：

```env
# 数据库
DATABASE_URL=postgresql://user:pass@localhost:5432/blog

# Redis
REDIS_URL=redis://localhost:6379

# ChromaDB
CHROMA_PERSIST_PATH=./chroma_db

# LLM API（可选）
LLM_API_KEY=your-api-key
LLM_API_BASE=https://api.openai.com/v1
LLM_MODEL=gpt-3.5-turbo

# Flask
SECRET_KEY=your-secret-key
DEBUG=True
```

## 开发计划

- [ ] 完善博客管理后台
- [ ] 实现用户认证系统
- [ ] 添加 Markdown 编辑器
- [ ] 实现对话历史记录
- [ ] 优化 RAG 检索效果
- [ ] 添加更多 AI 功能

## License

MIT
