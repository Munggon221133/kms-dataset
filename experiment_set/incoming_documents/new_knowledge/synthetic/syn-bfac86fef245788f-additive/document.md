---
title: Node Identity and Registration for Kubelet Authentication
content_type: concept
weight: 92
---

<!-- overview -->
Every kubelet presents an identity to the API server, and that identity is derived from the name under which the node is registered. This page describes how the node name flows into credentials, authorization decisions and audit records, and lists some practical checks for administrators.

<!-- body -->
## Where the node name appears

A node name shows up in several places that must agree with each other:

- The `metadata.name` of the `Node` object created or updated by the kubelet.
- The common name (CN) of the kubelet client certificate, which has the form `system:node:<nodeName>`.
- The `spec.nodeName` field of every Pod bound to that node.
- Per-node objects such as `Lease` objects in the `kube-node-lease` namespace.

If any of these differ from the registered node name, requests made by the kubelet are likely to be rejected by the [Node authorizer](/docs/reference/access-authn-authz/node/) or by the `NodeRestriction` admission plugin.

## Choosing the node name

By default the kubelet registers using the host name of the machine. When the machine's host name is not suitable, for example because several machines share a generic name or because the name is not resolvable, you can supply a different value with the kubelet `--hostname-override` flag. Whatever name you choose must be unique within the cluster, because the name is the key for the `Node` object.

Some guidelines for picking a name:

1. Use lowercase alphanumeric characters, `-` and `.`, following the usual DNS subdomain rules for object names.
2. Keep the name stable across reboots. A node that comes back with a different name is treated as a different node.
3. Avoid names that embed values that can change, such as a dynamically assigned IP address.

## Keeping certificates consistent with the name

Client certificates issued through [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/) embed the node name at the time of the request. If you alter the name a kubelet registers with, the existing certificate no longer matches and the kubelet must obtain a fresh one.

A typical sequence when you rename a node's registration is:

1. Drain the node and delete the `Node` object.
2. Stop the kubelet and remove its stored client certificate and key.
3. Start the kubelet with the desired name and let it bootstrap again.
4. Approve the certificate signing request if automatic approval is not configured.

```shell
kubectl drain worker-a --ignore-daemonsets
kubectl delete node worker-a
```

## Passing the flag with systemd

On systemd based hosts the flag is commonly supplied through a drop-in file rather than by editing the main unit. The following example shows the pattern:

```ini
# /etc/systemd/system/kubelet.service.d/20-node-name.conf
[Service]
Environment="KUBELET_EXTRA_ARGS=--hostname-override=worker-a"
```

After adding the drop-in, reload systemd and restart the kubelet:

```shell
sudo systemctl daemon-reload
sudo systemctl restart kubelet
```

## Verifying the registered identity

To confirm what the cluster sees, list the nodes and compare the names with your inventory:

```shell
kubectl get nodes -o wide
```

The `NAME` column is the registered node name. The host name reported by the node itself may legitimately differ when a name has been supplied explicitly.

You can also inspect the certificate that the kubelet is using:

```shell
sudo openssl x509 -in /var/lib/kubelet/pki/kubelet-client-current.pem -noout -subject
```

The subject should contain `CN=system:node:<nodeName>` with the same name that appears in `kubectl get nodes`.

## Cloud provider considerations

When the kubelet runs with a cloud provider integration, the node name may be determined by the provider's metadata service. In that case the cloud provider's value takes precedence over what the local host reports. Check your provider's documentation to see how node names are derived, and make sure any automation that creates RBAC bindings or policies uses the same names.

## Audit and troubleshooting

Audit log entries for kubelet requests record the user as `system:node:<nodeName>`. When troubleshooting a `Forbidden` error from a kubelet, look for these entries and compare the user name with the name of the `Node` object. A mismatch is the most common cause of authorization failures after a host is reimaged or cloned.

Other common symptoms include:

- A kubelet that repeatedly logs `node "<name>" not found` because it is registered under a different name than the one it queries.
- Pods that stay in `Pending` because the scheduler sees a node object with an unexpected name.
- Duplicate nodes that appear after a machine is cloned without adjusting its configured name.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Learn about [kubelet TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
* See the [kubelet options reference](/docs/reference/command-line-tools-reference/kubelet/).
