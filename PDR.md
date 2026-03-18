# 博客项目产品设计文档 (PDR)

## 1. 项目概述

### 1.1 产品定位
一个基于 RAG（检索增强生成）技术的智能博客平台，支持 AI 驱动的内容检索和智能对话功能。

### 1.2 核心功能

#### 博客前台
- **首页**：展示"个人博客"标题、项目列表
- **关于页面**：个人介绍、技术栈展示
- **项目详情页**：三个项目（图书馆管理、AI 客服、个人博客）的详细介绍
- **AI 聊天框**：底部固定悬浮，支持智能对话

#### 博客管理
- 文章 CRUD（创建、读取、更新、删除）
- 文章分类/标签管理
- 富文本编辑器
- 文章搜索（关键词）
- 草稿/发布状态

#### RAG 检索
- **语义检索**：基于向量相似度的内容检索
- **混合检索**：关键词 + 向量检索
- **分块处理**：长文章自动分块存储向量
- **相关性排序**：根据相似度排序结果

#### AI 智能对话
- **上下文对话**：支持多轮对话
- **RAG 增强**：基于博客内容回答问题
- **引用来源**：回答时标注参考文章
- **对话历史**：保存和加载对话历史

### 1.3 技术栈

| 层级 | 技术 | 说明 |
|------|------|------|
| 前端框架 | Vue 3 + Vite | 快速开发、热更新 |
| UI 组件库 | Element Plus | 现代化组件库 |
| 状态管理 | Pinia | Vue 3 推荐的状态管理 |
| 后端框架 | Python Flask | 轻量级 Web 框架 |
| 数据库 | PostgreSQL | 关系型数据库 |
| 向量数据库 | ChromaDB | 轻量级向量存储 |
| 向量模型 | sentence-transformers | 中文文本向量化 |
| AI 模型 | 兼容 OpenAI API | 支持多种 LLM |
| 缓存 | Redis | 会话缓存、向量缓存 |

---

## 2. 系统架构

### 2.1 整体架构图

