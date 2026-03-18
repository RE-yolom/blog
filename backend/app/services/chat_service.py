from app.services.rag_service import RAGService
from app.utils.llm import LLMClient

class ChatService:
    def __init__(self):
        self.rag = RAGService()
        self.llm = LLMClient()

    def chat(self, message: str, session_id: str = 'default', rag_enabled: bool = True):
        """处理聊天请求"""
        context = ""
        sources = []

        # RAG 检索增强
        if rag_enabled:
            search_results = self.rag.search(message, top_k=3)
            if search_results:
                context = self._build_context(search_results)
                sources = [
                    {
                        "article_id": r.get("metadata", {}).get("article_id", ""),
                        "title": r.get("metadata", {}).get("title", "未命名文章"),
                        "similarity": 1 - (r.get("distance") or 0)
                    }
                    for r in search_results
                ]

        # 获取历史对话（简化版本，实际应使用 Redis 存储）
        history = self._get_history(session_id)

        # 调用 LLM
        response = self.llm.complete(
            messages=history + [{"role": "user", "content": message}],
            system_prompt=self._build_system_prompt(context)
        )

        return {
            "message": response,
            "sources": sources,
            "session_id": session_id
        }

    def _build_context(self, search_results: list) -> str:
        """根据搜索结果构建上下文"""
        context_parts = []
        for i, result in enumerate(search_results, 1):
            content = result.get("content", "")
            if content:
                context_parts.append(f"[参考资料{i}]\n{content}")
        return "\n\n".join(context_parts)

    def _build_system_prompt(self, context: str) -> str:
        """构建系统提示词"""
        base_prompt = """你是一个博客助手，基于博客内容回答用户问题。

回答规则：
1. 优先基于检索到的博客内容回答
2. 标注引用来源（文章标题和链接）
3. 如果博客中没有相关内容，诚实告知
4. 保持回答简洁、专业"""

        if context:
            return f"{base_prompt}\n\n以下是相关的博客内容：\n\n{context}"
        return base_prompt

    def _get_history(self, session_id: str) -> list:
        """获取历史对话（简化版本）"""
        # TODO: 实际应使用 Redis 存储对话历史
        return []
