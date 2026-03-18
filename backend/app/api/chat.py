from flask import Blueprint, jsonify, request
from app.services.chat_service import ChatService

chat_bp = Blueprint('chat', __name__, url_prefix='/api/chat')

@chat_bp.route('/completions', methods=['POST'])
def completions():
    data = request.get_json()
    message = data.get('message', '')
    session_id = data.get('session_id', 'default')
    rag_enabled = data.get('rag_enabled', True)

    chat_service = ChatService()
    response = chat_service.chat(message, session_id, rag_enabled)

    return jsonify(response)

@chat_bp.route('/sessions', methods=['GET'])
def get_sessions():
    # TODO: 实现获取会话列表
    return jsonify({'sessions': []})

@chat_bp.route('/sessions/<session_id>', methods=['GET'])
def get_session(session_id):
    # TODO: 实现获取会话详情
    return jsonify({'session': None})

@chat_bp.route('/sessions', methods=['DELETE'])
def delete_session():
    data = request.get_json()
    session_id = data.get('session_id', '')
    # TODO: 实现删除会话
    return jsonify({'message': 'Session deleted'})