```
┌─────────────────────────────────────────────────────────────────┐
│                         前端层 (Vue 3 + Vite)                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  博客列表页  │  │  文章详情页  │  │  AI 对话/检索界面        │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
│                           ↓                                      │
│                    Axios HTTP Client                             │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      API 网关层 (Flask)                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │  博客 API   │  │  RAG 检索 API │  │   AI 对话 API           │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
│                           ↓                                      │
│                    业务逻辑层 (Service)                          │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                         数据层                                   │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │ PostgreSQL  │  │   ChromaDB  │  │        Redis            │  │
│  │ (博客数据)  │  │ (向量索引)  │  │    (缓存/会话)          │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                        AI 服务层                                 │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │ 向量嵌入    │  │  LLM 调用    │  │    RAG 检索引擎          │  │
│  │ (Embedding) │  │  (Completion)│  │   (Retrieval)          │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

### 2.2 目录结构

```
blog/
├── frontend/                    # 前端项目 (Vite + Vue 3)
│   ├── src/
│   │   ├── api/                 # API 接口
│   │   │   ├── blog.ts
│   │   │   ├── rag.ts
│   │   │   └── chat.ts
│   │   ├── components/          # 公共组件
│   │   │   ├── ArticleCard.vue
│   │   │   ├── ChatWindow.vue
│   │   │   └── SearchBox.vue
│   │   ├── views/               # 页面视图
│   │   │   ├── Home.vue
│   │   │   ├── Article.vue
│   │   │   ├── Chat.vue
│   │   │   └── Admin.vue
│   │   ├── stores/              # Pinia 状态管理
│   │   │   ├── blog.ts
│   │   │   └── chat.ts
│   │   ├── router/              # 路由配置
│   │   └── utils/               # 工具函数
│   ├── package.json
│   └── vite.config.ts
│
├── backend/                     # 后端项目 (Python Flask)
│   ├── app/
│   │   ├── api/                 # API 路由
│   │   │   ├── blog.py
│   │   │   ├── rag.py
│   │   │   └── chat.py
│   │   ├── services/            # 业务逻辑
│   │   │   ├── blog_service.py
│   │   │   ├── rag_service.py
│   │   │   └── chat_service.py
│   │   ├── models/              # 数据模型
│   │   │   ├── blog.py
│   │   │   └── vector.py
│   │   ├── db/                  # 数据库配置
│   │   ├── utils/               # 工具函数
│   │   │   ├── embedding.py
│   │   │   └── llm.py
│   │   └── __init__.py          # Flask 应用工厂
│   ├── requirements.txt
│   └── config.py
│
├── docker-compose.yml           # Docker 编排
└── README.md
```

---

## 3. 功能模块详细设计

### 3.1 前端页面模块

#### 3.1.1 首页设计

**页面布局：**

```
┌─────────────────────────────────────────────┐
│  [关于]                      (左上角)        │
│                                             │
│            个人博客                          │
│         (页面中央大标题)                     │
│                                             │
│   ┌──────────┐ ┌──────────┐ ┌──────────┐   │
│   │ 📚       │ │ 🤖       │ │ ✍️       │   │
│   │ 图书馆管理│ │ AI 客服   │ │ 个人博客  │   │
│   │ 智能化... │ │ 24 小时...│ │ 记录...   │   │
│   └──────────┘ └──────────┘ └──────────┘   │
│                                             │
├─────────────────────────────────────────────┤
│ 💬 AI 智能助手                [收起对话]     │  ← 底部固定
└─────────────────────────────────────────────┘
```

**页面元素：**

| 元素 | 位置 | 功能 |
|------|------|------|
| 关于按钮 | 左上角 | 跳转到关于页面 |
| 个人博客标题 | 页面中央 | 展示网站名称 |
| 项目卡片 | 标题下方 | 三个项目入口，可点击跳转 |
| AI 聊天框 | 底部固定 | 展开/收起，支持智能对话 |

**项目列表：**

| 项目 | 图标 | 描述 | 路由 |
|------|------|------|------|
| 图书馆管理 | 📚 | 智能化的图书借阅管理系统 | `/project/library` |
| AI 客服 | 🤖 | 24 小时在线智能客服系统 | `/project/ai-service` |
| 个人博客 | ✍️ | 记录技术与生活的点滴 | `/project/blog` |

#### 3.1.2 关于页面

**页面内容：**
- 返回首页按钮（左上角）
- 个人介绍
- 技术栈标签展示
- 联系方式

**路由：** `/about`

#### 3.1.3 项目详情页

**页面内容：**
- 返回首页按钮（左上角）
- 项目图标（大）
- 项目名称
- 项目描述
- 功能特点列表
- 查看演示 / 源代码按钮

**路由：** `/project/:id`

**支持的项目 ID：**
- `library` - 图书馆管理系统
- `ai-service` - AI 客服系统
- `blog` - 个人博客平台

#### 3.1.4 AI 聊天组件

**功能特性：**
- 底部固定悬浮，默认收起状态
- 点击展开/收起
- 支持多轮对话
- 显示用户和 AI 头像
- 支持引用来源展示

**API 接口：** `POST /api/chat/completions`

---

### 3.2 博客管理模块

### 3.2 博客管理模块

#### 3.2.1 功能列表
- 文章 CRUD（创建、读取、更新、删除）
- 文章分类/标签管理
- 富文本编辑器
- 文章搜索（关键词）
- 草稿/发布状态

#### 3.2.2 API 设计

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/blog/articles` | GET | 获取文章列表 |
| `/api/blog/articles/:id` | GET | 获取文章详情 |
| `/api/blog/articles` | POST | 创建文章 |
| `/api/blog/articles/:id` | PUT | 更新文章 |
| `/api/blog/articles/:id` | DELETE | 删除文章 |
| `/api/blog/categories` | GET | 获取分类列表 |
| `/api/blog/tags` | GET | 获取标签列表 |

#### 3.2.3 数据库表设计

