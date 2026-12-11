"""Collections from elsewhere, made into Bruno's folders of ``.bru`` files.

Each importer reads its source -- a Postman v2.1 collection (:mod:`.postman`),
an OpenAPI 3 document (:mod:`.openapi`) -- into a :class:`~.write.Tree` of
folders and requests, and :func:`~.write.write` makes the collection's folder
from it.  Nothing here asks or shows anything: on a thread.
"""
