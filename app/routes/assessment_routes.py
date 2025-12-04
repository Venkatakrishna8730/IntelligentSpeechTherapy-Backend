from flask import Blueprint, jsonify
from app.models.assessment_sentence import AssessmentSentence

assessments_bp = Blueprint("assessments", __name__)

@assessments_bp.route("/assessments/sentences", methods=["GET"])
def get_sentences():
    sentences = AssessmentSentence.query.order_by(AssessmentSentence.id.asc()).all()
    data = [
        {"id": s.id, "sentence": s.sentence_text, "difficulty": s.difficulty}
        for s in sentences
    ]
    return jsonify(data), 200