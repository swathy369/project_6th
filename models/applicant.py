from database.database import db
from .user import User

class Applicant(db.Model):
    __tablename__ = 'applicants'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    user = db.relationship('User', backref='applicant')

    def __repr__(self):
        return f"<Applicant {self.user.name}>"