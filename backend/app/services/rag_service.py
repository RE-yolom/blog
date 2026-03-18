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
        if not results['ids'] or not results['ids'][0]:
            return []

        return [{
            "id": results["ids"][0][i],
            "content": results["documents"][0][i] if results["documents"] and results["documents"][0] else "",
            "metadata": results["metadatas"][0][i] if results["metadatas"] and results["metadatas"][0] else {},
            "distance": results["distances"][0][i] if results.get("distances") and results["distances"][0] else None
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
