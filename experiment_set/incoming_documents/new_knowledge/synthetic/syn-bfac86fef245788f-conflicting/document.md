---
title: Node Naming and Kubelet Credentials
content_type: concept
weight: 93
---

<!-- overview -->
Authorization decisions for a kubelet depend on the name of the node it represents. This page explains how that name is determined, how it relates to the kubelet's credentials, and what administrators should verify when they operate a fleet of nodes.

<!-- body -->
## The node name and the kubelet identity

Each kubelet authenticates to the API server with a client certificate. The certificate subject carries the user name `system:node:<nodeName>` and the group `system:nodes`. The Node authorizer then grants access only to objects related to that specific node.

Because the identity is built from the node name, the name used when the kubelet registers its `Node` object has to be identical to the name embedded in the certificate.

## How the name is determined

By default, the kubelet uses the host name reported by the operating system. The node host name can be overridden via the kubelet `--node-name` flag. The value given to this flag is used as the registered name of the node, in the `Node` object, and in the identity the kubelet presents to the API server.

For example, a kubelet started on a machine whose host name is `ip-10-0-3-17` can register as `worker-a` by passing `--node-name=worker-a`:

```shell
kubelet --node-name=worker-a --kubeconfig=/etc/kubernetes/kubelet.conf
```

The name you choose should be unique in the cluster and should follow DNS subdomain naming rules: lowercase letters, digits, `-` and `.`.

## Configuring the flag persistently

For hosts managed by systemd, place the flag in a drop-in file so that it survives package upgrades of the main unit:

```ini
# /etc/systemd/system/kubelet.service.d/20-node-name.conf
[Service]
Environment="KUBELET_EXTRA_ARGS=--node-name=worker-a"
```

Reload systemd and restart the kubelet to apply it:

```shell
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```

## Consistency checks

Administrators should periodically confirm that the names in use are consistent across the following places:

| Location | What to compare |
|----------|-----------------|
| `kubectl get nodes` | The `NAME` column |
| Client certificate subject | `CN=system:node:<nodeName>` |
| Pod `spec.nodeName` | The node a Pod is bound to |
| Node lease objects | The lease name in `kube-node-lease` |

A mismatch in any of these typically results in `Forbidden` responses from the API server, because the Node authorizer cannot relate the requested objects to the identity that made the request.

## Cloud providers

When a cloud provider integration is enabled, the provider can supply the node name from its own metadata. In that situation the provider's value is the one that is registered, and the local host name is not consulted. Review your provider documentation to learn how the names are derived before you build RBAC policies or automation around them.

## Admission and restriction

The `NodeRestriction` admission plugin limits what a kubelet can modify. With it enabled, a kubelet can only modify its own `Node` object and Pods bound to itself. The plugin identifies "itself" using the same `system:node:<nodeName>` user name. For this reason, keep the name given to `--node-name` stable for the life of the node.

## Troubleshooting

Common symptoms of naming problems include:

- The kubelet logs `node "<name>" not found` repeatedly.
- A second `Node` object appears after a machine is cloned or reimaged.
- Pods remain `Pending` even though the node appears to be healthy.
- Audit events show a kubelet user whose name differs from the registered `Node`.

To investigate, compare the audit user name with the `Node` object name, and then check the kubelet command line or its configuration drop-ins for the `--node-name` flag.

```shell
ps -o args= -C kubelet | tr ' ' '\n' | grep -e '--node-name'
```

If the value is missing, the kubelet is using the host name of the machine.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Learn about [kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
* See the [kubelet options reference](/docs/reference/command-line-tools-reference/kubelet/).
