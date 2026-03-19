import os
from dotenv import load_dotenv
from pathlib import Path

# 加载 .env 文件（使用绝对路径）
env_path = Path(__file__).parent / '.env'
load_dotenv(dotenv_path=env_path)

class Config:
    # 数据库配置（使用 SQLite 无需 Docker）
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///blog.db')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Redis 配置（可选，没有则禁用）
    REDIS_URL = os.getenv('REDIS_URL', None)

    # ChromaDB 配置
    CHROMA_PERSIST_PATH = os.getenv('CHROMA_PERSIST_PATH', './chroma_db')

    # LLM 配置
    LLM_API_KEY = os.getenv('LLM_API_KEY', '')
    LLM_API_BASE = os.getenv('LLM_API_BASE', 'https://api.openai.com/v1')
    LLM_MODEL = os.getenv('LLM_MODEL', 'gpt-3.5-turbo')

    # Flask 配置
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key')
    DEBUG = os.getenv('DEBUG', 'True').lower() == 'true'
