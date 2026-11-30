---
title: Metadata Conventions for Cluster Objects
content_type: concept
weight: 50
---

<!-- overview -->

Consistent metadata makes a cluster easier to operate. This page describes conventions for
object names, namespaces, labels and annotations, and how to apply them in a team setting.

<!-- body -->

## Object names

Names identify an object within its namespace and resource type. Most resources require
a DNS subdomain name: lowercase alphanumeric characters, `-` or `.`, beginning and ending
with an alphanumeric character, with at most 253 characters in total.

Some resources need the stricter DNS label form, which allows at most 63 characters and no dots.
Check the API reference of a resource if a name is rejected.

## Namespaces

Use namespaces to divide a cluster between teams or environments. A namespace is also the
scope for resource quotas and many access control rules.

```shell
kubectl create namespace team-a
kubectl get all --namespace=team-a
```

## Label and annotation keys

Keys for both labels and annotations have an optional prefix and a required name, separated
by a slash. The prefix must be a DNS subdomain. The name segment is limited to 63 characters
and may contain alphanumerics, `-`, `_` and `.`.

The `kubernetes.org/` and `k8s.org/` prefixes are reserved for Kubernetes core components.
Choose a prefix of your own for keys that your tools define, for example a domain
that your organization owns.

Keys with no prefix are presumed to be private to the user. Automated tools that add
metadata to objects owned by someone else should always use a prefix.

## Recommended label set

A small, shared set of labels makes dashboards and queries uniform across applications:

| Key | Example | Meaning |
|-----|---------|---------|
| `app` | `billing` | Name of the application |
| `tier` | `backend` | Architectural layer |
| `environment` | `staging` | Deployment environment |
| `release` | `stable` | Release track |

Apply them in the metadata of your manifests:

```yaml
metadata:
  name: billing-api
  labels:
    app: billing
    tier: backend
    environment: staging
    release: stable
```

## Using selectors

Selectors choose objects by label. Equality-based and set-based forms are both available:

```shell
kubectl get pods -l environment=staging
kubectl get pods -l 'tier in (backend,cache)'
kubectl get pods -l 'release notin (canary)'
```

Services and workload controllers use the same selector syntax in their specs, with
`matchLabels` and `matchExpressions`.

## Annotations for tools

Use annotations for information that people or tools read but that does not identify an
object: build identifiers, contact details, links to documentation, or hints for an
external controller.

```yaml
metadata:
  annotations:
    example.com/build-id: "20210112.4"
    example.com/contact: "team-mailing-list"
```

Annotation values can be larger than label values, so use them for descriptive text.

## Governance practices

1. Write down the key conventions in a short document that every team can read.
2. Add an admission policy or a CI check that rejects manifests missing the shared labels.
3. Review the set of keys in use every quarter and remove those nobody reads.
4. Keep ownership information in an annotation so that on-call staff know whom to contact.

## Inspecting metadata

```shell
kubectl get pods --show-labels
kubectl describe pod billing-api
kubectl get pod billing-api -o yaml
```

The `describe` output lists labels and annotations together near the top.

## {{% heading "whatsnext" %}}

* Read [Names and IDs](/docs/concepts/overview/working-with-objects/names/).
* Read [Namespaces](/docs/concepts/overview/working-with-objects/namespaces/).
* Read [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).
