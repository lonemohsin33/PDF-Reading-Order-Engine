import os
from uuid import uuid4

from flask import current_app
from werkzeug.utils import secure_filename

from app.extensions import db
from app.models import Document, DocumentPage

ALLOWED_EXTENSIONS = {
    "pdf"
}

class DocumentsService:

    def __init__(self):
        pass

    def upload_document(self, file, user_id):
        if not file or not file.filename:
            raise ValueError("No file provided")

        filename = secure_filename(file.filename)

        extension = filename.rsplit(".", 1)[-1].lower()

        if extension not in ALLOWED_EXTENSIONS:
            raise ValueError(
                "Only PDF files are supported"
            )

        upload_folder = current_app.config["UPLOAD_FOLDER"]

        os.makedirs(upload_folder, exist_ok=True)

        unique_filename = (
            f"{uuid4().hex}_{filename}"
        )

        file_path = os.path.join(
            upload_folder,
            unique_filename
        )

        file.save(file_path)
        try:

            document = Document(
                user_id=user_id,
                title=os.path.splitext(filename)[0],
                original_filename=filename,
                file_path=file_path,
                file_type=extension,
                status="processing"
            )

            db.session.add(document)
            db.session.commit()

            return document

        except Exception:
            db.session.rollback()

            if os.path.exists(file_path):
                os.remove(file_path)

            raise

    def get_document_progress(self,document_id):

        document = db.session.get(Document,document_id)

        if not document:
            return None

        progress = 0

        if document.total_pages:
            progress = round(
                (
                    document.processed_pages
                    / document.total_pages
                ) * 100
            )

        return {
           "document_id": document.id,
            "title": document.title,
            "status": document.status,
            "total_pages": document.total_pages,
            "processed_pages": document.processed_pages,
            "progress": progress,
        }

    def get_document_pages(self, document_id):

        document = db.session.get(
            Document,
            document_id
        )

        if not document:
            return None

        pages = (
            db.session.query(DocumentPage)
            .filter(
                DocumentPage.document_id == document_id
            )
            .order_by(DocumentPage.page_number.asc())
            .all()
        )

        return  {
            "document_id": document.id,
            "title": document.title,
            "status": document.status,
            "total_pages": document.total_pages,
            "processed_pages": document.processed_pages,
            "pages": [
                {
                    "page_number": page.page_number
                }
                for page in pages
            ]
        }

    def get_document_page(
            self,
            document_id,
            page_number
    ):

        document = db.session.get(
            Document,
            document_id
        )

        if not document:
            return None

        page = (
            db.session.query(DocumentPage)
            .filter(
                DocumentPage.document_id == document_id,
                DocumentPage.page_number == page_number
            )
            .first()
        )

        if not page:
            return None

        return {
            "document_id": document.id,
            "page_number": page.page_number,
            "total_pages": document.total_pages,
            "processed_pages": document.processed_pages,
            "status": document.status,
            "text": page.text
        }

document_service = DocumentsService()
