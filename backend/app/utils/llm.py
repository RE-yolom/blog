import os
import requests
from config import Config

class LLMClient:
    def __init__(self):
        self.api_key = os.getenv('LLM_API_KEY', Config.LLM_API_KEY)
        self.api_base = os.getenv('LLM_API_BASE', Config.LLM_API_BASE)
        self.model = os.getenv('LLM_MODEL', Config.LLM_MODEL)

    def complete(self, messages: list, system_prompt: str = None) -> str:
        """调用 LLM 生成回复"""

        if not self.api_key:
            # 没有 API key 时返回模拟响应
            return self._mock_response(messages)

        # 构建消息
        if system_prompt:
            messages = [{"role": "system", "content": system_prompt}] + messages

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
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            print(f"LLM API error: {e}")
            return self._mock_response(messages)

    def _mock_response(self, messages: list) -> str:
        """模拟响应（当没有配置 API key 时）"""
        return "你好！我是一个 AI 助手。由于尚未配置 LLM API，我暂时无法提供智能回复。\n\n请在后端配置 `.env` 文件，设置 `LLM_API_KEY` 来启用 AI 功能。"
