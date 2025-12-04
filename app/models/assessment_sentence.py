from app import db

class AssessmentSentence(db.Model):
    __tablename__ = "assessment_sentences"

    id = db.Column(db.Integer, primary_key=True)
    sentence_text = db.Column(db.String(255), nullable=False)
    difficulty = db.Column(db.String(50), nullable=True)
    created_at = db.Column(db.DateTime, server_default=db.func.now())