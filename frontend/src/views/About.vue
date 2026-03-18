<template>
  <div class="about-page">
    <nav class="navbar">
      <router-link to="/" class="nav-link">← 返回首页</router-link>
    </nav>

    <main class="main-content">
      <div class="about-card">
        <h1>关于我</h1>

        <div class="content">
          <p>你好！欢迎来到我的个人博客。</p>

          <p>我是一名热爱技术的开发者，专注于前端开发和人工智能应用。</p>

          <div class="skills">
            <h3>技术栈</h3>
            <div class="skill-tags">
              <el-tag v-for="skill in skills" :key="skill" class="skill-tag">
                {{ skill }}
              </el-tag>
            </div>
          </div>

          <div class="contact">
            <h3>联系方式</h3>
            <p>📧 Email: example@email.com</p>
            <p>🐙 GitHub: @yourname</p>
          </div>
        </div>
      </div>
    </main>

    <ChatBox class="chat-box" />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import ChatBox from '@/components/ChatBox.vue'

const skills = ref([
  'Vue.js', 'React', 'TypeScript',
  'Python', 'Flask', 'Node.js',
  'AI/ML', 'RAG', 'Vector DB'
])
</script>

<style scoped>
.about-page {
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

.about-card {
  background: rgba(255, 255, 255, 0.95);
  border-radius: 16px;
  padding: 50px;
  max-width: 600px;
  width: 100%;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.15);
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

.about-card h1 {
  color: #333;
  font-size: 32px;
  margin-bottom: 30px;
  text-align: center;
}

.content p {
  color: #555;
  font-size: 16px;
  line-height: 1.8;
  margin-bottom: 20px;
}

.skills {
  margin-top: 40px;
}

.skills h3 {
  color: #333;
  font-size: 20px;
  margin-bottom: 20px;
}

.skill-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.skill-tag {
  background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
  border: none;
  color: white;
  padding: 8px 16px;
  border-radius: 20px;
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.skill-tag:hover {
  transform: translateY(-3px);
  box-shadow: 0 5px 15px rgba(59, 130, 246, 0.4);
}

.contact {
  margin-top: 40px;
  padding-top: 30px;
  border-top: 1px solid #eee;
}

.contact h3 {
  color: #333;
  font-size: 20px;
  margin-bottom: 20px;
}

.contact p {
  color: #666;
  font-size: 15px;
  margin-bottom: 10px;
}

.chat-box {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
}
</style>