```sql
-- 文章表
CREATE TABLE articles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    summary TEXT,
    author_id UUID NOT NULL,
    category_id UUID,
    status VARCHAR(20) DEFAULT 'draft', -- draft, published
    view_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 分类表
CREATE TABLE categories (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL UNIQUE,
    parent_id UUID REFERENCES categories(id)
);

-- 标签表
CREATE TABLE tags (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(50) NOT NULL UNIQUE
);

-- 文章标签关联表
CREATE TABLE article_tags (
    article_id UUID REFERENCES articles(id) ON DELETE CASCADE,
    tag_id UUID REFERENCES tags(id) ON DELETE CASCADE,
    PRIMARY KEY (article_id, tag_id)
);
```

### 3.3 ChromaDB 集合设计

```python
# ChromaDB 在初始化时创建集合
import chromadb
from chromadb.config import Settings

client = chromadb.PersistentClient(path="./chroma_db")

# 创建文章向量集合
collection = client.create_collection(
    name="articles",
    metadata={"description": "博客文章向量索引"}
)

# 添加向量
collection.add(
    ids=[str(uuid4())],
    embeddings=embedding,
    documents=[content_chunk],
    metadatas=[{"article_id": article_id, "title": title}]
)

# 查询向量
results = collection.query(
    query_embeddings=[query_vector],
    n_results=5,
    where={"status": "published"}
)
```

---

### 3.4 RAG 检索模块

#### 3.4.1 工作流程

```
用户查询 → 文本预处理 → 向量嵌入 (Embedding) → 向量检索 →
重排序 → 上下文组装 → 返回结果
```

#### 3.4.2 核心功能
- **语义检索**：基于向量相似度的内容检索
- **混合检索**：关键词 + 向量检索
- **分块处理**：长文章自动分块存储向量
- **相关性排序**：根据相似度排序结果

#### 3.4.3 API 设计

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/rag/search` | POST | 语义搜索 |
| `/api/rag/embed` | POST | 文本向量化 |
| `/api/rag/chunks` | GET | 获取文章分块 |

#### 3.4.4 检索请求/响应

```json
// POST /api/rag/search
{
  "query": "如何搭建 Vue3 项目",
  "top_k": 5,
  "threshold": 0.7,
  "filters": {
    "category": "tutorial",
    "status": "published"
  }
}

// Response
{
  "results": [
    {
      "article_id": "xxx",
      "title": "Vue3 项目搭建指南",
      "chunk_content": "...",
      "similarity": 0.89,
      "highlight": "使用 Vite 创建 Vue3 项目..."
    }
  ],
  "total": 5,
  "query_time_ms": 45
}
```

---

### 3.5 AI 智能对话模块

#### 3.5.1 功能特性
- **上下文对话**：支持多轮对话
- **RAG 增强**：基于博客内容回答问题
- **引用来源**：回答时标注参考文章
- **对话历史**：保存和加载对话历史

#### 3.5.2 系统提示词设计

```
你是一个博客助手，基于博客内容回答用户问题。

回答规则：
1. 优先基于检索到的博客内容回答
2. 标注引用来源（文章标题和链接）
3. 如果博客中没有相关内容，诚实告知
4. 保持回答简洁、专业
```

#### 3.5.3 API 设计

| 接口 | 方法 | 描述 |
|------|------|------|
| `/api/chat/completions` | POST | 对话完成 |
| `/api/chat/sessions` | GET | 获取会话列表 |
| `/api/chat/sessions/:id` | GET | 获取会话详情 |
| `/api/chat/sessions` | DELETE | 删除会话 |

#### 3.5.4 对话请求/响应

```json
// POST /api/chat/completions
{
  "session_id": "xxx",
  "message": "如何优化 Vue 组件性能？",
  "rag_enabled": true,
  "max_context_chunks": 3
}

// Response
{
  "id": "chat_xxx",
  "message": "根据博客内容，Vue 组件性能优化可以从以下几个方面入手...\n\n**参考资料**:\n1. [Vue 性能优化最佳实践](/articles/xxx)\n2. [响应式原理详解](/articles/yyy)",
  "sources": [
    {
      "article_id": "xxx",
      "title": "Vue 性能优化最佳实践",
      "similarity": 0.92
    }
  ],
  "created_at": "2026-03-18T10:00:00Z"
}
```

---

## 4. 技术实现细节

### 4.1 向量嵌入服务

```python
# backend/app/utils/embedding.py
from sentence_transformers import SentenceTransformer

