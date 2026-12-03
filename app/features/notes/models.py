from datetime import datetime, timezone

from app.extensions import db


class Note(db.Model):
    __tablename__ = "notes"
    
    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.String(200), nullable=False)
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc),
    )
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    
    def __repr__(self):
        return f"<Note {self.id} {self.text!r}>"
    
    def to_dict(self):
        """Representación en JSON de la nota (la usa la API)."""
        return {
            "id": self.id,
            "text": self.text,
            "created_at": self.created_at.isoformat(),
        }