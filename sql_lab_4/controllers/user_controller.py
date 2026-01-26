from flask import Blueprint, jsonify, request
from services.user_service import UserService

user_bp = Blueprint('user_bp', __name__)
user_service = UserService()

@user_bp.route('/users', methods=['GET'])
def get_users():
    return jsonify(user_service.get_all_users())

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.json
    new_id = user_service.create_user(data)
    return jsonify({"message": "User created", "id": new_id}), 201

@user_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.json
    user_service.update_user(user_id, data)
    return jsonify({"message": "User updated"})

@user_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user_service.delete_user(user_id)
    return jsonify({"message": "User deleted"})