class EmbeddingService:
    def __init__(self):
        # 使用支持中文的模型
        self.model = SentenceTransformer('shibing624/text2vec-base-chinese')

    def embed(self, text: str) -> list[float]:
        return self.model.encode(text).tolist()

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        return self.model.encode(texts).tolist()
```

### 4.2 ChromaDB 配置

```python
# backend/app/db/chroma.py
import chromadb
from chromadb.config import Settings

class ChromaClient:
    def __init__(self, persist_path="./chroma_db"):
        # 持久化客户端
        self.client = chromadb.PersistentClient(path=persist_path)

        # 获取或创建集合
        self.articles_collection = self.client.get_or_create_collection(
            name="articles",
            metadata={"description": "博客文章向量索引", "dimension": 768}
        )

    def add(self, ids, embeddings, documents, metadatas):
        self.articles_collection.upsert(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def query(self, query_embeddings, n_results=5, where=None):
        return self.articles_collection.query(
            query_embeddings=query_embeddings,
            n_results=n_results,
            where=where or {}
        )

    def delete(self, ids):
        self.articles_collection.delete(ids=ids)

# 单例
chroma_client = ChromaClient()
```

### 4.3 RAG 检索服务

```python
# backend/app/services/rag_service.py
from app.db.chroma import chroma_client
from app.utils.embedding import EmbeddingService

class RAGService:
    def __init__(self):
        self.embedding = EmbeddingService()
        self.chroma = chroma_client

    def search(self, query: str, top_k: int = 5, filters: dict = None):
        """搜索相似文档"""
        query_vector = self.embedding.embed(query)

        results = self.chroma.query(
            query_embeddings=[query_vector],
            n_results=top_k,
            where=filters or {}
        )

        # 格式化结果
        return [{
            "id": results["ids"][0][i],
            "content": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i] if results.get("distances") else None
        } for i in range(len(results["ids"][0]))]

    def add_document(self, id: str, content: str, metadata: dict):
        """添加文档到向量库"""
        embedding = self.embedding.embed(content)
        self.chroma.add(
            ids=[id],
            embeddings=[embedding],
            documents=[content],
            metadatas=[metadata]
        )

    def delete_document(self, id: str):
        """从向量库删除文档"""
        self.chroma.delete(ids=[id])
```

### 4.4 AI 对话服务

```python
# backend/app/services/chat_service.py
class ChatService:
    def __init__(self, llm_client, rag_service):
        self.llm = llm_client
        self.rag = rag_service

    def chat(self, message: str, session_id: str, rag_enabled: bool):
        context = ""
        sources = []

        # RAG 检索增强
        if rag_enabled:
            search_results = self.rag.search(message, top_k=3)
            context = self._build_context(search_results)
            sources = search_results

        # 获取历史对话
        history = self._get_history(session_id)

        # 调用 LLM
        response = self.llm.complete(
            system_prompt=self._build_system_prompt(context),
            messages=history + [{"role": "user", "content": message}]
        )

        return {"message": response, "sources": sources}
```

### 4.5 Flask 路由示例

```python
# backend/app/api/rag.py
from flask import Blueprint, request, jsonify
from app.services.rag_service import RAGService

rag_bp = Blueprint('rag', __name__, url_prefix='/api/rag')

@rag_bp.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    query = data.get('query')
    top_k = data.get('top_k', 5)
    threshold = data.get('threshold', 0.7)

    rag_service = RAGService()
    results = rag_service.search(query, top_k)

    # 过滤低于阈值的结果（distance 越小越相似）
    filtered = [r for r in results if (r.get('distance') or 0) <= (1 - threshold)]

    return jsonify({
        'results': filtered,
        'total': len(filtered),
        'query_time_ms': 45
    })
```

### 4.6 Flask 应用工厂

```python
# backend/app/__init__.py
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from redis import Redis

