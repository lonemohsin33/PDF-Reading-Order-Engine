from app.celery import celery

from app.extensions import db
from app.models import Document, DocumentPage
from app.documents.parser import extract_pdf_pages


@celery.task
def process_document(document_id):

    document = db.session.get(Document, document_id)

    if not document:
        return

    try:
        document.status = "processing"
        db.session.commit()

        pages = extract_pdf_pages(document.file_path)

        document.total_pages = len(pages)
        db.session.commit()

        for page in pages:
            document_page = DocumentPage(
                document_id=document.id,
                page_number=page["page_number"],
                text=page["text"],
            )

            db.session.add(document_page)

            document.processed_pages = page["page_number"]

            db.session.commit()

        document.status = "completed"
        db.session.commit()

    except Exception as e:
        db.session.rollback()

        document.status = "failed"
        print(f"Error processing document {document_id}: {e}")

        db.session.commit()

        raise