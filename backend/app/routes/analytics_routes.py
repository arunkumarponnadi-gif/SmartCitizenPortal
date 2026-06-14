from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from app.utils.decorators import role_required

bp = Blueprint('analytics', __name__)

@bp.route('/dashboard', methods=['GET'])
@jwt_required()
@role_required('Officer', 'Admin')
def get_dashboard():
    # Stub: get dashboard analytics
    return jsonify({"message": "Dashboard analytics"})
