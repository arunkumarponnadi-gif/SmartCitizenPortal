from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required

bp = Blueprint('departments', __name__)

@bp.route('/', methods=['GET'])
def get_departments():
    # Stub: get all departments
    return jsonify({"message": "List of departments"})
