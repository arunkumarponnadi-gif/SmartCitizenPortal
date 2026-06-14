import uuid
from datetime import datetime
from app.extensions import db
from sqlalchemy.dialects.postgresql import UUID

class Department(db.Model):
    __tablename__ = 'departments'

    id = db.Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = db.Column(db.String(150), unique=True, nullable=False, index=True)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    officers = db.relationship('User', back_populates='department')
    complaints = db.relationship('Complaint', back_populates='department')

    def __repr__(self):
        return f'<Department {self.name}>'
