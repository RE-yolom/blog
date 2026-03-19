import os
import sys
import logging
import requests
from config import Config

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 设置 UTF-8 编码避免 Windows 控制台问题
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'

class LLMClient:
    def __init__(self):
        # 直接从 Config 类获取配置
        self.api_key = Config.LLM_API_KEY
        self.api_base = Config.LLM_API_BASE
        self.model = Config.LLM_MODEL

        # 调试日志
        logger.error(f"LLMClient 初始化：api_key={self.api_key[:10] if self.api_key else 'None'}..., api_base={self.api_base}, model={self.model}")
        logger.error(f"API Key 长度：{len(self.api_key)}")
        logger.error(f"API Key 是否为空：{not self.api_key}")

    def complete(self, messages: list, system_prompt: str = None) -> str:
        """调用 LLM 生成回复"""

        logger.error(f"complete() 被调用，api_key={self.api_key[:10] if self.api_key else 'None'}...")

        if not self.api_key:
            # 没有 API key 时返回模拟响应
            logger.error("警告：LLM API Key 未配置，返回模拟响应")
            return self._mock_response(messages)

        # 构建消息
        if system_prompt:
            messages = [{"role": "system", "content": system_prompt}] + messages

        logger.error(f"发送请求到：{self.api_base}/chat/completions, 模型：{self.model}")

        try:
            response = requests.post(
                f"{self.api_base}/chat/completions",
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json"
                },
                json={
                    "model": self.model,
                    "messages": messages,
                    "temperature": 0.7,
                    "max_tokens": 1024
                },
                timeout=30
            )
            response.raise_for_status()
            result = response.json()['choices'][0]['message']['content']
            logger.error("API 响应成功")
            return result
        except requests.exceptions.HTTPError as e:
            logger.error(f"LLM API HTTP error: {e}")
            try:
                logger.error(f"Response: {e.response.text[:200]}")
            except:
                pass
            return self._mock_response(messages)
        except requests.exceptions.RequestException as e:
            logger.error(f"LLM API network error: {e}")
            return self._mock_response(messages)
        except Exception as e:
            logger.error(f"LLM API error: {e}")
            return self._mock_response(messages)

    def _mock_response(self, messages: list) -> str:
        """模拟响应（当没有配置 API key 时）"""
        return "你好！我是一个 AI 助手。由于尚未配置 LLM API，我暂时无法提供智能回复。\n\n请在后端配置 `.env` 文件，设置 `LLM_API_KEY` 来启用 AI 功能。"
