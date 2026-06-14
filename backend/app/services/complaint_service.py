from app.models.complaint import Complaint, ComplaintLog, ComplaintImage
from app.extensions import db
from app.services.notification_service import notification_service

class ComplaintService:
    @staticmethod
    def log_action(complaint_id, user_id, action, details=None):
        import uuid
        if isinstance(complaint_id, str): complaint_id = uuid.UUID(complaint_id)
        if isinstance(user_id, str): user_id = uuid.UUID(user_id)
        log = ComplaintLog(
            complaint_id=complaint_id,
            user_id=user_id,
            action=action,
            details=details
        )
        db.session.add(log)
    
    @staticmethod
    def create_complaint(data, citizen_id, image_paths=None):
        import uuid
        if isinstance(citizen_id, str): citizen_id = uuid.UUID(citizen_id)
        complaint = Complaint(
            citizen_id=citizen_id,
            category=data['category'],
            description=data['description'],
            latitude=data['latitude'],
            longitude=data['longitude'],
            address=data.get('address')
        )
        db.session.add(complaint)
        db.session.flush() # Get ID
        
        ComplaintService.log_action(complaint.id, citizen_id, "Created", "Complaint submitted by citizen.")
        
        if image_paths:
            for path in image_paths:
                img = ComplaintImage(
                    complaint_id=complaint.id,
                    file_path=path,
                    uploaded_by_id=citizen_id
                )
                db.session.add(img)
                
        db.session.commit()
        return complaint

    @staticmethod
    def update_status(complaint, status, user_id, comment=None):
        import uuid
        if isinstance(user_id, str): user_id = uuid.UUID(user_id)
        old_status = complaint.status
        complaint.status = status
        
        details = f"Status changed from {old_status} to {status}."
        if comment:
            details += f" Comment: {comment}"
            
        ComplaintService.log_action(complaint.id, user_id, "Status Change", details)
        
        # Notify citizen
        notification_service.send_notification(
            user_id=complaint.citizen_id,
            message=f"Your complaint ({complaint.category}) status has been updated to {status}."
        )
        
        db.session.commit()
        return complaint
        
    @staticmethod
    def assign_officer(complaint, officer_id, assigner_id):
        import uuid
        if isinstance(officer_id, str): officer_id = uuid.UUID(officer_id)
        if isinstance(assigner_id, str): assigner_id = uuid.UUID(assigner_id)
        complaint.assigned_officer_id = officer_id
        ComplaintService.log_action(complaint.id, assigner_id, "Assigned", f"Complaint assigned to officer {officer_id}.")
        
        # Notify officer
        notification_service.send_notification(
            user_id=officer_id,
            message=f"You have been assigned a new complaint: {complaint.category}."
        )
        
        db.session.commit()
        return complaint

complaint_service = ComplaintService()
