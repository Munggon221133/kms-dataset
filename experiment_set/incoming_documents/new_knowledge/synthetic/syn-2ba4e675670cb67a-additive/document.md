---
title: Designing Metadata Keys for Labels and Annotations
content_type: concept
weight: 45
---

<!-- overview -->

Labels and annotations both attach metadata to objects, and both use keys with an
optional prefix and a name. This page covers how to design a set of keys that
stays readable as a cluster grows, how to validate keys before you apply them, and
which mistakes to avoid.

<!-- body -->

## Anatomy of a key

A key has up to two segments separated by a slash (`/`):

```
example.com/team-owner
```

The part before the slash is the prefix and is optional. The part after it is the
name and is required. The name segment is required and must be 63 characters or less,
beginning and ending with an alphanumeric character, with dashes, underscores,
dots and alphanumerics between.

When you plan a naming scheme, keep the whole key short enough to read in the
output of `kubectl get --show-labels`. Long keys make wide, hard-to-scan tables.

## Choosing a prefix

Keys without a prefix are presumed to be private to the user. Shared tooling,
controllers and third-party components should always use a prefix, so that two
tools never write the same key with different meanings.

Good prefixes are:

- a domain that your organization controls, such as `example.com`
- a sub-domain for a single product or team, such as `billing.example.com`

Avoid inventing a prefix that looks like a Kubernetes domain. The `kubernetes.io/`
and `k8s.io/` prefixes are reserved for the Kubernetes core components.

## Naming conventions that scale

Some conventions help when many teams share a cluster:

1. Use lowercase words separated by dashes, for example `release-channel`.
1. Describe what the key identifies, not who set it. `owner` is better than `set-by-script`.
1. Keep the meaning of a key stable. If the meaning must differ, introduce a second key.
1. Avoid encoding several facts in one key; use one key per fact so that selectors stay simple.
1. Write the allowed values down in your team's documentation.

## Validating keys before you apply them

A key that breaks the rules is rejected by the API server when you create or update the
object. In a deployment pipeline it is cheaper to catch the problem earlier.
A client-side check with a regular expression for the name segment looks like this:

```shell
echo "team-owner" | grep -E '^([A-Za-z0-9][-A-Za-z0-9_.]*)?[A-Za-z0-9]$'
```

This pattern checks the allowed characters and the first and last character. Check
the length separately, for example with `${#key}` in a shell script.

You can also run a server-side dry run, which exercises the same validation as a real
request without persisting anything:

```shell
kubectl label pod example-pod team-owner=platform --dry-run=server
```

## Values are separate from keys

Label values have their own rules and are limited to short strings made of
alphanumerics, dashes, underscores and dots. Annotation values have no such restriction
and can hold structured data, such as a JSON document. Because of this difference, a
common pattern is to put the identifying, selectable facts in labels and the
descriptive, free-form facts in annotations.

For example, a Deployment might carry:

```yaml
metadata:
  labels:
    example.com/tier: backend
  annotations:
    example.com/runbook: "https://wiki.example.com/runbooks/backend"
    example.com/change-note: "Raised memory request after load test"
```

## Avoiding common mistakes

- **Using annotations for selection.** You cannot select objects by annotation, so
  anything you need to query with a selector belongs in a label.
- **Storing secrets in either field.** Both are visible to anyone who can read the
  object. Use a Secret for confidential data.
- **Changing the meaning of a widely used key.** Selectors in Services, Deployments and
  monitoring rules may depend on it.
- **Large annotation payloads.** The total size of all annotations on an object is limited,
  so keep each value small and link to external storage for large content.

## Reviewing keys in a running cluster

To list the distinct label keys in use on Pods in a namespace, you can combine `kubectl`
with standard tools:

```shell
kubectl get pods -o json | jq -r '.items[].metadata.labels // {} | keys[]' | sort | uniq -c
```

Reviewing this list from time to time shows keys that were created by accident, such
as a typo of an existing key, and helps you retire keys that nothing uses.

## {{% heading "whatsnext" %}}

* Read about [Labels and Selectors](/docs/concepts/overview/working-with-objects/labels/)
* Read about [Annotations](/docs/concepts/overview/working-with-objects/annotations/)
