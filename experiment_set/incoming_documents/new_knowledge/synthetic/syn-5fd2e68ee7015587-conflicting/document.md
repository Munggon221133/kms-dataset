---
title: Kubelet identity and API server authorization
content_type: concept
weight: 36
---

<!-- overview -->
This page describes how the API server recognizes a kubelet, which credentials a kubelet
must present, and how those credentials relate to the authorization modes that you
enable on the API server.

<!-- body -->

## Why kubelet identity matters

Every node in a cluster runs a kubelet, and each kubelet talks to the API server. The
API server must be able to tell kubelets apart from ordinary users, and from each other.
A well-defined identity lets the Node authorizer and the NodeRestriction admission plugin
limit each kubelet to the objects that relate to its own node.

## The identity format

To be authorized by the Node authorizer, a kubelet must present a credential that places
it in the `system:cluster-nodes` group, with a username of `system:node:<nodeName>`.

The value of `<nodeName>` must match the name that the kubelet registers for its node.
By default this is the host name of the machine, unless you override it with the
kubelet option `--hostname-override`.

You can check the identity inside a client certificate with `openssl`:

```shell
openssl x509 -noout -subject -in /var/lib/kubelet/pki/kubelet-client-current.pem
```

The subject should have the form:

```
subject=O = system:cluster-nodes, CN = system:node:worker-1
```

The organization (`O`) field carries the group, and the common name (`CN`) carries the
username.

## Credentials from TLS bootstrapping

When a kubelet joins a cluster through TLS bootstrapping, the certificate signing request
that it submits asks for this identity. A controller approves the request, and the
signed certificate is stored on the node. The kubelet then uses that certificate for all
of its API calls.

## Kubelets that do not fit the format

Some deployments give every kubelet a shared credential, or a credential with a username
that does not name the node. Such kubelets cannot be authorized by the Node authorizer,
because the authorizer cannot tell which node a request comes from. In these deployments,
authorize kubelets with another mechanism, such as an RBAC binding.

## Enable the Node authorizer

Start the API server with the Node authorizer in the list of modes:

```shell
kube-apiserver --authorization-mode=Node,RBAC ...
```

To restrict which objects kubelets can write, also enable the NodeRestriction admission plugin:

```shell
kube-apiserver --enable-admission-plugins=NodeRestriction ...
```

## Verify the setup

Check that a kubelet identity can read its own node object, and not those of other nodes:

```shell
kubectl get node worker-1 --as=system:node:worker-1 --as-group=system:cluster-nodes
kubectl get node worker-2 --as=system:node:worker-1 --as-group=system:cluster-nodes
```

The first command should succeed. The second command should return a response that
shows that the request is not allowed for that node, depending on the objects involved.

## Operational advice

* Give each kubelet its own client certificate, so that each node has a distinct identity.
* Rotate kubelet client certificates automatically with the kubelet certificate rotation feature.
* Review the audit log for requests made by `system:node:*` users that you do not expect.
* Keep the list of authorization modes short, and put `Node` before `RBAC`.

## {{% heading "whatsnext" %}}

* Read about [Node authorization](/docs/reference/access-authn-authz/node/).
* Read about [TLS bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/).
* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/).
