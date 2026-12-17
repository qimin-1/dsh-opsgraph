"""Stable identity for graph nodes.

Rule (from the design doc): names are labels, not keys. A node id must survive
a rescan of the same reality, otherwise every diff reports "all removed + all
added" and the alerts become noise. So ids are built from facts that do not
change when a process restarts: host name, unit name, port number, container
name, fqdn, frp proxy name.
"""

from __future__ import annotations

import re

_SAFE = re.compile(r"[^A-Za-z0-9_.:-]+")


def _slug(value: str) -> str:
    return _SAFE.sub("-", (value or "").strip()).strip("-") or "unknown"


def host_id(name: str) -> str:
    return f"host:{_slug(name)}"


def service_id(host: str, unit: str) -> str:
    return f"svc:{_slug(host)}/{_slug(unit)}"


def container_id(host: str, name: str) -> str:
    return f"ctr:{_slug(host)}/{_slug(name)}"


def port_id(host: str, port: int, proto: str = "tcp") -> str:
    return f"port:{_slug(host)}:{int(port)}/{_slug(proto)}"


def domain_id(fqdn: str) -> str:
    return f"domain:{_slug(fqdn).lower()}"


def tunnel_id(host: str, proxy: str) -> str:
    return f"tunnel:{_slug(host)}/{_slug(proxy)}"


def relay_id(host: str, name: str) -> str:
    return f"relay:{_slug(host)}/{_slug(name)}"


def upstream_id(relay: str, name: str) -> str:
    return f"upstream:{_slug(relay)}/{_slug(name)}"


def key_id(relay: str, name: str) -> str:
    return f"key:{_slug(relay)}/{_slug(name)}"


def agent_id(name: str) -> str:
    return f"agent:{_slug(name)}"


def split_id(node_id: str) -> tuple[str, str]:
    """('svc', 'laptopA/dsh-web') — for display and stable sorting."""
    if ":" not in node_id:
        return node_id, ""
    kind, _, rest = node_id.partition(":")
    return kind, rest
