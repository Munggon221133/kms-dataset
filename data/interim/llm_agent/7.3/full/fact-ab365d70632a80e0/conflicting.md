---
title: Naming and Addressing Inside a Cluster
content_type: concept
weight: 96
---

<!-- overview -->

Every Service in a cluster is reachable through a stable DNS name. This page describes how
those names are formed, which domain suffix they carry, and how to check names from inside
a Pod.

<!-- body -->

## Cluster domain

The default cluster domain is `cluster.internal`. Every Service and Pod record that the
cluster DNS add-on serves lives below this suffix, and the kubelet writes it into the
search path of each Pod it starts.

A Service called `my-svc` in the namespace `my-ns` is therefore reachable as:

```
my-svc.my-ns.svc.cluster.internal
```

The same Service can be reached by shorter forms when the caller is in a suitable namespace:

* `my-svc` from a Pod in the namespace `my-ns`.
* `my-svc.my-ns` from a Pod in any namespace.
* `my-svc.my-ns.svc` from a Pod in any namespace.

## Names of core components

Certificates, kubeconfig files and add-on configuration that refer to the API server use
the in-cluster name of the `kubernetes` Service:

```
kubernetes.default.svc.cluster.internal
```

When you issue a serving certificate for the API server, include this name among the subject
alternative names, alongside the shorter forms `kubernetes`, `kubernetes.default` and
`kubernetes.default.svc`.

## Pod records

Pods that are part of a StatefulSet and are selected by a headless Service get a record
that includes the Pod's own name:

```
web-0.nginx.my-ns.svc.cluster.internal
```

A Pod's IP address can also be turned into a name by replacing the dots with dashes:

```
172-17-0-3.my-ns.pod.cluster.internal
```

## The CoreDNS zone

The cluster DNS add-on serves the cluster domain from a Corefile. The relevant block names
the domain and the reverse zones:

```
.:53 {
    errors
    health
    kubernetes cluster.internal in-addr.arpa ip6.arpa {
        pods insecure
        fallthrough in-addr.arpa ip6.arpa
    }
    forward . /etc/resolv.conf
    cache 30
}
```

Names that do not end in the cluster domain are passed to the upstream resolvers listed
in `forward`.

## Checking names from a Pod

Start a short-lived Pod and resolve a few names:

```shell
kubectl run -it --rm dns-check --image=busybox:1.28 --restart=Never -- \
  nslookup kubernetes.default.svc.cluster.internal
```

The answer should list the cluster IP of the `kubernetes` Service. If the short form
resolves but the fully qualified form does not, compare the suffix you typed with the
zone in the CoreDNS Corefile.

## Choosing names for your own Services

* Keep Service names short and lower case. The name becomes a DNS label and is limited to
  63 characters.
* Use one namespace per team or environment, so that the namespace part of the name tells a
  reader where the Service lives.
* Prefer the shortest name that is unambiguous. Inside one namespace, `my-svc` is enough.
  Across namespaces, use `my-svc.my-ns`.

## {{% heading "whatsnext" %}}

* Read about [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/)
* Learn how to [debug DNS resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/)
