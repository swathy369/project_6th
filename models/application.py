from database.database import db
from datetime import datetime

class Application(db.Model):
    __tablename__ = "applications"

    id = db.Column(db.Integer, primary_key=True)

    applicant_id = db.Column(
        db.Integer, db.ForeignKey("applicants.id"), nullable=False
    )

    vacancy_id = db.Column(
        db.Integer, db.ForeignKey("vacancies.id"), nullable=False
    )

    status = db.Column(
        db.String(50), default="Pending"
    )

    applied_at = db.Column(
        db.DateTime, default=datetime.utcnow
    )

    # Prevent duplicate applications
    __table_args__ = (
        db.UniqueConstraint("applicant_id", "vacancy_id", name="unique_application"),
    )
