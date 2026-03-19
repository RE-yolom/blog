import sys
import os

# 设置 UTF-8 编码避免 Windows 控制台问题
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'

from flask import Flask
from config import Config
from app import create_app, db

app = create_app(Config)

@app.route('/')
def index():
    return {'status': 'ok', 'message': 'Blog API is running'}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    # 关闭 debug 模式和 reloader 避免日志输出混乱
    app.run(host='0.0.0.0', port=5000, debug=False)
