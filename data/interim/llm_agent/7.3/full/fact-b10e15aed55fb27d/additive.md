---
title: Rolling Out Configuration Changes Safely
content_type: concept
weight: 25
---

<!-- overview -->

Configuration data stored in ConfigMaps and Secrets often changes more
frequently than the container images that consume it. This page describes
patterns for rolling out configuration changes in a controlled way, and how
the `immutable` field fits into those patterns.

<!-- body -->

## Why configuration rollouts need care

A Pod that mounts a ConfigMap as a volume sees key changes after the kubelet
sync period plus cache propagation delay. Different Pods may therefore observe
a change at different moments, and a Pod that reads its configuration only at
startup may never observe it. If the change is faulty, every Pod that picks it
up is affected at once, which is hard to roll back.

## Version the object name

A common pattern is to treat each configuration revision as a separate object
and put the revision in the name:

```shell
kubectl create configmap app-config-v2 --from-file=./config/
```

The Deployment then refers to `app-config-v2` in its Pod template. To roll out
a change, you create a second object, edit the Pod template to point at it, and
let the Deployment perform an ordinary rolling update. Rolling back is an edit
of the Pod template back to the previous name, which uses the standard
Deployment rollback mechanics.

## Combine versioned names with immutable objects

Versioned names work well together with the `immutable` field. Because an
immutable ConfigMap or Secret cannot be modified, a revision that a Deployment
refers to can never change underneath running Pods. Set the field when you
create the object:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config-v2
data:
  log-level: "info"
immutable: true
```

Once `immutable` is set to `true`, you cannot set it back to `false`, and you
cannot change the `data` or `binaryData` fields. The only permitted way to
change the content is to delete the object and create it again with the same
name, or, preferably, to create an object with a different name.

{{< note >}}
Deleting and recreating an immutable object does not affect Pods that already
mounted the old one. Those Pods keep referring to the old content until they are
restarted, so recreate Pods after you recreate the object.
{{< /note >}}

## Derive the name from the content

Rather than numbering revisions by hand, you can derive the suffix from the
content. Many tools compute a hash of the data and append it to the object
name, then rewrite references to it in the Pod template. Two identical
configurations produce the same name, so no extra object is created, and any
difference produces a different name and therefore triggers a rolling update.

You can approximate this in a shell script:

```shell
HASH=$(cat config/* | sha256sum | cut -c1-8)
kubectl create configmap app-config-$HASH --from-file=./config/
```

## Clean up old revisions

Versioned objects accumulate. Because nothing in the cluster garbage-collects a
ConfigMap that is no longer referenced, you should remove old revisions
yourself. A practical approach is to keep the current revision and the most
recent earlier revision, so a Deployment rollback still finds its
configuration, and delete the rest.

Before deleting, check whether any Pod still refers to a revision:

```shell
kubectl get pods -o json | grep app-config-v1
```

You can also set an `ownerReference` on each revision that points to the
Deployment, so the revisions are removed when the Deployment is deleted.

## Choosing between mutable and immutable objects

Mutable ConfigMaps remain the better fit when you want running Pods to pick up
changes without a restart, for example for a feature flag file that an
application re-reads periodically. Immutable objects suit configuration that
must stay consistent for the lifetime of a Pod. Both approaches can be used in
one cluster, and you can choose per workload.

## {{% heading "whatsnext" %}}

* Read about [ConfigMaps](/docs/concepts/configuration/configmap/).
* Read about [Secrets](/docs/concepts/configuration/secret/).
* Learn about [Deployments](/docs/concepts/workloads/controllers/deployment/).
