<template>
  <div class="project-page">
    <nav class="navbar">
      <router-link to="/" class="nav-link">← 返回首页</router-link>
    </nav>

    <main class="main-content">
      <div class="project-card">
        <div class="project-icon">{{ projectInfo.icon }}</div>
        <h1>{{ projectInfo.name }}</h1>
        <p class="description">{{ projectInfo.description }}</p>

        <div class="features">
          <h3>功能特点</h3>
          <ul>
            <li v-for="feature in projectInfo.features" :key="feature">
              {{ feature }}
            </li>
          </ul>
        </div>

        <div class="actions">
          <a :href="projectInfo.github" target="_blank" class="action-link">
            <el-button type="primary" size="large">
              源代码 & 效果演示
            </el-button>
          </a>
        </div>
      </div>
    </main>

    <ChatBox class="chat-box" />
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import ChatBox from '@/components/ChatBox.vue'

const route = useRoute()

const projects: Record<string, { name: string; description: string; icon: string; features: string[]; github: string }> = {
  'library': {
    name: '图书馆座位预订系统',
    description: '一个基于 Vue 3 和 FastAPI 的全栈图书馆座位预订系统。',
    icon: '📚',
    features: [
      '前端：Vue 3 + Vue Router + Pinia + Element Plus + Axios + Vite',
      '后端：Python + FastAPI + SQLAlchemy + SQLite + Pydantic + python-jose (JWT)',
      '用户认证：登录/注册，JWT 令牌验证',
      '可视化选座：座位地图展示，实时状态显示',
      '座位管理：三种状态（可选/已预订/维护中）',
      '预订管理：时间段选择、查看我的预订、取消预订',
      '管理员功能：座位状态管理'
    ],
    github: 'https://github.com/RE-yolom/library-seat-system'
  },
  'ai-service': {
    name: 'AI 智能客服系统',
    description: '基于 RAG（检索增强生成）技术的 AI 智能客服系统，结合企业自有知识库和阿里云大模型，提供智能问答服务。',
    icon: '🤖',
    features: [
      '智能对话：用户提问 → 向量检索 → 重排序 → LLM 生成回答，支持多轮对话上下文',
      '知识库管理：支持 TXT、Markdown、PDF、Word、Excel，自动分片 (512 字符/片，重叠 50 字符)',
      'RAG 检索流程：1. ChromaDB 向量检索 (召回 Top 20) → 2. CrossEncoder 重排序 (精排 Top 3) → 3. Qwen-Turbo 生成回答',
      '向量化：自动 embedding 存入 ChromaDB'
    ],
    github: 'https://github.com/RE-yolom/agentai'
  },
  'blog': {
    name: '个人博客平台',
    description: '记录技术与生活的博客平台，支持 Markdown 编辑、评论互动、标签分类等功能。',
    icon: '✍️',
    features: [
      'Markdown 富文本编辑',
      '文章分类与标签',
      '评论互动系统',
      'SEO 优化',
      '响应式设计'
    ],
    github: '#'
  }
}

const projectInfo = computed(() => {
  const id = route.params.id as string
  return projects[id] || projects['blog']
})
</script>

<style scoped>
.project-page {
  height: 100%;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 50%, #60a5fa 100%);
}

.navbar {
  padding: 20px;
  position: absolute;
  top: 0;
  left: 0;
}

.nav-link {
  color: rgba(255, 255, 255, 0.9);
  text-decoration: none;
  font-size: 16px;
  padding: 8px 16px;
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 20px;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  background: rgba(255, 255, 255, 0.05);
  backdrop-filter: blur(10px);
}

.nav-link:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.5);
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
}

.main-content {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 80px 20px 100px;
}

.project-card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 16px;
  padding: 50px;
  max-width: 600px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
  text-align: center;
  animation: slideInUp 0.6s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes slideInUp {
  from {
    opacity: 0;
    transform: translateY(50px) scale(0.95);
  }

  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.project-icon {
  font-size: 80px;
  margin-bottom: 20px;
  animation: bounceIn 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes bounceIn {
  0% {
    opacity: 0;
    transform: scale(0.3);
  }

  50% {
    opacity: 1;
    transform: scale(1.08);
  }

  70% {
    transform: scale(0.9);
  }

  100% {
    transform: scale(1);
  }
}

.project-card h1 {
  color: #333;
  font-size: 32px;
  margin-bottom: 16px;
}

.description {
  color: #666;
  font-size: 16px;
  line-height: 1.8;
  margin-bottom: 40px;
}

.features {
  text-align: left;
  margin-bottom: 40px;
}

.features h3 {
  color: #333;
  font-size: 20px;
  margin-bottom: 20px;
}

.features ul {
  list-style: none;
  padding: 0;
}

.features li {
  color: #555;
  font-size: 15px;
  padding: 10px 0;
  padding-left: 24px;
  position: relative;
}

.features li::before {
  content: '✓';
  position: absolute;
  left: 0;
  color: #3b82f6;
  font-weight: bold;
}

.features li {
  opacity: 0;
  animation: fadeInRight 0.5s cubic-bezier(0.4, 0, 0.2, 1) forwards;
}

.features li:nth-child(1) {
  animation-delay: 0.1s;
}

.features li:nth-child(2) {
  animation-delay: 0.2s;
}

.features li:nth-child(3) {
  animation-delay: 0.3s;
}

.features li:nth-child(4) {
  animation-delay: 0.4s;
}

.features li:nth-child(5) {
  animation-delay: 0.5s;
}

@keyframes fadeInRight {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }

  to {
    opacity: 1;
    transform: translateX(0);
  }
}

.actions {
  display: flex;
  gap: 16px;
  justify-content: center;
}

.actions .action-link {
  text-decoration: none;
}

.actions .el-button {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.actions .el-button:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 20px rgba(0, 0, 0, 0.15);
}

.chat-box {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
}
</style>
