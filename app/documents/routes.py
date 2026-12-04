from flask import request,jsonify
from app.documents import documents_bp
from app.documents.services import document_service
from app.documents.tasks import process_document

@documents_bp.route('/upload', methods=['POST'])
def upload():
    file = request.files.get("file")
    user_id = request.form.get("user_id")

    if not file:
        return jsonify({'err': 'No file provided'}), 400
    if not user_id:
        return jsonify({'err': 'No user id provided'}), 400
    try:

        document = document_service.upload_document(file, user_id)
        process_document.delay(document.id)
        return jsonify({
            "document_id": document.id,
            "status": document.status
        }), 202
    except Exception as e:
        return jsonify({'err': str(e)}), 400



@documents_bp.route("/<int:document_id>/progress", methods=["GET"])
def document_progress(document_id):

    result = document_service.get_document_progress(document_id)

    if result is None:
        return jsonify({
            "error": "Document not found"
        }), 404

    return jsonify(result), 200


@documents_bp.route(
    "/<int:document_id>/pages",
    methods=["GET"]
)
def document_pages(document_id):

    result = document_service.get_document_pages(
        document_id
    )

    if result is None:
        return jsonify({
            "error": "Document not found"
        }), 404

    return jsonify(result), 200


@documents_bp.route(
    "/<int:document_id>/pages/<int:page_number>",
    methods=["GET"]
)
def document_page(document_id, page_number):

    result = document_service.get_document_page(
        document_id,
        page_number
    )

    if result is None:
        return jsonify({
            "error": "Page not found"
        }), 404

    return jsonify(result), 200
