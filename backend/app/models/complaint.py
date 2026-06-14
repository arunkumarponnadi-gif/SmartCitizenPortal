import uuid
from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID

class Complaint(db.Model):
    __tablename__ = 'complaints'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    citizen_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id'), nullable=False, index=True)
    assigned_officer_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id'), nullable=True, index=True)
    department_id = db.Column(UUID(as_uuid=True), db.ForeignKey('departments.id'), nullable=True, index=True)
    
    category = db.Column(db.String(100), nullable=False, index=True)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(50), default='Pending', index=True) # Pending, In Progress, Resolved, Rejected
    priority = db.Column(db.String(50), default='Medium', index=True) # Low, Medium, High
    
    latitude = db.Column(db.Numeric(10, 8), nullable=False)
    longitude = db.Column(db.Numeric(11, 8), nullable=False)
    address = db.Column(db.Text, nullable=True)
    
    is_ai_categorized = db.Column(db.Boolean, default=False)
    duplicate_of_id = db.Column(UUID(as_uuid=True), db.ForeignKey('complaints.id'), nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    citizen = db.relationship('User', foreign_keys=[citizen_id], back_populates='submitted_complaints')
    assigned_officer = db.relationship('User', foreign_keys=[assigned_officer_id], back_populates='assigned_complaints')
    department = db.relationship('Department', back_populates='complaints')
    images = db.relationship('ComplaintImage', back_populates='complaint', cascade='all, delete-orphan')
    logs = db.relationship('ComplaintLog', back_populates='complaint', cascade='all, delete-orphan')
    duplicates = db.relationship('Complaint', backref=db.backref('duplicate_of', remote_side=[id]))

    def __repr__(self):
        return f'<Complaint {self.id}>'


class ComplaintImage(db.Model):
    __tablename__ = 'complaint_images'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    complaint_id = db.Column(UUID(as_uuid=True), db.ForeignKey('complaints.id'), nullable=False, index=True)
    file_path = db.Column(db.String(500), nullable=False)
    uploaded_by_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id'), nullable=False)
    is_evidence = db.Column(db.Boolean, default=False)
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)

    complaint = db.relationship('Complaint', back_populates='images')
    uploader = db.relationship('User')

    def __repr__(self):
        return f'<ComplaintImage {self.id}>'


class ComplaintLog(db.Model):
    __tablename__ = 'complaint_logs'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    complaint_id = db.Column(UUID(as_uuid=True), db.ForeignKey('complaints.id'), nullable=False, index=True)
    user_id = db.Column(UUID(as_uuid=True), db.ForeignKey('users.id'), nullable=False)
    action = db.Column(db.String(100), nullable=False)
    details = db.Column(db.Text, nullable=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)

    complaint = db.relationship('Complaint', back_populates='logs')
    user = db.relationship('User', back_populates='logs')

    def __repr__(self):
        return f'<ComplaintLog {self.id}>'
