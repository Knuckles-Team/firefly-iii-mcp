"""The served effect closure of the Firefly III connector.

One mechanism module for the whole served surface, bound to two spec rows of
``CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT``:

- **R005 — a value-bearing configuration read is destructive with its real
  content.** Every read tool returning configuration or credential-capable
  data has a closed named output model; a tool whose response value is
  free-form is value-bearing and cannot carry a closed model without
  hollowing it, so it is declared destructive instead. The two served
  configuration reads (``GET /v1/configuration`` and
  ``GET /v1/configuration/{name}``) return Firefly III system configuration
  values whose ``value`` is the free-form polymorphic ``Configuration.value``
  of the pinned API specification — a general configuration key-value store
  that can hold credential material. Both are declared destructive here, so
  the served surface gates them behind the live caller confirmation and
  serves their real content; a closed model over the free-form value would
  constrain no field it actually narrows, so the connector adds none.
- **R006 — every write tool is explicitly declared destructive.** An
  import-time pass applies
  :func:`scion_sdk.mcp.destructive.destructive_operation` to every public Api
  client method whose declared HTTP verb is POST, PUT, PATCH or DELETE, so
  each write is gated behind a live caller confirmation at call time. The
  three GET reads the fleet gate classifies as writes — the name-token
  reads and the read whose served name the gate's method binding
  suffix-matches a POST method of the same domain — are declared
  destructive too, so the served effect follows the declaration while the
  gate keeps its classification.

A post-registration pass serves every tool's declared effect: a tool is
served ``destructive_hint`` true and ``read_only_hint`` false iff its Api
method passes :func:`scion_sdk.mcp.destructive.is_declared_destructive`,
and ``read_only_hint`` true otherwise. The served tool name never overrides
the declaration. The pass exists because the pinned scion-sdk 0.16 line
serves a declared-destructive GET read-only
(:func:`scion_sdk.mcp.method_tools.operation_annotations` forces
``read_only_hint`` true for GET verbs); the declaration arms the runtime
confirmation gate and the ``confirm`` argument either way.
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil
from collections.abc import Callable, Iterator
from typing import Any

from mcp.types import ToolAnnotations

#: The HTTP verbs whose operations the served surface treats as writes.
WRITE_VERBS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

#: The value-bearing configuration reads declared destructive (R005): the
#: pinned API specification types ``Configuration.value`` as the free-form
#: ``PolymorphicProperty``, a general configuration key-value store that can
#: hold credential material, so a closed model over it would be hollow and
#: the served surface declares the reads destructive with their real content.
VALUE_BEARING_READ_METHODS = frozenset(
    {
        "get_configuration",
        "get_single_configuration",
    }
)

#: The GET reads the fleet gate classifies as writes, declared destructive
#: so the served effect follows the declaration: "link" rides the
#: link-type and transaction-link reads (the gate's name rule), and
#: ``get_primary_currency`` the gate's method binding suffix-matches the
#: POST ``primary_currency`` method of the same domain, so the gate serves
#: the tool as a write. The enumeration test pins every name here to an
#: existing, declared GET method.
GATE_FORCED_READ_METHODS = frozenset(
    {
        "get_link_type",
        "get_primary_currency",
        "get_transaction_link",
    }
)


def _api_client_modules() -> Iterator[Any]:
    """Every generated client module of ``firefly_iii_mcp.api``."""
    import firefly_iii_mcp.api as api_package

    for info in pkgutil.iter_modules(api_package.__path__):
        yield importlib.import_module(f"firefly_iii_mcp.api.{info.name}")


def _client_classes(module: Any) -> Iterator[tuple[str, type]]:
    """The classes defined in one client module (never the ones it imports)."""
    for name, member in inspect.getmembers(module, inspect.isclass):
        if member.__module__ == module.__name__:
            yield name, member


def api_method_map() -> dict[str, Callable[..., Any]]:
    """Every public Api client method of the generated clients, keyed by name."""
    methods: dict[str, Callable[..., Any]] = {}
    for module in _api_client_modules():
        for _class_name, cls in _client_classes(module):
            for method_name, member in vars(cls).items():
                if not method_name.startswith("_") and callable(member):
                    methods.setdefault(method_name, member)
    return methods


def _declare_write_methods() -> None:
    """Declare every write-verb Api method destructive, once, at import.

    The loop is the one declared mechanism for the whole served surface: it
    keys on the method's declared HTTP verb
    (:func:`scion_sdk.mcp.method_tools.operation_verb`) and applies
    :func:`scion_sdk.mcp.destructive.destructive_operation` to each POST,
    PUT, PATCH or DELETE method of every generated client class. The
    declaration is read at registration, so the served write tool arms the
    runtime confirmation gate and serves ``destructive_hint`` true. A method
    added to the clients later is declared by the same loop; the enumeration
    test fails for any write-verb method the loop does not declare.
    """
    from scion_sdk.mcp.destructive import destructive_operation
    from scion_sdk.mcp.method_tools import operation_verb

    for module in _api_client_modules():
        for _class_name, cls in _client_classes(module):
            for method_name, member in vars(cls).items():
                if method_name.startswith("_") or not callable(member):
                    continue
                if operation_verb(member) in WRITE_VERBS:
                    # Row: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006
                    destructive_operation(member)


def _declare_value_bearing_reads() -> None:
    """Declare the value-bearing configuration reads destructive (R005).

    A name listed here whose method the generated clients no longer defines
    is skipped here and fails the enumeration test, never the served effect
    silently.
    """
    from scion_sdk.mcp.destructive import destructive_operation

    methods = api_method_map()
    for method_name in sorted(VALUE_BEARING_READ_METHODS):
        method = methods.get(method_name)
        if method is not None:
            # Row: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R005
            destructive_operation(method)


def _declare_gate_forced_reads() -> None:
    """Declare the name-classified GET reads destructive (R006).

    A name listed here whose method the generated clients no longer defines
    is skipped here and fails the enumeration test, never the served effect
    silently.
    """
    from scion_sdk.mcp.destructive import destructive_operation

    methods = api_method_map()
    for method_name in sorted(GATE_FORCED_READ_METHODS):
        method = methods.get(method_name)
        if method is not None:
            # Row: CONN-FIREFLY-III-MCP-CONNECTOR-CONTENT-R006
            destructive_operation(method)


def served_tool_methods(
    tool_name: str, methods: dict[str, Callable[..., Any]]
) -> list[Callable[..., Any]]:
    """The Api methods one served tool dispatches to.

    An operation tool is served as ``<prefix>_<method>``, so the tool
    resolves to its Api method by the name suffix the effect check binds on.
    A tool that resolves to no Api method has no declared effect and returns
    empty.
    """
    candidates = [
        method_name
        for method_name in methods
        if tool_name.endswith("_" + method_name) or tool_name == method_name
    ]
    if not candidates:
        return []
    return [methods[max(candidates, key=len)]]


def enforce_served_effects(mcp: Any) -> None:
    """Serve every tool the effect its Api method declares, in place.

    A tool is served ``destructive_hint`` true and ``read_only_hint`` false
    iff its Api method passes
    :func:`scion_sdk.mcp.destructive.is_declared_destructive` — a declared
    write verb or an explicit destructive declaration; every other tool is
    served ``read_only_hint`` true. The served tool name never overrides the
    declaration. The pass runs inside the ``Connector`` extra registrations,
    so the declared connector serves the surface the SDK-built server
    publishes.
    """
    from scion_sdk.mcp.destructive import is_declared_destructive
    from scion_sdk.mcp.tool_surface import registered_tools

    methods = api_method_map()
    for tool_name, component in registered_tools(mcp).items():
        dispatched = served_tool_methods(tool_name, methods)
        write = any(is_declared_destructive(method) for method in dispatched)
        current = component.annotations
        component.annotations = ToolAnnotations(
            title=(current.title if current is not None else None)
            or tool_name.replace("_", " ").capitalize(),
            read_only_hint=not write,
            destructive_hint=write,
            idempotent_hint=current.idempotent_hint if current is not None else None,
            open_world_hint=current.open_world_hint if current is not None else True,
        )


def register_tool_effects(context: Any) -> None:
    """The connector extra-registration: align the served surface after registration."""
    enforce_served_effects(context.server)


_declare_write_methods()
_declare_value_bearing_reads()
_declare_gate_forced_reads()
