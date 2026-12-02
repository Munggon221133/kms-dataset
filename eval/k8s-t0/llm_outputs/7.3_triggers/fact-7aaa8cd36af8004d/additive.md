---
title: Operating Admission Control in a Cluster
content_type: concept
weight: 35
---

<!-- overview -->

Admission control is the last gate that a request passes before an object is persisted. This page gives operational guidance for running admission control in a cluster that you manage: how to apply the setting in common deployment styles, how to roll out a change safely, and how to diagnose requests that are rejected.

<!-- body -->

## Where the setting lives

Admission controllers are enabled using the `--enable-admission-plugins` flag of the API server. How you set that flag depends on how the control plane runs.

* **Static Pod manifests.** If the API server runs as a static Pod, edit the manifest file on each control plane node, under the kubelet's manifest directory. The kubelet notices the file change and restarts the API server container.
* **kubeadm.** Pass the value through the `apiServer.extraArgs` section of the cluster configuration, so that the setting is stored with the rest of the cluster definition and survives upgrades.
* **systemd services.** Add the flag to the unit's command line, reload the unit configuration, and restart the service.

For kubeadm, a configuration fragment looks like this:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
apiServer:
  extraArgs:
    enable-admission-plugins: NamespaceLifecycle,LimitRanger
```

## Applying the same setting everywhere

In a highly available control plane, all API server replicas must run with identical admission settings. If replicas differ, the same request can be accepted by one replica and rejected by another, which makes failures look random. After any change, compare the flag on every replica before you consider the rollout complete.

## Rolling out a change safely

Admission plugins can reject requests, so a mistake can block workloads. Follow a staged approach:

1. Try the plugin in a test cluster that resembles production.
2. Apply the change to one control plane node first and watch the API server logs and the error rate of write requests.
3. Continue with the remaining nodes one at a time.
4. Keep the previous flag value at hand so that you can revert quickly.

Because the API server restarts when its flags change, perform the work in a maintenance window if your clients are sensitive to brief API unavailability.

## Webhooks add a dependency

Mutating and validating admission webhooks call out to services. If a webhook is unavailable, the effect depends on its failure policy:

* With `Fail`, requests that match the webhook are rejected while the service is down.
* With `Ignore`, requests proceed without the check.

Use `Fail` only for checks that you cannot skip, and keep the webhook service highly available. Limit the webhook scope with namespace and object selectors, and always exclude the namespace that hosts the webhook itself, to avoid a deadlock in which the webhook cannot start because the webhook must approve its own Pods.

## Diagnosing rejected requests

When a request is rejected, the error message usually names the plugin or webhook that refused it. Use these steps:

* Read the full error from the client. The reason and the plugin name are part of the response.
* Run the request again with higher client verbosity to see the exchange with the API server.
* Check the API server logs for the same time window.
* Enable audit logging if you need a durable record of who sent which request.

A common source of confusion is the resource quota plugin, which rejects a request when a namespace has exhausted its quota. The message states which resource ran out.

## Documenting your configuration

Record which plugins are enabled in each cluster, and why. A short table in your cluster runbook, with the plugin name, the purpose and the owner, makes later reviews much easier. Review the table whenever you upgrade the control plane, because the default set of plugins can differ between releases.

## {{% heading "whatsnext" %}}

* Read about [admission controllers](/docs/reference/access-authn-authz/admission-controllers/)
* Read about [dynamic admission control](/docs/reference/access-authn-authz/extensible-admission-controllers/)
