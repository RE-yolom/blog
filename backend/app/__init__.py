from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from redis import Redis

db = SQLAlchemy()

def create_app(config_object='config.Config'):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # 初始化扩展
    CORS(app)
    db.init_app(app)

    # 初始化服务
    app.db = db
    app.redis = Redis.from_url(app.config['REDIS_URL'])

    # 注册蓝图
    from app.api.blog import blog_bp
    from app.api.rag import rag_bp
    from app.api.chat import chat_bp

    app.register_blueprint(blog_bp)
    app.register_blueprint(rag_bp)
    app.register_blueprint(chat_bp)

    return app
