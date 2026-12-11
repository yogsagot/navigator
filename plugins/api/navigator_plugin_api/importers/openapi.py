"""An OpenAPI 3 document (JSON or YAML) as a :class:`~.write.Tree`: a request per operation.

- **Folders** are the operations' first tags, in the order the document first
  names them; an operation with none sits at the collection's top.
- **The URL** is ``{{baseUrl}}`` and the path, ``{name}`` written ``:name``
  with ``params:path`` holding its example; ``baseUrl`` is in an environment,
  one per server (``servers``, their ``{variables}`` at their defaults).
- **Parameters**: query and header ones, each with its example or default; one
  not required kept but not sent (``~``).
- **The body**: a JSON one -- its example, the first of its examples, or one
  made from its schema (:func:`example_of`); a form's fields; else text.
- **Auth**: the document's security (else the first scheme) on the collection,
  which every request inherits: ``http`` basic and bearer, ``apiKey`` in a
  header or the query, ``oauth2`` client credentials -- the secrets as
  ``{{variables}}`` named in each environment, to be filled in.  An operation
  that asks for none (``security: []``) has none.

``$ref`` within the document is followed (a few levels deep at most).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from navigator_plugin_api.bru import Entry
from navigator_plugin_api.collection import Environment
from navigator_plugin_api.importers.write import Folder, Tree
from navigator_plugin_api.request import METHODS, Request

#: How deep a schema is followed into its properties, items and references.
DEPTH = 6


class OpenApiError(ValueError):
    """A file that is not an OpenAPI 3 document."""


def load(path: Path) -> Tree:
    """The document in *path* -- JSON, else YAML; :class:`OpenApiError` when it is not one.  On a thread."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as error:
        raise OpenApiError(f"{path.name}: {error.strerror or error}") from None
    try:
        data = json.loads(text)
    except ValueError:
        import yaml

        try:
            data = yaml.safe_load(text)
        except yaml.YAMLError as error:
            raise OpenApiError(f"{path.name}: {error}") from None
    return parse(data)


def parse(data: Any) -> Tree:
    """An OpenAPI 3 document as a :class:`Tree`."""
    if not isinstance(data, dict) or not str(data.get("openapi", "")).startswith("3") \
            or not isinstance(data.get("paths"), dict):
        raise OpenApiError("not an OpenAPI 3 document: no openapi: 3.x and paths")
    resolver = _Resolver(data)
    info = data.get("info") or {}
    root = Folder(str(info.get("title") or "OpenAPI"), docs=str(info.get("description") or "").strip())
    schemes = (data.get("components") or {}).get("securitySchemes") or {}
    #: Each variable the auth asks for, and whether it is secret.
    needed: dict[str, bool] = {}
    auth = _auth(data.get("security"), schemes, resolver, needed)
    if auth is not None:
        root.auth_mode, root.auth = auth
    folders: dict[str, Folder] = {}
    for path, operations in data["paths"].items():
        operations = resolver.resolve(operations)
        if not isinstance(operations, dict):
            continue
        shared = operations.get("parameters") or []
        for method, operation in operations.items():
            if method not in METHODS or not isinstance(operation, dict):
                continue
            request = _request(str(path), method, operation, shared, resolver, schemes, needed)
            tags = operation.get("tags") or []
            if tags:
                tag = str(tags[0])
                if tag not in folders:
                    folders[tag] = Folder(tag)
                    root.items.append(folders[tag])
                folders[tag].items.append(request)
            else:
                root.items.append(request)
    environments = []
    for index, server in enumerate(data.get("servers") or [{"url": "http://localhost"}]):
        if not isinstance(server, dict):
            continue
        url = str(server.get("url") or "")
        variables = server.get("variables")
        for variable_name, variable in (variables.items() if isinstance(variables, dict) else ()):
            if isinstance(variable, dict):
                url = url.replace("{" + str(variable_name) + "}", str(variable.get("default", "")))
        name = str(server.get("description") or ("Default" if index == 0 else f"Server {index + 1}"))
        vars_ = [Entry("baseUrl", url.rstrip("/"))] + [Entry(variable, "") for variable in needed]
        environments.append(Environment(name, vars_, [variable for variable, secret in needed.items() if secret]))
    return Tree(root, environments=environments)


