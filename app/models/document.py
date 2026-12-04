from datetime import datetime, timezone

from app.extensions import db


class Document(db.Model):
    __tablename__ = "documents"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    title = db.Column(
        db.String(255),
        nullable=False
    )

    original_filename = db.Column(
        db.String(255),
        nullable=False
    )

    file_path = db.Column(
        db.String(500),
        nullable=False
    )

    file_type = db.Column(
        db.String(20),
        nullable=False
    )

    is_public = db.Column(
        db.Boolean,
        default=False,
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="processing",
        nullable=False
    )

    total_pages = db.Column(
        db.Integer,
        nullable=True
    )

    processed_pages = db.Column(
        db.Integer,
        default=0,
        nullable=False
    )

    owner = db.relationship(
    "User",
    back_populates="documents")

    pages = db.relationship(
    "DocumentPage",
    back_populates="document",
    cascade="all, delete-orphan",
    order_by="DocumentPage.page_number"
)