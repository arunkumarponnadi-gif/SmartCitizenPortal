import uuid
from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), index=True)
    role = db.Column(db.String(50), nullable=False, index=True) # 'Citizen', 'Officer', 'Admin'
    department_id = db.Column(UUID(as_uuid=True), db.ForeignKey('departments.id'), nullable=True, index=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    department = db.relationship('Department', back_populates='officers')
    submitted_complaints = db.relationship('Complaint', foreign_keys='Complaint.citizen_id', back_populates='citizen')
    assigned_complaints = db.relationship('Complaint', foreign_keys='Complaint.assigned_officer_id', back_populates='assigned_officer')
    logs = db.relationship('ComplaintLog', back_populates='user')
    notifications = db.relationship('Notification', back_populates='user')

    def __repr__(self):
        return f'<User {self.email}>'
