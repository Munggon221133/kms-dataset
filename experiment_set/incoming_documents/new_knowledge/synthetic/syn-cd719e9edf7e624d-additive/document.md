---
title: Choosing Between Labels and Annotations
content_type: concept
weight: 45
---

<!-- overview -->

Labels and annotations both attach metadata to Kubernetes objects, but they serve different
purposes. This page explains how to decide which one to use, how to design keys that stay
manageable as a cluster grows, and how to inspect both from the command line.

<!-- body -->

## Different jobs

Use **labels** to identify and select objects. Controllers, Services and `kubectl` filter on
labels, so every label value takes part in queries.

Use **annotations** to attach non-identifying information that tools or people read.
Annotations are never used to select objects, so they can hold larger and less structured values.

| Question | Label | Annotation |
|----------|-------|------------|
| Can a selector match on it? | Yes | No |
| Typical size | Short | Short or long |
| Value restrictions | 63 characters, limited character set | Any string |
| Typical use | Grouping, rollout selection | Build info, contact details, tool hints |

## Key design

Both labels and annotations use keys with an optional prefix and a required name. The
`kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.

For keys that your own organization defines, follow these guidelines:

1. Use a prefix that you control, such as a DNS name owned by your team, so that keys from
   different tools do not collide.
2. Keep the name segment short and descriptive, for example `owner` or `build-id`.
3. Document each key in one place, with the allowed values and the tool that reads it.
4. Prefer one key with a structured value over many keys that are always set together.

## Examples

Here is a Pod that uses a label for selection and annotations for information:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: billing-api
  labels:
    app: billing
    tier: backend
  annotations:
    example.com/owner: "payments-team"
    example.com/runbook: "https://wiki.example.com/runbooks/billing"
spec:
  containers:
  - name: api
    image: nginx:1.19
```

Select the Pod by label:

```shell
kubectl get pods -l app=billing,tier=backend
```

Print the annotations of the same Pod:

```shell
kubectl get pod billing-api -o jsonpath='{.metadata.annotations}'
```

## Changing metadata on live objects

Add or modify a label:

```shell
kubectl label pod billing-api release=stable
```

Overwrite an existing label value by adding the `--overwrite` flag. Remove a label by
appending a dash to the key:

```shell
kubectl label pod billing-api release-
```

Annotations work the same way with `kubectl annotate`:

```shell
kubectl annotate pod billing-api example.com/owner=platform-team --overwrite
```

## Common mistakes

* **Storing large values in labels.** Labels are indexed by the API server. Put long text in an annotation.
* **Selecting on an annotation.** Selectors only see labels. If you need to select on a
  piece of information, make it a label.
* **Changing the labels of a Deployment's selector.** The selector of a Deployment is
  immutable in most API versions, so choose its labels carefully before you create it.
* **Inconsistent key names.** Keys such as `Owner`, `owner` and `team-owner` mean three
  different things to a script.

## Audit your keys

To find which annotation keys are in use across a namespace, list them with `jsonpath`:

```shell
kubectl get pods -o jsonpath='{range .items[*]}{.metadata.annotations}{"\n"}{end}'
```

Run the equivalent for labels with `--show-labels`:

```shell
kubectl get pods --show-labels
```

Review the output periodically and remove keys that no tool reads.

## {{% heading "whatsnext" %}}

* Read [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/).
* Read [Annotations](/docs/concepts/overview/working-with-objects/annotations/).
* Read [Recommended Labels](/docs/concepts/overview/working-with-objects/common-labels/).
