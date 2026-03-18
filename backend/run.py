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
    app.run(host='0.0.0.0', port=5000, debug=True)
