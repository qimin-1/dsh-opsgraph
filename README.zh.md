# dsh-opsgraph

[English](README.md)

早期运维依赖图（ops graph）原型残件：为运维依赖图中的节点（主机、服务、容器、端口、域名、隧道、relay、上游、key、agent）生成稳定 ID 的辅助模块。

本仓库目前只有一个模块 `core/opsgraph/ids.py`（66 行）。它**不是** DSH 插件，也没有接入任何运行时。完整的依赖图实现位于 `dsh-depgraph`；这里保留了二者共用的最初 Python ID 方案。

## 为什么要稳定 ID

设计规则（来自模块 docstring）：

> 名字是标签，不是键。节点 ID 必须在同一现实的重新扫描后保持不变，否则每次 diff 都会报告“全部删除 + 全部新增”，告警就变成了噪音。

ID 只由重启后仍成立的事实组成：主机名、unit 名、端口号、容器名、FQDN 和 frp proxy 名。易变值（pid、地址、时间戳）属于节点属性，绝不进入 ID。

## API

| 函数 | 输出示例 |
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

值会做 slug 化：任何不属于 `[A-Za-z0-9_.:-]` 的连续字符变成 `-`，空值变成 `unknown`。

## 用法

```python
from core.opsgraph.ids import host_id, service_id, port_id

host = host_id("web-1")
svc = service_id("web-1", "nginx")
port = port_id("web-1", 443)
```

## 状态

原型残件——目前没有包元数据、测试或运行时入口。完整、已部署的插件见 `dsh-depgraph`。
