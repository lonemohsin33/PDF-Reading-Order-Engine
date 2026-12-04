from datetime import datetime, timezone

from app.extensions import db


class DocumentPage(db.Model):
    __tablename__ = "document_pages"

    id = db.Column(db.Integer, primary_key=True)

    document_id = db.Column(
        db.Integer,
        db.ForeignKey("documents.id"),
        nullable=False
    )

    page_number = db.Column(
        db.Integer,
        nullable=False
    )

    text = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    document = db.relationship(
        "Document",
        back_populates="pages"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "document_id",
            "page_number",
            name="uq_document_page"
        ),
    )