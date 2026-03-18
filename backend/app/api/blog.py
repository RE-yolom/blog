from flask import Blueprint, jsonify, request
from app import db

blog_bp = Blueprint('blog', __name__, url_prefix='/api/blog')

@blog_bp.route('/articles', methods=['GET'])
def get_articles():
    # TODO: 实现获取文章列表
    return jsonify({'articles': [], 'total': 0})

@blog_bp.route('/articles/<article_id>', methods=['GET'])
def get_article(article_id):
    # TODO: 实现获取文章详情
    return jsonify({'article': None})

@blog_bp.route('/articles', methods=['POST'])
def create_article():
    # TODO: 实现创建文章
    return jsonify({'message': 'Article created'}), 201

@blog_bp.route('/articles/<article_id>', methods=['PUT'])
def update_article(article_id):
    # TODO: 实现更新文章
    return jsonify({'message': 'Article updated'})

@blog_bp.route('/articles/<article_id>', methods=['DELETE'])
def delete_article(article_id):
    # TODO: 实现删除文章
    return jsonify({'message': 'Article deleted'})

@blog_bp.route('/categories', methods=['GET'])
def get_categories():
    return jsonify({'categories': []})

@blog_bp.route('/tags', methods=['GET'])
def get_tags():
    return jsonify({'tags': []})
