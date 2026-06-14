from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User
from app.models.complaint import Complaint
from app.schemas.complaint_schema import complaints_schema, complaint_schema
from app.services.complaint_service import complaint_service
from app.services.file_upload_service import file_upload_service
from app.utils.decorators import role_required
from app.extensions import db

bp = Blueprint('complaints', __name__)

@bp.route('/', methods=['GET'])
@jwt_required()
def get_complaints():
    import uuid
    user_id = get_jwt_identity()
    user = User.query.get(uuid.UUID(user_id))
    
    if not user:
        return jsonify({"message": "User not found"}), 404

    query = Complaint.query

    # Filter based on role
    if user.role == 'Citizen':
        query = query.filter_by(citizen_id=user.id)
    elif user.role == 'Officer':
        if user.department_id:
            query = query.filter_by(department_id=user.department_id)
        else:
            return jsonify({"message": "Officer not assigned to a department"}), 403
    # Admin sees all
    
    # Optional filtering
    status = request.args.get('status')
    if status:
        query = query.filter_by(status=status)
        
    complaints = query.order_by(Complaint.created_at.desc()).all()
    return complaints_schema.dump(complaints), 200

@bp.route('/', methods=['POST'])
@jwt_required()
@role_required('Citizen')
def create_complaint():
    import uuid
    user_id = get_jwt_identity()
    
    data = request.form.to_dict()
    
    # Validation
    required_fields = ['category', 'description', 'latitude', 'longitude']
    for field in required_fields:
        if field not in data:
            return jsonify({"message": f"Missing required field: {field}"}), 400
            
    # Handle files
    image_paths = []
    if 'images' in request.files:
        files = request.files.getlist('images')
        for file in files:
            if file.filename:
                try:
                    path = file_upload_service.save_file(file)
                    if path:
                        image_paths.append(path)
                except ValueError as e:
                    return jsonify({"message": str(e)}), 400
                    
    try:
        complaint = complaint_service.create_complaint(data, user_id, image_paths)
        return complaint_schema.dump(complaint), 201
    except Exception as e:
        return jsonify({"message": "Error creating complaint", "error": str(e)}), 500

@bp.route('/<uuid:id>', methods=['GET'])
@jwt_required()
def get_complaint(id):
    import uuid
    user_id = get_jwt_identity()
    user = User.query.get(uuid.UUID(user_id))
    complaint = Complaint.query.get(id)
    
    if not complaint:
        return jsonify({"message": "Complaint not found"}), 404
        
    # Access control
    if user.role == 'Citizen' and str(complaint.citizen_id) != str(user.id):
        return jsonify({"message": "Access denied"}), 403
    if user.role == 'Officer' and complaint.department_id and str(complaint.department_id) != str(user.department_id):
        return jsonify({"message": "Access denied"}), 403

    return complaint_schema.dump(complaint), 200

@bp.route('/<uuid:id>', methods=['DELETE'])
@jwt_required()
@role_required('Admin')
def delete_complaint(id):
    complaint = Complaint.query.get(id)
    if not complaint:
        return jsonify({"message": "Complaint not found"}), 404
        
    db.session.delete(complaint)
    db.session.commit()
    return jsonify({"message": "Complaint deleted successfully"}), 200

@bp.route('/<uuid:id>/status', methods=['PUT'])
@jwt_required()
@role_required('Officer', 'Admin')
def update_status(id):
    import uuid
    user_id = get_jwt_identity()
    user = User.query.get(uuid.UUID(user_id))
    complaint = Complaint.query.get(id)
    
    if not complaint:
        return jsonify({"message": "Complaint not found"}), 404
        
    if user.role == 'Officer' and complaint.department_id and str(complaint.department_id) != str(user.department_id):
        return jsonify({"message": "Access denied to this department's complaint"}), 403

    data = request.get_json()
    if not data or 'status' not in data:
        return jsonify({"message": "Status is required"}), 400
        
    complaint = complaint_service.update_status(
        complaint=complaint,
        status=data['status'],
        user_id=user_id,
        comment=data.get('comment')
    )
    
    return complaint_schema.dump(complaint), 200
    
@bp.route('/<uuid:id>/assign', methods=['PUT'])
@jwt_required()
@role_required('Officer', 'Admin')
def assign_complaint(id):
    user_id = get_jwt_identity()
    complaint = Complaint.query.get(id)
    
    if not complaint:
        return jsonify({"message": "Complaint not found"}), 404

    data = request.get_json()
    if not data or 'officer_id' not in data:
        return jsonify({"message": "Officer ID is required"}), 400
        
    complaint = complaint_service.assign_officer(
        complaint=complaint,
        officer_id=data['officer_id'],
        assigner_id=user_id
    )
    
    return complaint_schema.dump(complaint), 200
