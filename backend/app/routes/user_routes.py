from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.utils.decorators import role_required

bp = Blueprint('users', __name__)

@bp.route('/', methods=['GET'])
@jwt_required()
@role_required('Admin')
def get_users():
    # Stub: list users for admin
    return jsonify({"message": "List of users"})