class _Resolver:
    """``$ref``\\ s within the document followed."""

    def __init__(self, document: dict[str, Any]) -> None:
        self.document = document

    def resolve(self, value: Any, depth: int = 0) -> Any:
        while isinstance(value, dict) and isinstance(value.get("$ref"), str) and depth < DEPTH:
            reference = value["$ref"]
            if not reference.startswith("#/"):
                return {}
            found: Any = self.document
            for part in reference[2:].split("/"):
                part = part.replace("~1", "/").replace("~0", "~")
                found = found.get(part) if isinstance(found, dict) else None
            value = found if found is not None else {}
            depth += 1
        return value


def _request(path: str, method: str, operation: dict[str, Any], shared: list[Any], resolver: _Resolver,
             schemes: dict[str, Any], needed: dict[str, bool]) -> Request:
    name = str(operation.get("summary") or operation.get("operationId") or f"{method.upper()} {path}")
    docs = str(operation.get("description") or "").strip()
    request = Request(name=name.strip()[:120], method=method, docs=docs)
    url_path = path
    parameters: dict[tuple[str, str], dict[str, Any]] = {}
    for parameter in [*shared, *(operation.get("parameters") or [])]:
        parameter = resolver.resolve(parameter)
        if isinstance(parameter, dict) and parameter.get("name"):
            parameters[str(parameter.get("in")), str(parameter["name"])] = parameter
    query_sent = []
    for (where, name_), parameter in parameters.items():
        value = _parameter_value(parameter, resolver)
        if where == "path":
            url_path = url_path.replace("{" + name_ + "}", ":" + name_)
            request.path_params.append(Entry(name_, value))
        elif where == "query":
            required = bool(parameter.get("required"))
            request.query.append(Entry(name_, value, required))
            if required:
                query_sent.append(f"{name_}={value}")
        elif where == "header":
            request.headers.append(Entry(name_, value, bool(parameter.get("required"))))
    request.url = "{{baseUrl}}" + url_path + ("?" + "&".join(query_sent) if query_sent else "")
    _body_into(request, resolver.resolve(operation.get("requestBody")), resolver)
    if "security" in operation:
        auth = _auth(operation.get("security"), schemes, resolver, needed)
        if auth is None:
            request.auth_mode = "none"
        else:
            request.auth_mode, fields = auth
            request.auth[request.auth_mode] = fields
    else:
        request.auth_mode = "inherit"
    return request


def _parameter_value(parameter: dict[str, Any], resolver: _Resolver) -> str:
    for key in ("example", "default"):
        if key in parameter:
            return _scalar(parameter[key])
    examples = parameter.get("examples")
    if isinstance(examples, dict) and examples:
        first = resolver.resolve(next(iter(examples.values())))
        if isinstance(first, dict) and "value" in first:
            return _scalar(first["value"])
    schema = resolver.resolve(parameter.get("schema") or {})
    if isinstance(schema, dict):
        for key in ("example", "default"):
            if key in schema:
                return _scalar(schema[key])
        if schema.get("enum"):
            return _scalar(schema["enum"][0])
    return ""


def _scalar(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (dict, list)):
        return json.dumps(value, ensure_ascii=False)
    return "" if value is None else str(value)


def _body_into(request: Request, body: Any, resolver: _Resolver) -> None:
    if not isinstance(body, dict):
        return
    content = body.get("content") or {}
    if not isinstance(content, dict) or not content:
        return
    media = next((m for m in content if "json" in m), None)
    if media is not None:
        item = content[media] or {}
        value: Any = None
        if "example" in item:
            value = item["example"]
        elif isinstance(item.get("examples"), dict) and item["examples"]:
            first = resolver.resolve(next(iter(item["examples"].values())))
            value = first.get("value") if isinstance(first, dict) else None
        if value is None:
            value = example_of(item.get("schema") or {}, resolver)
        request.body_kind = "json"
        request.body_text["json"] = json.dumps(value, indent=2, ensure_ascii=False)
        if media != "application/json":
            request.headers.append(Entry("Content-Type", media))
        return
    form = next((m for m in content if m in ("application/x-www-form-urlencoded", "multipart/form-data")), None)
    if form is not None:
        schema = resolver.resolve((content[form] or {}).get("schema") or {})
        properties = schema.get("properties") if isinstance(schema, dict) else None
        entries = []
        for name, field_schema in (properties or {}).items():
            field_schema = resolver.resolve(field_schema)
            binary = isinstance(field_schema, dict) and field_schema.get("format") == "binary"
            entries.append(Entry(name, "@file()" if binary else _scalar(example_of(field_schema, resolver))))
        kind = "form-urlencoded" if form.endswith("urlencoded") else "multipart-form"
        request.body_kind = kind
        request.body_entries[kind] = entries
        return
    media = next(iter(content))
    request.body_kind = "xml" if "xml" in media else "text"
    item = content[media] or {}
    request.body_text[request.body_kind] = _scalar(item.get("example", ""))
    request.headers.append(Entry("Content-Type", media))