db = SQLAlchemy()

def create_app(config_object='config.Config'):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # 初始化扩展
    CORS(app)
    db.init_app(app)

    # 初始化服务
    app.db = db
    app.redis = Redis.from_url(app.config['REDIS_URL'])

    # 注册蓝图
    from app.api import blog, rag, chat
    app.register_blueprint(blog.blog_bp)
    app.register_blueprint(rag.rag_bp)
    app.register_blueprint(chat.chat_bp)

    return app
```

### 4.7 依赖配置

```txt
# backend/requirements.txt
Flask==3.0.0
Flask-CORS==4.0.0
Flask-SQLAlchemy==3.1.1
psycopg2-binary==2.9.9
chromadb==0.4.22
sentence-transformers==2.2.2
redis==5.0.1
requests==2.31.0
openai==1.12.0
```

### 4.8 前端组件示例

```vue
<!-- frontend/src/components/ChatWindow.vue -->
<template>
  <div class="chat-window">
    <div class="messages">
      <div
        v-for="msg in messages"
        :key="msg.id"
        :class="['message', msg.role]"
      >
        <div class="content" v-html="msg.content"></div>
        <div class="sources" v-if="msg.sources">
          <a
            v-for="source in msg.sources"
            :key="source.article_id"
            :href="`/articles/${source.article_id}`"
          >
            {{ source.title }}
          </a>
        </div>
      </div>
    </div>
    <div class="input-area">
      <textarea
        v-model="inputMessage"
        @keydown.enter.exact.prevent="sendMessage"
        placeholder="输入问题..."
      />
      <button @click="sendMessage">发送</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useChatStore } from '@/stores/chat'

const chatStore = useChatStore()
const inputMessage = ref('')
const messages = ref([])

const sendMessage = async () => {
  if (!inputMessage.value.trim()) return

  const response = await chatStore.send(inputMessage.value)
  messages.value.push({
    role: 'user',
    content: inputMessage.value
  })
  messages.value.push({
    role: 'assistant',
    content: response.message,
    sources: response.sources
  })

  inputMessage.value = ''
}
</script>
```

---

## 5. 部署架构

### 5.1 Docker Compose 配置

```yaml
version: '3.8'

services:
  frontend:
    build: ./frontend
    ports:
      - "5173:80"
    depends_on:
      - backend

  backend:
    build: ./backend
    ports:
      - "5000:5000"
    environment:
      - DATABASE_URL=postgresql://user:pass@db:5432/blog
      - REDIS_URL=redis://redis:6379
      - LLM_API_KEY=${LLM_API_KEY}
      - FLASK_ENV=production
    depends_on:
      - db
      - redis

  db:
    image: postgres:16
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
      - POSTGRES_DB=blog

  chromadb:
    image: ghcr.io/chroma-core/chroma:latest
    volumes:
      - chroma_data:/chroma
    ports:
      - "8000:8000"

  redis:
    image: redis:7-alpine
    volumes:
      - redis_data:/data

volumes:
  postgres_data:
  chroma_data:
  redis_data:
```

---

## 6. 项目里程碑

| 阶段 | 内容 | 预计时间 |
|------|------|----------|
| Phase 1 | 项目初始化、基础架构搭建 | 1 周 |
| Phase 2 | 博客管理功能开发 | 2 周 |
| Phase 3 | RAG 检索功能开发 | 2 周 |
| Phase 4 | AI 对话功能开发 | 2 周 |
| Phase 5 | 测试、优化、部署 | 1 周 |

---

## 7. 风险与挑战

| 风险 | 影响 | 应对措施 |
|------|------|----------|
| 向量检索性能 | 高 | 使用 pgvector 索引，定期优化 |
| LLM API 成本 | 中 | 使用缓存，限制请求频率 |
| 中文向量化效果 | 中 | 选择适合中文的 embedding 模型 |
| 长上下文处理 | 中 | 智能分块，摘要压缩 |

---

## 8. 后续扩展

- 多模态检索（图片 + 文本）
- 个性化推荐
- 用户反馈系统
- Analytics 数据分析
