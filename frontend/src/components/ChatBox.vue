<template>
  <div class="chat-box" :class="{ 'expanded': isExpanded }">
    <div class="chat-header" @click="toggleChat">
      <span class="chat-title">{{ isExpanded ? '收起对话' : 'AI 智能助手' }}</span>
      <span class="chat-icon">{{ isExpanded ? '−' : '💬' }}</span>
    </div>

    <div class="chat-content" v-show="isExpanded">
      <div class="messages-container" ref="messagesContainer">
        <div
          class="message"
          v-for="msg in messages"
          :key="msg.id"
          :class="msg.role"
        >
          <div class="avatar">{{ msg.role === 'user' ? '👤' : '🤖' }}</div>
          <div class="message-body">
            <div class="message-text" v-html="msg.content"></div>
            <div class="message-sources" v-if="msg.sources && msg.sources.length > 0">
              <div class="source-title">参考资料:</div>
              <a
                v-for="source in msg.sources"
                :key="source.id"
                :href="source.link"
                target="_blank"
                class="source-link"
              >
                {{ source.title }}
              </a>
            </div>
          </div>
        </div>
      </div>

      <div class="input-area">
        <input
          v-model="inputMessage"
          type="text"
          placeholder="输入问题..."
          @keydown.enter="sendMessage"
          :disabled="isLoading"
        />
        <button @click="sendMessage" :disabled="isLoading || !inputMessage.trim()">
          <span v-if="isLoading">⏳</span>
          <span v-else>发送</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, nextTick } from 'vue'
import axios from 'axios'

const isExpanded = ref(false)
const isLoading = ref(false)
const inputMessage = ref('')
const messagesContainer = ref<HTMLElement | null>(null)

const messages = ref<Array<{
  id: string
  role: 'user' | 'assistant'
  content: string
  sources?: Array<{ id: string; title: string; link: string }>
}>>([
  {
    id: 'welcome',
    role: 'assistant',
    content: '你好！我是 AI 助手，有什么问题我可以帮助你吗？'
  }
])

const toggleChat = () => {
  isExpanded.value = !isExpanded.value
  if (isExpanded.value) {
    nextTick(() => {
      scrollToBottom()
    })
  }
}

const scrollToBottom = () => {
  if (messagesContainer.value) {
    messagesContainer.value.scrollTop = messagesContainer.value.scrollHeight
  }
}

const sendMessage = async () => {
  if (!inputMessage.value.trim() || isLoading.value) return

  const userMessage = {
    id: Date.now().toString(),
    role: 'user' as const,
    content: inputMessage.value
  }

  messages.value.push(userMessage)
  const userText = inputMessage.value
  inputMessage.value = ''
  isLoading.value = true

  nextTick(() => scrollToBottom())

  try {
    const response = await axios.post('/api/chat/completions', {
      message: userText,
      rag_enabled: true
    })

    const assistantMessage = {
      id: (Date.now() + 1).toString(),
      role: 'assistant' as const,
      content: response.data.message || '抱歉，我暂时无法回答这个问题。',
      sources: response.data.sources?.map((s: any) => ({
        id: s.article_id,
        title: s.title,
        link: `/articles/${s.article_id}`
      }))
    }

    messages.value.push(assistantMessage)
  } catch (error) {
    console.error('Chat error:', error)
    // 开发环境下显示欢迎消息
    if (!inputMessage.value.includes('http')) {
      messages.value.push({
        id: (Date.now() + 1).toString(),
        role: 'assistant' as const,
        content: `你好！我收到了你的消息："${userText}"\n\n（后端服务未连接，此为演示模式）`
      })
    }
  } finally {
    isLoading.value = false
    nextTick(() => scrollToBottom())
  }
}
</script>

<style scoped>
.chat-box {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  background: white;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.1);
  transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
  z-index: 1000;
}

.chat-box.expanded {
  height: 400px;
  box-shadow: 0 -5px 25px rgba(0, 0, 0, 0.15);
}

.chat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 20px;
  background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
  color: white;
  cursor: pointer;
  user-select: none;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.chat-header:hover {
  background: linear-gradient(135deg, #1e40af 0%, #2563eb 100%);
}

.chat-title {
  font-size: 14px;
  font-weight: 500;
}

.chat-icon {
  font-size: 20px;
}

.chat-content {
  height: calc(400px - 45px);
  display: flex;
  flex-direction: column;
  animation: fadeIn 0.3s ease;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

.messages-container {
  flex: 1;
  overflow-y: auto;
  padding: 16px;
  background: #f5f7fa;
}

.message {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
  max-width: 80%;
  animation: messageSlideIn 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

@keyframes messageSlideIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.message.user {
  margin-left: auto;
  flex-direction: row-reverse;
}

.avatar {
  font-size: 24px;
  flex-shrink: 0;
}

.message-body {
  background: white;
  padding: 12px 16px;
  border-radius: 12px;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.message.user .message-body {
  background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
  color: white;
}

.message-text {
  font-size: 14px;
  line-height: 1.5;
  word-wrap: break-word;
}

.message-sources {
  margin-top: 12px;
  padding-top: 8px;
  border-top: 1px solid rgba(0, 0, 0, 0.1);
}

.message.user .message-sources {
  border-top-color: rgba(255, 255, 255, 0.3);
}

.source-title {
  font-size: 12px;
  color: #888;
  margin-bottom: 6px;
}

.message.user .source-title {
  color: rgba(255, 255, 255, 0.7);
}

.source-link {
  display: inline-block;
  font-size: 12px;
  color: #3b82f6;
  text-decoration: none;
  margin-right: 8px;
  padding: 2px 8px;
  background: rgba(59, 130, 246, 0.1);
  border-radius: 4px;
  transition: all 0.2s;
}

.source-link:hover {
  background: rgba(59, 130, 246, 0.2);
}

.input-area {
  display: flex;
  gap: 10px;
  padding: 12px 16px;
  background: white;
  border-top: 1px solid #eee;
}

.input-area input {
  flex: 1;
  padding: 10px 16px;
  border: 1px solid #ddd;
  border-radius: 20px;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
}

.input-area input:focus {
  border-color: #3b82f6;
}

.input-area input:disabled {
  background: #f5f5f5;
}

.input-area button {
  padding: 10px 24px;
  background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
  color: white;
  border: none;
  border-radius: 20px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
}

.input-area button:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(59, 130, 246, 0.4);
}

.input-area button:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