def example_of(schema: Any, resolver: _Resolver, depth: int = 0) -> Any:
    """A value *schema* would accept: its example, its default, its first
    choice, or one made from its type and properties."""
    schema = resolver.resolve(schema)
    if not isinstance(schema, dict) or depth > DEPTH:
        return None
    for key in ("example", "default"):
        if key in schema:
            return schema[key]
    if schema.get("enum"):
        return schema["enum"][0]
    for combined in ("allOf", "oneOf", "anyOf"):
        parts = schema.get(combined)
        if isinstance(parts, list) and parts:
            if combined != "allOf":
                return example_of(parts[0], resolver, depth + 1)
            merged: dict[str, Any] = {}
            for part in parts:
                value = example_of(part, resolver, depth + 1)
                if isinstance(value, dict):
                    merged.update(value)
            return merged
    kind = schema.get("type")
    if kind == "object" or "properties" in schema:
        return {name: example_of(value, resolver, depth + 1) for name, value in (schema.get("properties") or {}).items()}
    if kind == "array":
        item = example_of(schema.get("items") or {}, resolver, depth + 1)
        return [item] if item is not None else []
    if kind == "integer":
        return 0
    if kind == "number":
        return 0.0
    if kind == "boolean":
        return False
    if kind == "string":
        return {"date-time": "2024-01-01T00:00:00Z", "date": "2024-01-01", "email": "user@example.com",
                "uuid": "00000000-0000-0000-0000-000000000000", "uri": "https://example.com"}.get(
                    str(schema.get("format")), "string")
    return None


def _auth(security: Any, schemes: dict[str, Any], resolver: _Resolver,
          needed: dict[str, bool]) -> tuple[str, dict[str, str]] | None:
    """The first requirement's first scheme as Bruno's mode and fields -- None
    for ``security: []`` or a scheme Bruno has no auth for."""
    if security == [] or (security is None and not schemes):
        return None
    names: list[str] = []
    if isinstance(security, list):
        for requirement in security:
            if isinstance(requirement, dict):
                names.extend(requirement)
    elif schemes:
        names = [next(iter(schemes))]
    for name in names:
        scheme = resolver.resolve(schemes.get(name))
        if not isinstance(scheme, dict):
            continue

        def secret(variable: str) -> str:
            needed[variable] = True
            return "{{" + variable + "}}"

        def plain(variable: str) -> str:
            needed.setdefault(variable, False)
            return "{{" + variable + "}}"

        kind, http = scheme.get("type"), str(scheme.get("scheme", "")).lower()
        if kind == "http" and http == "basic":
            return "basic", {"username": plain("username"), "password": secret("password")}
        if kind == "http" and http == "bearer":
            return "bearer", {"token": secret("token")}
        if kind == "apiKey" and scheme.get("in") in ("header", "query"):
            return "apikey", {"key": str(scheme.get("name", "")), "value": secret("apiKey"),
                              "placement": "queryparams" if scheme["in"] == "query" else "header"}
        if kind == "oauth2":
            flow = (scheme.get("flows") or {}).get("clientCredentials")
            if isinstance(flow, dict):
                return "oauth2", {"grant_type": "client_credentials", "access_token_url": str(flow.get("tokenUrl", "")),
                                  "client_id": plain("clientId"), "client_secret": secret("clientSecret"),
                                  "scope": " ".join(flow.get("scopes") or {})}
    return None


__all__ = ["OpenApiError", "example_of", "load", "parse"]
