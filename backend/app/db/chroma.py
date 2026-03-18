import os
import chromadb
from chromadb.config import Settings

class ChromaClient:
    _instance = None
    _client = None
    _collection = None

    def __new__(cls, persist_path=None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            if persist_path is None:
                persist_path = './chroma_db'
            cls._instance._client = chromadb.PersistentClient(path=persist_path)
        return cls._instance

    def __init__(self, persist_path=None):
        pass

    @property
    def client(self):
        return self._client

    def get_collection(self, name='articles', create=True):
        """获取或创建集合"""
        if create:
            self._collection = self._client.get_or_create_collection(
                name=name,
                metadata={"description": "博客文章向量索引", "dimension": 768}
            )
        else:
            try:
                self._collection = self._client.get_collection(name=name)
            except:
                self._collection = None
        return self._collection

    def add(self, ids, embeddings, documents, metadatas):
        """添加文档到向量库"""
        collection = self.get_collection()
        if collection:
            collection.upsert(
                ids=ids,
                embeddings=embeddings,
                documents=documents,
                metadatas=metadatas
            )

    def query(self, query_embeddings, n_results=5, where=None):
        """查询相似文档"""
        collection = self.get_collection()
        if collection:
            return collection.query(
                query_embeddings=query_embeddings,
                n_results=n_results,
                where=where or {}
            )
        return {'ids': [[]], 'documents': [[]], 'metadatas': [[]], 'distances': [[]]}

    def delete(self, ids):
        """从向量库删除文档"""
        collection = self.get_collection()
        if collection:
            collection.delete(ids=ids)

# 单例
chroma_client = ChromaClient()
