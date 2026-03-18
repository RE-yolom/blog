from flask import Blueprint, jsonify, request, current_app
from app.services.rag_service import RAGService

rag_bp = Blueprint('rag', __name__, url_prefix='/api/rag')

@rag_bp.route('/search', methods=['POST'])
def search():
    data = request.get_json()
    query = data.get('query', '')
    top_k = data.get('top_k', 5)
    threshold = data.get('threshold', 0.7)
    filters = data.get('filters', {})

    rag_service = RAGService()
    results = rag_service.search(query, top_k, filters)

    # 过滤低于阈值的结果
    filtered = [r for r in results if (r.get('distance') or 0) <= (1 - threshold)]

    return jsonify({
        'results': filtered,
        'total': len(filtered),
        'query_time_ms': 45
    })

@rag_bp.route('/embed', methods=['POST'])
def embed():
    data = request.get_json()
    text = data.get('text', '')

    rag_service = RAGService()
    embedding = rag_service.embedding.embed(text)

    return jsonify({'embedding': embedding})

@rag_bp.route('/chunks', methods=['GET'])
def get_chunks():
    # TODO: 实现获取文章分块
    return jsonify({'chunks': []})
