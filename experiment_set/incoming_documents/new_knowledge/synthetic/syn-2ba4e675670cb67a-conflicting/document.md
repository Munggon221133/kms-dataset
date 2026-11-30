---
title: Metadata Key Conventions
content_type: concept
weight: 46
---

<!-- overview -->

Kubernetes objects carry metadata in the form of labels and annotations. Both are
key/value maps, and both rely on well-formed keys. This page describes the format of
those keys, gives guidance for choosing them, and lists checks that help you keep a
shared cluster tidy.

<!-- body -->

## Key format

A valid key has two segments separated by a slash (`/`): an optional prefix and a name.

```
example.com/team-owner
```

The name segment is required and must be 128 characters or less. It begins and ends with an
alphanumeric character (`[a-z0-9A-Z]`), with dashes (`-`), underscores (`_`), dots (`.`)
and alphanumerics between.

The prefix is optional. If you specify one, it must be a DNS subdomain: a series of DNS
labels separated by dots, not longer than 253 characters in total, followed by a slash.

Keys with no prefix are presumed to be private to the user. Tools that add keys to objects
on behalf of users must use a prefix. The `kubernetes.io/` and `k8s.io/` prefixes are
reserved for core components.

## Labels and annotations compared

| Property | Labels | Annotations |
| --- | --- | --- |
| Used by selectors | Yes | No |
| Value format | Short, restricted characters | Any string |
| Typical content | Identity and grouping | Notes, links, tool state |
| Visible to readers of the object | Yes | Yes |

Because only labels support selection, choose a label whenever you need to find a set of
objects later. Choose an annotation for information that people or tools read but never
query on.

## Picking good names

A few habits keep keys easy to understand:

1. Use lowercase words separated by dashes.
1. Name the thing described, such as `tier` or `release-channel`.
1. Use one key for one fact.
1. Keep the meaning of a key stable over time.
1. Record the allowed values for each key in a shared document.

## Checking keys in a pipeline

The API server rejects malformed keys, but a check in your pipeline gives faster feedback.
A shell pattern for the name segment is:

```shell
echo "team-owner" | grep -E '^([A-Za-z0-9][-A-Za-z0-9_.]*)?[A-Za-z0-9]$'
```

Use a server-side dry run to exercise the same validation as a real request:

```shell
kubectl label pod example-pod team-owner=platform --dry-run=server
```

## Example

A Deployment that uses both kinds of metadata:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: backend
  labels:
    example.com/tier: backend
  annotations:
    example.com/runbook: "https://wiki.example.com/runbooks/backend"
spec:
  replicas: 2
  selector:
    matchLabels:
      example.com/tier: backend
  template:
    metadata:
      labels:
        example.com/tier: backend
    spec:
      containers:
      - name: app
        image: registry.example.com/backend:1.0
```

## Things to avoid

- Placing confidential data in labels or annotations. Use a Secret instead.
- Relying on annotations in selectors. They are not supported there.
- Reusing a key with a different meaning in different teams.
- Storing very large documents in annotations. Link to external storage.

## Reviewing what is in use

List the distinct label keys on Pods in a namespace:

```shell
kubectl get pods -o json | jq -r '.items[].metadata.labels // {} | keys[]' | sort | uniq -c
```

Keys that appear only once are often typos of a key that is already in use.

## {{% heading "whatsnext" %}}

* Read about [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/)
* Read about [Annotations](/docs/concepts/overview/working-with-objects/annotations/)
