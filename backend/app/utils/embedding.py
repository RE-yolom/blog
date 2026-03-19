from sentence_transformers import SentenceTransformer
import os

class EmbeddingService:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if self._model is None:
            # 设置国内镜像源
            os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'
            # 使用支持中文的模型
            self._model = SentenceTransformer('shibing624/text2vec-base-chinese')

    @property
    def model(self):
        return self._model

    def embed(self, text: str) -> list[float]:
        """将文本转换为向量"""
        return self.model.encode(text).tolist()

    def embed_batch(self, texts: list[str]) -> list[list[float]]:
        """批量将文本转换为向量"""
        return self.model.encode(texts).tolist()
