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
          <el-button type="primary" size="large" @click="openDemo">
            查看演示
          </el-button>
          <el-button size="large" @click="openSource">
            源代码
          </el-button>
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

const projects: Record<string, { name: string; description: string; icon: string; features: string[] }> = {
  'library': {
    name: '图书馆管理系统',
    description: '一个功能完善的智能化图书借阅管理系统，支持图书检索、借阅管理、逾期提醒等功能。',
    icon: '📚',
    features: [
      '图书分类管理与检索',
      '借阅记录追踪',
      '逾期自动提醒',
      '数据统计分析',
      '用户权限管理'
    ]
  },
  'ai-service': {
    name: 'AI 客服系统',
    description: '基于 RAG 技术的 24 小时在线智能客服，能够快速响应用户问题，提供精准解答。',
    icon: '🤖',
    features: [
      '自然语言理解',
      '智能问答匹配',
      '多轮对话支持',
      '知识库自学习',
      '人工客服转接'
    ]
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
    ]
  }
}

const projectInfo = computed(() => {
  const id = route.params.id as string
  return projects[id] || projects['blog']
})

const openDemo = () => {
  alert('演示功能开发中...')
}

const openSource = () => {
  alert('源代码功能开发中...')
}
</script>

<style scoped>
.project-page {
  height: 100%;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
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
  transition: all 0.3s ease;
}

.nav-link:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.5);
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
}

.project-icon {
  font-size: 80px;
  margin-bottom: 20px;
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
  color: #667eea;
  font-weight: bold;
}

.actions {
  display: flex;
  gap: 16px;
  justify-content: center;
}

.chat-box {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
}
</style>
