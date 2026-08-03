"""
==========================================
Mushref System -- Safe DB Utilities (Firebase)
==========================================
"""

import logging
from config import db

logger = logging.getLogger(__name__)


def safe_query(collection, filters=None, fetch_one=False):
    """
    Query a Firestore collection safely.

    Args:
        collection (str):   Collection name (e.g. 'students')
        filters (list):     List of tuples [(field, op, value), ...]
        fetch_one (bool):   If True, return first result only

    Returns:
        (result, None)    on success
        (None, error_msg) on failure
    """
    try:
        ref = db.collection(collection)
        if filters:
            for field, op, value in filters:
                ref = ref.where(field, op, value)
        docs = ref.stream()
        results = [doc.to_dict() | {"_id": doc.id} for doc in docs]
        if fetch_one:
            return (results[0] if results else None), None
        return results, None
    except Exception as e:
        logger.error(f"[SAFE_QUERY ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في قاعدة البيانات"


def safe_write(collection, doc_id, data, merge=False):
    """
    Write a document to Firestore safely.

    Args:
        collection (str):  Collection name
        doc_id (str):      Document ID
        data (dict):       Data to write
        merge (bool):      If True, merge with existing doc

    Returns:
        (True, None)      on success
        (None, error_msg) on failure
    """
    try:
        db.collection(collection).document(str(doc_id)).set(data, merge=merge)
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_WRITE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في حفظ البيانات"


def safe_update(collection, doc_id, data):
    """Update specific fields in a document."""
    try:
        db.collection(collection).document(str(doc_id)).update(data)
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_UPDATE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في تحديث البيانات"


def safe_delete(collection, doc_id):
    """Delete a document from Firestore."""
    try:
        db.collection(collection).document(str(doc_id)).delete()
        return True, None
    except Exception as e:
        logger.error(f"[SAFE_DELETE ERROR] Collection: {collection} | Error: {e}")
        return None, "حدث خطأ في حذف البيانات"


def get_doc(collection, doc_id):
    """Get a single document by ID."""
    try:
        doc = db.collection(collection).document(str(doc_id)).get()
        if doc.exists:
            return doc.to_dict() | {"_id": doc.id}, None
        return None, None
    except Exception as e:
        logger.error(f"[GET_DOC ERROR] Collection: {collection} | ID: {doc_id} | Error: {e}")
        return None, "حدث خطأ في قاعدة البيانات"


def paginate_params(request_args, default_limit=50, max_limit=500):
    """Extract safe pagination parameters from request.args."""
    try:
        page = max(1, int(request_args.get('page', 1)))
        limit = min(max_limit, max(1, int(request_args.get('limit', default_limit))))
    except (ValueError, TypeError):
        page = 1
        limit = default_limit
    offset = (page - 1) * limit
    return {"limit": limit, "offset": offset, "page": page}


def build_success_response(data=None, message=None, **kwargs):
    """Build a standardized success JSON response dict."""
    response = {"success": True}
    if data is not None:
        response["data"] = data
    if message:
        response["message"] = message
    response.update(kwargs)
    return response


def build_error_response(message, code=None):
    """Build a standardized error JSON response dict."""
    response = {"success": False, "message": message}
    if code:
        response["error_code"] = code
    return response
