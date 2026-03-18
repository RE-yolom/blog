<template>
  <div class="home">
    <!-- 左上角关于按钮 -->
    <nav class="navbar">
      <router-link to="/about" class="nav-link">关于</router-link>
    </nav>

    <!-- 主要内容 -->
    <main class="main-content">
      <h1 class="title">个人博客</h1>

      <!-- 项目列表 -->
      <div class="projects">
        <div
          class="project-card"
          v-for="project in projects"
          :key="project.id"
          @click="goToProject(project.id)"
        >
          <div class="project-icon">{{ project.icon }}</div>
          <h3 class="project-name">{{ project.name }}</h3>
          <p class="project-desc">{{ project.description }}</p>
        </div>
      </div>
    </main>

    <!-- 底部 AI 聊天框 -->
    <ChatBox class="chat-box" />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import ChatBox from '@/components/ChatBox.vue'

const router = useRouter()

const projects = ref([
  {
    id: 'library',
    name: '图书馆管理',
    description: '智能化的图书借阅管理系统',
    icon: '📚'
  },
  {
    id: 'ai-service',
    name: 'AI 客服',
    description: '24 小时在线智能客服系统',
    icon: '🤖'
  },
  {
    id: 'blog',
    name: '个人博客',
    description: '记录技术与生活的点滴',
    icon: '✍️'
  }
])

const goToProject = (id: string) => {
  router.push(`/project/${id}`)
}
</script>

<style scoped>
.home {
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
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 20px;
}

.title {
  color: white;
  font-size: 48px;
  font-weight: bold;
  margin-bottom: 60px;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
  animation: fadeInDown 0.8s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes fadeInDown {
  from {
    opacity: 0;
    transform: translateY(-30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.projects {
  display: flex;
  gap: 30px;
  flex-wrap: wrap;
  justify-content: center;
  max-width: 1200px;
  perspective: 1000px;
}

.project-card {
  opacity: 0;
  animation: fadeInUp 0.6s cubic-bezier(0.4, 0, 0.2, 1) forwards;
}

.project-card:nth-child(1) {
  animation-delay: 0.1s;
}

.project-card:nth-child(2) {
  animation-delay: 0.2s;
}

.project-card:nth-child(3) {
  animation-delay: 0.3s;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(40px) scale(0.9);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.project-card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 16px;
  padding: 40px 30px;
  width: 280px;
  text-align: center;
  cursor: pointer;
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  position: relative;
  overflow: hidden;
}

.project-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: -100%;
  width: 100%;
  height: 100%;
  background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
  transition: left 0.5s ease;
}

.project-card:hover::before {
  left: 100%;
}

.project-card:hover {
  transform: translateY(-15px) scale(1.02);
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25);
}

.project-card:active {
  transform: translateY(-5px) scale(0.98);
}

.project-icon {
  font-size: 64px;
  margin-bottom: 20px;
  transition: transform 0.4s cubic-bezier(0.4, 0, 0.2, 1);
}

.project-card:hover .project-icon {
  transform: scale(1.2) rotate(5deg);
}

.project-name {
  color: #333;
  font-size: 22px;
  margin-bottom: 12px;
}

.project-desc {
  color: #666;
  font-size: 14px;
  line-height: 1.6;
}

.chat-box {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
}

@media (max-width: 768px) {
  .title {
    font-size: 32px;
  }

  .projects {
    flex-direction: column;
    align-items: center;
  }

  .project-card {
    width: 100%;
    max-width: 320px;
  }
}
</style>
