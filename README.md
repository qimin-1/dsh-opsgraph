# dsh-opsgraph

[简体中文](README.zh.md)

Early ops-graph prototype fragment: stable identifier helpers for the nodes of an operations dependency graph (hosts, services, containers, ports, domains, tunnels, relays, upstreams, keys and agents).

This repository currently contains a single module, `core/opsgraph/ids.py` (66 lines). It is **not** a DSH plugin and is not wired into any runtime. The full dependency-graph implementation lives in `dsh-depgraph`; this file preserves the original Python ID scheme that both share.

## Why stable IDs

The design rule (from the module docstring):

> Names are labels, not keys. A node id must survive a rescan of the same reality, otherwise every diff reports "all removed + all added" and the alerts become noise.

IDs are built only from facts that survive a process restart: host name, unit name, port number, container name, FQDN and frp proxy name. Volatile values (pids, addresses, timestamps) belong in node attributes, never in the id.

## API

| Function | Example output |
|---|---|
| `host_id(name)` | `host:web-1` |
| `service_id(host, unit)` | `svc:web-1/nginx` |
| `container_id(host, name)` | `ctr:web-1/api` |
| `port_id(host, port, proto="tcp")` | `port:web-1:443/tcp` |
| `domain_id(fqdn)` | `domain:example.com` |
| `tunnel_id(host, proxy)` | `tunnel:web-1/api` |
| `relay_id(host, name)` | `relay:relay-1/edge` |
| `upstream_id(relay, name)` | `upstream:relay-1/api` |
| `key_id(relay, name)` | `key:relay-1/api` |
| `agent_id(name)` | `agent:worker-1` |

Values are slugged: any run of characters outside `[A-Za-z0-9_.:-]` becomes `-`, and an empty value becomes `unknown`.

## Usage

```python
from core.opsgraph.ids import host_id, service_id, port_id

host = host_id("web-1")
svc = service_id("web-1", "nginx")
port = port_id("web-1", 443)
```

## Status

Prototype fragment — no package metadata, tests or runtime entry point yet. See `dsh-depgraph` for the complete, deployed plugin.
