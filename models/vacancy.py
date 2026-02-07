from database.database import db
from datetime import datetime

class Vacancy(db.Model):
    __tablename__ = 'vacancies'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.String(50))
    vacancy_type = db.Column(db.String(50))  # Full-time / Part-time / Internship
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    company_id = db.Column(
        db.Integer,
        db.ForeignKey('companies.id'),
        nullable=False
    )

    def __repr__(self):
        return f"<Vacancy {self.title}>"
