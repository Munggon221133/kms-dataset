# 7.2 input chunk_07 (40 candidates, prompt fact_confirm_v1)

## Instructions

You are helping build a research dataset from the Kubernetes documentation (as of early 2021).

Below is a term or value that appears in several documentation pages, followed by every sentence
where it appears. Each sentence has an id, the page it comes from, and the text.

Decide which sentences state **the same specific fact**. A fact here is a concrete, checkable claim
about Kubernetes that could change in a future release and would then have to be updated in each
page that states it. Examples: a flag's default value, the version a feature became stable, a limit,
the name of a field that a component uses, which API group a resource belongs to.

Rules:
- Group only sentences that make the same claim about the same thing. Sentences that merely use the
  same word for different purposes do not count. For example, "1.20" can appear in unrelated facts.
- If the term is generic vocabulary (an everyday Kubernetes noun, an HTTP method, a placeholder,
  a shell command name) and the sentences do not share a specific claim, set
  `is_changeable_fact` to false.
- `fact_statement`: one sentence stating the fact, as the documentation states it at that time.
- `current_value`: the part of the fact that would change (a value, version, name, number, default),
  copied exactly as written in the sentences.
- If more than one distinct fact is present, pick the one stated by the most pages.

## Answer format

Write one JSON object per line (JSONL), one line per candidate, in this order, to the output file. Keys exactly: `candidate_id`, `is_changeable_fact` (bool), `same_fact_mention_ids` (list of ids like "m3"), `fact_statement`, `current_value`, `fact_type` (one of default_value, version, limit_or_number, name_or_identifier, api_group_or_version, behavior, other), `reason`.

## Candidates

### candidate_id: d821f015af9dd0e5

Term: `kubeadm upgrade`  
Kind: inline_code/command

Sentences:

[m1] (reference/setup-tools/kubeadm/_index.md) * [kubeadm config]() if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
[m2] (reference/setup-tools/kubeadm/implementation-details.md) This will ensure that kubeadm actions executed in future (e.g `kubeadm upgrade`) will be able to determine the actual/current cluster
[m3] (reference/setup-tools/kubeadm/kubeadm-config.md) `kubeadm join`, `kubeadm reset` and `kubeadm upgrade`.
[m4] (reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md) Phases for other `kubeadm upgrade` sub-commands such as `apply`, could be added in the
[m5] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade` is a user-friendly command that wraps complex upgrading logic
[m6] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) * [kubeadm config]() if you initialized your cluster using kubeadm v1.7.x or lower, to configure your cluster for `kubeadm upgrade`
[m7] (setup/production-environment/tools/kubeadm/self-hosting.md) This includes `kubeadm upgrade`.
[m8] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade` does not touch your workloads, only components internal to Kubernetes, but backups are always a best practice.
[m9] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade` also automatically renews the certificates that it manages on this node.
[m10] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) If `kubeadm upgrade` fails and does not roll back, for example because of an unexpected shutdown during execution, you can run `kubeadm upgrade` again.

### candidate_id: c7255c64bb0b1f04

Term: `kubeadm upgrade apply`  
Kind: inline_code/command

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md) Please note that `kubeadm upgrade apply` still has to
[m2] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
[m3] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) The commands `kubeadm upgrade apply` and `kubeadm upgrade plan` have a legacy `--config`
[m4] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
[m5] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) a config file with replacement configs to `kubeadm upgrade apply` via the `--config` command line flag.
[m6] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) Failing to do so will cause `kubeadm upgrade apply` to exit with an error and not perform an upgrade.
[m7] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade apply` does the following:

### candidate_id: 344107629c7ed196

Term: `kubeadm upgrade node`  
Kind: inline_code/command

Sentences:

[m1] (reference/setup-tools/kubeadm/kubeadm-upgrade-phase.md) In v1.15.0, kubeadm introduced preliminary support for `kubeadm upgrade node` phases.
[m2] (reference/setup-tools/kubeadm/kubeadm-upgrade.md) In Kubernetes v1.15.0 and later, `kubeadm upgrade apply` and `kubeadm upgrade node` will also
[m3] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.
[m4] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) where the default value for `--certificate-renewal` is `false` for the `kubeadm upgrade node`
[m5] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade node` does the following on additional control plane nodes:
[m6] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) `kubeadm upgrade node` does the following on worker nodes:

### candidate_id: a91314f0759f002a

Term: `kubeconfig`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/organize-cluster-access-kubeconfig.md) It does not mean that there is a file named `kubeconfig`.
[m2] (reference/access-authn-authz/authentication.md) When using `kubectl`, use your `id_token` with the `--token` flag or add it directly to your `kubeconfig`
[m3] (reference/access-authn-authz/bootstrap-tokens.md) The `kubeconfig` member of the ConfigMap is a config file with just the cluster
[m4] (reference/access-authn-authz/bootstrap-tokens.md) signature, the user should encode the `kubeconfig` payload according to JWS
[m5] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) - Another workaround is to overwrite the existing `kubeconfig` for the "admin" user:
[m6] (tasks/access-application-cluster/configure-access-multiple-clusters.md) It does not mean that there is a file named `kubeconfig`.

### candidate_id: f6bbbab6fa4e9744

Term: `kubectl apply -f`  
Kind: inline_code/command

Sentences:

[m1] (concepts/services-networking/connect-applications-service.md) This is equivalent to `kubectl apply -f` the following yaml:
[m2] (concepts/services-networking/ingress.md) If you create it using `kubectl apply -f` you should be able to view the state
[m3] (concepts/services-networking/ingress.md) When you create the Ingress with `kubectl apply -f`:
[m4] (tasks/configure-pod-container/translate-compose-kubernetes.md) If you need different kind of resources, use the `kompose convert` and `kubectl apply -f` commands instead.

### candidate_id: 785c58f4f1163b4c

Term: `kubectl autoscale`  
Kind: inline_code/command

Sentences:

[m1] (concepts/workloads/controllers/replicaset.md) Alternatively, you can use the `kubectl autoscale` command to accomplish the same
[m2] (setup/release/notes.md) - Kubectl: the `generator` flag of `kubectl autoscale` has been deprecated and has no effect, it will be removed in a feature release ([#92998](), [@SataQiu]()) [SIG CLI]
[m3] (setup/release/notes.md) - Kubectl: the `generator` flag of `kubectl autoscale` has been deprecated and has no effect, it will be removed in a feature release ([#92998](), [@SataQiu]()) [SIG CLI]
[m4] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) Instead of using `kubectl autoscale` command to create a HorizontalPodAutoscaler imperatively we
[m5] (tasks/run-application/horizontal-pod-autoscale.md) In addition, there is a special `kubectl autoscale` command for easy creation of a Horizontal Pod Autoscaler.
[m6] (tasks/run-application/horizontal-pod-autoscale.md) The detailed documentation of `kubectl autoscale` can be found [here]().

### candidate_id: d0fb5b28c3a0f9ac

Term: `kubectl cluster-info`  
Kind: inline_code/command

Sentences:

[m1] (tasks/access-application-cluster/access-cluster.md) with the `kubectl cluster-info` command:
[m2] (tasks/access-application-cluster/access-cluster.md) As mentioned above, you use the `kubectl cluster-info` command to retrieve the service's proxy URL.
[m3] (tasks/access-application-cluster/service-access-application-cluster.md) see the node address by running `kubectl cluster-info`.
[m4] (tasks/administer-cluster/access-cluster-services.md) with the `kubectl cluster-info` command:
[m5] (tasks/administer-cluster/access-cluster-services.md) As mentioned above, you use the `kubectl cluster-info` command to retrieve the service's proxy URL.

### candidate_id: 02355569783e76f0

Term: `kubectl create`  
Kind: inline_code/command

Sentences:

[m1] (concepts/policy/resource-quotas.md) Apply the YAML using `kubectl create`.
[m2] (concepts/policy/resource-quotas.md) Apply it with `kubectl create`.
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) The [kubectl]() command-line tool consumes the published schema to perform client-side validation (`kubectl create` and `kubectl apply`), schema explanation (`kubectl explain`) on custom resources.
[m4] (tasks/run-application/horizontal-pod-autoscale.md) We can create a new autoscaler using `kubectl create` command.
[m5] (tutorials/hello-minikube.md) Use the `kubectl create` command to create a Deployment that manages a Pod.

### candidate_id: dfa23358cd9638e2

Term: `kubectl create secret`  
Kind: inline_code/command

Sentences:

[m1] (concepts/configuration/secret.md) `kubectl create secret`.
[m2] (tasks/configmap-secret/managing-secret-using-kubectl.md) The `kubectl create secret` command packages these files into a Secret and creates
[m3] (tasks/inject-data-application/distribute-credentials-secure.md) same Secret using the `kubectl create secret` command.

### candidate_id: 77014d470e4b74d3

Term: `kubectl debug`  
Kind: inline_code/command

Sentences:

[m1] (concepts/workloads/pods/ephemeral-containers.md) You would normally use `kubectl debug` or another `kubectl`
[m2] (setup/release/notes.md) `kubectl alpha debug` graduates from alpha to beta in 1.20, becoming `kubectl debug`.
[m3] (setup/release/notes.md) `kubectl debug` provides support for common debugging workflows directly from kubectl.
[m4] (setup/release/notes.md) Note that as a new builtin command, `kubectl debug` takes priority over any `kubectl` plugin named “debug”.
[m5] (setup/release/notes.md) Update your scripts to use `kubectl debug` instead of `kubectl alpha debug`!
[m6] (setup/release/notes.md) - `kubectl alpha debug` has graduated to beta and is now `kubectl debug`.
[m7] (setup/release/notes.md) - `kubectl debug` gains support for changing container images when copying a pod for debugging, similar to how `kubectl set image` works.
[m8] (setup/release/notes.md) - Fix a panic in `kubectl debug` when a pod has multiple init or ephemeral containers.
[m9] (setup/release/notes.md) - `kubectl alpha debug` has graduated to beta and is now `kubectl debug`.
[m10] (setup/release/notes.md) - `kubectl debug` gains support for changing container images when copying a pod for debugging, similar to how `kubectl set image` works.
[m11] (tasks/debug-application-cluster/debug-running-pod.md) You can use the `kubectl debug` command to add ephemeral containers to a
[m12] (tasks/debug-application-cluster/debug-running-pod.md) You can instead add a debugging container using `kubectl debug`.
[m13] (tasks/debug-application-cluster/debug-running-pod.md) In these situations you can use `kubectl debug` to create a
[m14] (tasks/debug-application-cluster/debug-running-pod.md) * `kubectl debug` automatically generates a container name if you don't choose
[m15] (tasks/debug-application-cluster/debug-running-pod.md) * The `-i` flag causes `kubectl debug` to attach to the new container by
[m16] (tasks/debug-application-cluster/debug-running-pod.md) You can use `kubectl debug` to create a copy of this Pod with the command
[m17] (tasks/debug-application-cluster/debug-running-pod.md) specify its name using `--container` or `kubectl debug` will instead
[m18] (tasks/debug-application-cluster/debug-running-pod.md) * The `-i` flag causes `kubectl debug` to attach to the container by default.
[m19] (tasks/debug-application-cluster/debug-running-pod.md) Now use `kubectl debug` to make a copy and change its container image
[m20] (tasks/debug-application-cluster/debug-running-pod.md) an interactive shell on a node using `kubectl debug`, run:
[m21] (tasks/debug-application-cluster/debug-running-pod.md) * `kubectl debug` automatically generates the name of the new Pod based on

### candidate_id: b2a8d188bd57e9d7

Term: `kubectl delete`  
Kind: inline_code/command

Sentences:

[m1] (concepts/workloads/controllers/replicaset.md) To delete a ReplicaSet and all of its Pods, use [`kubectl delete`]().
[m2] (concepts/workloads/controllers/replicaset.md) You can delete a ReplicaSet without affecting any of its Pods using [`kubectl delete`]() with the `--cascade=false` option.
[m3] (concepts/workloads/controllers/replicationcontroller.md) Using kubectl, specify the `--cascade=false` option to [`kubectl delete`]().
[m4] (concepts/workloads/pods/pod-lifecycle.md) The `kubectl delete` command supports
[m5] (reference/kubectl/overview.md) `kubectl delete` - Delete resources either from a file, stdin, or specifying label selectors, names, resource selectors, or resources.
[m6] (tasks/debug-application-cluster/debug-running-pod.md) Use `kubectl delete` to remove the Pod when you're finished:
[m7] (tasks/manage-kubernetes-objects/declarative-config.md) As an alternative to `kubectl delete`, you can use `kubectl apply` to identify objects to be deleted after their
[m8] (tasks/manage-kubernetes-objects/imperative-command.md) You can use `kubectl delete` for both imperative commands and imperative object
[m9] (tasks/manage-kubernetes-objects/imperative-command.md) `kubectl delete` as an imperative command, pass the object to be deleted as
[m10] (tasks/run-application/delete-stateful-set.md) You can delete a StatefulSet in the same way you delete other resources in Kubernetes: use the `kubectl delete` command, and specify the StatefulSet either by file or by name.
[m11] (tasks/run-application/delete-stateful-set.md) By passing `--cascade=false` to `kubectl delete`, the Pods managed by the StatefulSet are left behind even after the StatefulSet object itself is deleted.
[m12] (tutorials/stateful-application/basic-stateful-set.md) [`kubectl delete`]() to delete all
[m13] (tutorials/stateful-application/basic-stateful-set.md) Use [`kubectl delete`]() to delete the
[m14] (tutorials/stateful-application/zookeeper.md) Use the [`kubectl delete`]() command to delete the

### candidate_id: 10fee609068f0aa9

Term: `kubectl describe`  
Kind: inline_code/command

Sentences:

[m1] (concepts/services-networking/network-policies.md) When in doubt, use `kubectl describe` to see how Kubernetes has interpreted the policy.
[m2] (concepts/workloads/controllers/replicationcontroller.md) `kubectl describe` output), and in a different form in `replication.yaml`.
[m3] (concepts/workloads/pods/ephemeral-containers.md) You can view the state of the newly created ephemeral container using `kubectl describe`:
[m4] (concepts/workloads/pods/pod-lifecycle.md) If you use `kubectl describe` to check on the Pod you're deleting, that Pod shows up as
[m5] (reference/kubectl/overview.md) `kubectl describe` - Display detailed state of one or more resources, including the uninitialized ones by default.
[m6] (reference/kubectl/overview.md) The `kubectl describe` command is more focused on describing the many
[m7] (tasks/configmap-secret/managing-secret-using-config-file.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m8] (tasks/configmap-secret/managing-secret-using-kubectl.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents
[m9] (tasks/configmap-secret/managing-secret-using-kustomize.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m10] (tasks/configure-pod-container/configure-pod-configmap.md) You can use [`kubectl describe`]() or
[m11] (tasks/debug-application-cluster/debug-running-pod.md) You can view the state of the newly created ephemeral container using `kubectl describe`:
[m12] (tasks/debug-application-cluster/logging-stackdriver.md) properly by running `kubectl describe` as follows:
[m13] (tasks/network/validate-dual-stack.md) Validate that the Service gets cluster IPs from the IPv4 and IPv6 address blocks using `kubectl describe`.

### candidate_id: be88f1723bccee63

Term: `kubectl describe node`  
Kind: inline_code/command

Sentences:

[m1] (reference/kubectl/overview.md) For example, the `kubectl describe node`
[m2] (tasks/administer-cluster/reserve-compute-resources.md) of `kubectl describe node` in the CLI.
[m3] (tasks/debug-application-cluster/debug-application-introspection.md) As with Pods, you can use `kubectl describe node` and `kubectl get node -o yaml` to retrieve detailed information about nodes.

### candidate_id: 01eca16f685fda90

Term: `kubectl drain`  
Kind: inline_code/command

Sentences:

[m1] (concepts/workloads/pods/disruptions.md) For example, the `kubectl drain` subcommand lets you mark a node as going out of
[m2] (concepts/workloads/pods/disruptions.md) When you run `kubectl drain`, the tool tries to evict all of the Pods on
[m3] (concepts/workloads/pods/disruptions.md) The cluster administrator first tries to drain `node-1` using the `kubectl drain` command.
[m4] (tasks/administer-cluster/safely-drain-node.md) You can use `kubectl drain` to safely evict all of your pods from a
[m5] (tasks/administer-cluster/safely-drain-node.md) By default `kubectl drain` ignores certain system pods on the node
[m6] (tasks/administer-cluster/safely-drain-node.md) When `kubectl drain` returns successfully, that indicates that all of
[m7] (tasks/administer-cluster/safely-drain-node.md) The `kubectl drain` command should only be issued to a single node at a
[m8] (tasks/administer-cluster/safely-drain-node.md) However, you can run multiple `kubectl drain` commands for
[m9] (tasks/administer-cluster/safely-drain-node.md) `kubectl drain` only evicts a pod from the StatefulSet if all three
[m10] (tutorials/stateful-application/zookeeper.md) Use [`kubectl drain`]() to cordon and
[m11] (tutorials/stateful-application/zookeeper.md) As there are four nodes in your cluster, `kubectl drain`, succeeds and the
[m12] (tutorials/stateful-application/zookeeper.md) This time `kubectl drain` succeeds.
[m13] (tutorials/stateful-application/zookeeper.md) You can use `kubectl drain` in conjunction with `PodDisruptionBudgets` to ensure that your services remain available during maintenance.

### candidate_id: 717aa6934d63e073

Term: `kubectl edit`  
Kind: inline_code/command

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) All subsequent calls to `kubectl apply`, and other commands that modify the configuration, such as `kubectl replace` and `kubectl edit`, will update the annotation, allowing subsequent calls to `kubectl apply` to detect and perform deletions using a three-way diff.
[m2] (concepts/cluster-administration/manage-deployment.md) Alternatively, you may also update resources with `kubectl edit`:
[m3] (concepts/workloads/pods/ephemeral-containers.md) possible to add an ephemeral container using `kubectl edit`.
[m4] (contribute/style/write-new-topic.md) `kubectl edit` command, you can provide a short example that includes only
[m5] (tasks/administer-cluster/reconfigure-kubelet.md) This document describes editing Nodes using `kubectl edit`.
[m6] (tasks/configure-pod-container/configure-service-account.md) You can instead use `kubectl edit`, or manually edit the YAML manifests as shown below:
[m7] (tasks/manage-daemon/rollback-daemon-set.md) previous revision through other commands, such as `kubectl edit` or `kubectl
[m8] (tasks/manage-daemon/update-daemon-set.md) use `kubectl edit` :
[m9] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) you could update the definition above using `kubectl edit` to look like this:
[m10] (tasks/run-application/scale-stateful-set.md) Otherwise, edit that field with `kubectl edit`:
[m11] (tutorials/stateful-application/cassandra.md) Use `kubectl edit` to modify the size of a Cassandra StatefulSet.

### candidate_id: e62fb114120771ec

Term: `kubectl exec`  
Kind: inline_code/command

Sentences:

[m1] (concepts/configuration/secret.md) Note if you `kubectl exec` into the Pod, you need to follow the symlink to find
[m2] (concepts/workloads/pods/ephemeral-containers.md) images using `kubectl exec` alone.
[m3] (concepts/workloads/pods/ephemeral-containers.md) containers using `kubectl attach`, `kubectl exec`, and `kubectl logs`, for
[m4] (reference/kubectl/overview.md) `kubectl exec` - Execute a command against a container in a pod.
[m5] (tasks/debug-application-cluster/debug-running-pod.md) `kubectl exec`:
[m6] (tasks/debug-application-cluster/debug-running-pod.md) arguments to `kubectl exec`, for example:
[m7] (tasks/debug-application-cluster/debug-running-pod.md) are useful for interactive troubleshooting when `kubectl exec` is insufficient
[m8] (tasks/debug-application-cluster/debug-running-pod.md) If you attempt to use `kubectl exec` to create a shell you will see an error
[m9] (tasks/debug-application-cluster/debug-running-pod.md) For example, you can't run `kubectl exec` to troubleshoot your
[m10] (tasks/debug-application-cluster/debug-service.md) perhaps you need to `kubectl exec` directly into your Pods and debug from
[m11] (tasks/debug-application-cluster/get-shell-running-container.md) This page shows how to use `kubectl exec` to get a shell to a
[m12] (tasks/debug-application-cluster/get-shell-running-container.md) specify a container in the `kubectl exec` command.
[m13] (tutorials/configuration/configure-redis-using-configmap.md) Use `kubectl exec` to enter the pod and run the `redis-cli` tool to verify that
[m14] (tutorials/stateful-application/basic-stateful-set.md) [`kubectl exec`]() to execute the
[m15] (tutorials/stateful-application/basic-stateful-set.md) Use `kubectl exec` and `kubectl run` to view the Pods' hostnames and in-cluster
[m16] (tutorials/stateful-application/zookeeper.md) Use [`kubectl exec`]() to get the hostnames
[m17] (tutorials/stateful-application/zookeeper.md) Use `kubectl exec` to view the contents of the `zoo.cfg` file in the `zk-0` Pod.

### candidate_id: 56ac616758c62e4d

Term: `kubectl expose`  
Kind: inline_code/command

Sentences:

[m1] (concepts/configuration/overview.md) - Use `kubectl create deployment` and `kubectl expose` to quickly create single-container Deployments and Services.
[m2] (concepts/services-networking/connect-applications-service.md) You can create a Service for your 2 nginx replicas with `kubectl expose`:
[m3] (tasks/access-application-cluster/create-external-load-balancer.md) You can alternatively create the service with the `kubectl expose` command and
[m4] (tasks/access-application-cluster/create-external-load-balancer.md) [`kubectl expose` reference]().
[m5] (tasks/access-application-cluster/service-access-application-cluster.md) As an alternative to using `kubectl expose`, you can use a
[m6] (tutorials/hello-minikube.md) Expose the Pod to the public internet using the `kubectl expose` command:
[m7] (tutorials/hello-minikube.md) `kubectl expose` to expose a different port, clients could not connect to that other port.

### candidate_id: 7db8df8e5fb21041

Term: `kubectl get`  
Kind: inline_code/command

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) Then we `grep` only the "service", and then print it with `kubectl get`.
[m2] (reference/kubectl/overview.md) `--server-print=false` flag to the `kubectl get` command.
[m3] (reference/kubectl/overview.md) `kubectl get` - List one or more resources.
[m4] (reference/kubectl/overview.md) The `kubectl get` command is usually used for retrieving one or more
[m5] (reference/using-api/api-concepts.md) `kubectl get` is a simple tabular representation of one or more instances of a particular resource type.
[m6] (tasks/configmap-secret/managing-secret-using-config-file.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m7] (tasks/configmap-secret/managing-secret-using-kubectl.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents
[m8] (tasks/configmap-secret/managing-secret-using-kustomize.md) The commands `kubectl get` and `kubectl describe` avoid showing the contents of a `Secret` by
[m9] (tasks/configure-pod-container/configure-pod-configmap.md) [`kubectl get`]() to retrieve information
[m10] (tasks/debug-application-cluster/debug-service.md) Service's IP (from `kubectl get` above).
[m11] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) columns are shown by the `kubectl get` command.
[m12] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) You can specify the category when using `kubectl get`:
[m13] (tasks/manage-kubernetes-objects/declarative-config.md) Print the live configuration using `kubectl get`:
[m14] (tasks/manage-kubernetes-objects/declarative-config.md) Print the live configuration using `kubectl get`:
[m15] (tasks/manage-kubernetes-objects/declarative-config.md) Print the live configuration using `kubectl get`:
[m16] (tasks/manage-kubernetes-objects/declarative-config.md) Print the live configuration using `kubectl get`:
[m17] (tasks/manage-kubernetes-objects/declarative-config.md) You can use `kubectl get` with `-o yaml` to view the configuration of a live object:
[m18] (tasks/manage-kubernetes-objects/declarative-config.md) Print the live configuration using `kubectl get`:
[m19] (tutorials/stateful-application/basic-stateful-set.md) [`kubectl get`]() to watch the creation
[m20] (tutorials/stateful-application/basic-stateful-set.md) `kubectl get` command in the first terminal.
[m21] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the `kubectl get` command in the first terminal, and wait
[m22] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the `kubectl get` command in the first terminal, and wait
[m23] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the `kubectl get` command running in the first terminal.
[m24] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the `kubectl get` command running in the first terminal,
[m25] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the `kubectl get` command that you executed in the first terminal.
[m26] (tutorials/stateful-application/basic-stateful-set.md) Examine the output of the terminal where the `kubectl get` command is running.
[m27] (tutorials/stateful-application/basic-stateful-set.md) You can watch `kubectl get` to see those Pods being deleted.
[m28] (tutorials/stateful-application/basic-stateful-set.md) Close the terminal where the `kubectl get` command is running and delete the `nginx`
[m29] (tutorials/stateful-application/zookeeper.md) Use [`kubectl get`]() to watch the

### candidate_id: 40e5f7a8df75e3ae

Term: `kubectl get pods`  
Kind: inline_code/command

Sentences:

[m1] (concepts/overview/working-with-objects/field-selectors.md) This makes the `kubectl` queries `kubectl get pods` and `kubectl get pods --field-selector ""` equivalent.
[m2] (concepts/workloads/controllers/job.md) To view completed Pods of a Job, use `kubectl get pods`.
[m3] (reference/kubectl/overview.md) If the name is omitted, details for all resources are displayed, for example `kubectl get pods`.
[m4] (setup/production-environment/windows/user-guide-windows-containers.md) * Two pods listed from the Linux master, use `kubectl get pods`
[m5] (tasks/administer-cluster/dns-debugging-resolution.md) Use the `kubectl get pods` command to verify that the DNS pod is running.
[m6] (tasks/debug-application-cluster/debug-application-introspection.md) Earlier we described how you can use `kubectl get pods` to retrieve simple status information about

### candidate_id: f3d1a47d23c6b28e

Term: `kubectl get pods --all-namespaces`  
Kind: inline_code/command

Sentences:

[m1] (reference/access-authn-authz/rbac.md) `kubectl get pods --all-namespaces`.
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) checking that the CoreDNS Pod is `Running` in the output of `kubectl get pods --all-namespaces`.
[m3] (tasks/access-application-cluster/list-all-running-container-images.md) - Fetch all Pods in all namespaces using `kubectl get pods --all-namespaces`

### candidate_id: ca7a82da9b90df66

Term: `kubectl label`  
Kind: inline_code/command

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) This can be done with `kubectl label`.
[m2] (concepts/configuration/overview.md) To interactively remove or add labels, use [`kubectl label`]().
[m3] (tasks/debug-application-cluster/logging-stackdriver.md) is not present, you can add it using the `kubectl label` command as follows:

### candidate_id: a6ef0a8e7b5f87b3

Term: `kubectl logs`  
Kind: inline_code/command

Sentences:

[m1] (concepts/cluster-administration/logging.md) To fetch the logs, use the `kubectl logs` command, as follows:
[m2] (concepts/cluster-administration/logging.md) You can use `kubectl logs` to retrieve logs from a previous instantiation of a container with `--previous` flag, in case the container has crashed.
[m3] (concepts/cluster-administration/logging.md) See the [`kubectl logs` documentation]() for more details.
[m4] (concepts/cluster-administration/logging.md) When you run [`kubectl logs`]() as in
[m5] (concepts/cluster-administration/logging.md) `kubectl logs`.
[m6] (concepts/cluster-administration/logging.md) `kubectl logs` will return an empty response.
[m7] (concepts/cluster-administration/logging.md) like `kubectl logs`.
[m8] (concepts/cluster-administration/logging.md) those logs using `kubectl logs` command, because they are not controlled
[m9] (concepts/workloads/pods/ephemeral-containers.md) containers using `kubectl attach`, `kubectl exec`, and `kubectl logs`, for
[m10] (reference/kubectl/overview.md) `kubectl logs` - Print the logs for a container in a pod.
[m11] (reference/setup-tools/kubeadm/implementation-details.md) - `--kubelet-preferred-address-types` to `InternalIP,ExternalIP,Hostname;` this makes `kubectl logs` and other API server-kubelet
[m12] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) In some situations `kubectl logs` and `kubectl run` commands may return with the following errors in an otherwise functional cluster:
[m13] (tasks/administer-cluster/dns-debugging-resolution.md) Use the `kubectl logs` command to see logs for the DNS containers.
[m14] (tasks/debug-application-cluster/debug-service.md) You might find `kubectl logs` to be useful for seeing what is happening, or
[m15] (tasks/debug-application-cluster/logging-stackdriver.md) you can use the `kubectl logs` command to view the output of this counter pod.
[m16] (tutorials/stateful-application/zookeeper.md) Use [`kubectl logs`]() to retrieve the last 20 log lines from one of the Pods.
[m17] (tutorials/stateful-application/zookeeper.md) You can view application logs written to standard out or standard error using `kubectl logs` and from the Kubernetes Dashboard.

### candidate_id: a813944298d14939

Term: `kubectl patch`  
Kind: inline_code/command

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) You can use `kubectl patch` to update API objects in place.
[m2] (concepts/workloads/pods/pod-lifecycle.md) The `kubectl patch` command does not support patching object status.
[m3] (setup/release/notes.md) - Very large patches may now be specified to `kubectl patch` with the `--patch-file` flag instead of including them directly on the command line.
[m4] (setup/release/notes.md) - Very large patches may now be specified to `kubectl patch` with the `--patch-file` flag instead of including them directly on the command line.
[m5] (tasks/administer-cluster/reconfigure-kubelet.md) There are other ways to modify a Node's spec, including `kubectl patch`, for
[m6] (tasks/administer-cluster/reconfigure-kubelet.md) This example uses `kubectl patch`:
[m7] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) This task shows how to use `kubectl patch` to update an API object in place.
[m8] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The `kubectl patch` command has a `type` parameter that you can set to one of these values:
[m9] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) The `kubectl patch` command takes YAML or JSON.
[m10] (tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md) In this exercise, you used `kubectl patch` to change the live configuration
[m11] (tasks/run-application/scale-stateful-set.md) Or use `kubectl patch`:
[m12] (tutorials/stateful-application/basic-stateful-set.md) [`kubectl patch`]() to scale a StatefulSet.
[m13] (tutorials/stateful-application/basic-stateful-set.md) In another terminal, use `kubectl patch` to scale the StatefulSet back down to
[m14] (tutorials/stateful-application/zookeeper.md) You can use `kubectl patch` to update the number of `cpus` allocated to the servers.

### candidate_id: 90a83eb7680f4292

Term: `kubectl port-forward`  
Kind: inline_code/command

Sentences:

[m1] (concepts/configuration/overview.md) If you only need access to the port for debugging purposes, you can use the [apiserver proxy]() or [`kubectl port-forward`]().
[m2] (setup/production-environment/windows/intro-windows-in-kubernetes.md) * `kubectl port-forward`
[m3] (setup/production-environment/windows/intro-windows-in-kubernetes.md) `kubectl port-forward` fails with "unable to do port forwarding: wincat not found"
[m4] (tasks/access-application-cluster/port-forward-access-application-cluster.md) This page shows how to use `kubectl port-forward` to connect to a Redis
[m5] (tasks/access-application-cluster/port-forward-access-application-cluster.md) `kubectl port-forward` allows using resource name, such as a pod name, to select a matching pod to port forward to.
[m6] (tasks/access-application-cluster/port-forward-access-application-cluster.md) `kubectl port-forward` does not return.
[m7] (tasks/access-application-cluster/port-forward-access-application-cluster.md) `kubectl port-forward` is implemented for TCP ports only.

### candidate_id: a27b043a75a28803

Term: `kubectl proxy`  
Kind: inline_code/command

Sentences:

[m1] (reference/access-authn-authz/authentication.md) There's no easy way to authenticate to the Kubernetes dashboard without using the `kubectl proxy` command or a reverse proxy that injects the `id_token`.
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) `kubectl proxy`:
[m3] (tasks/access-application-cluster/access-cluster.md) - Run `kubectl proxy` in a sidecar container in the pod, or as a background
[m4] (tasks/administer-cluster/access-cluster-api.md) If you would like to query the API without an official client library, you can run `kubectl proxy`
[m5] (tasks/administer-cluster/access-cluster-api.md) This way, `kubectl proxy` will authenticate
[m6] (tasks/administer-cluster/reconfigure-kubelet.md) `configz` endpoint, through `kubectl proxy`.

### candidate_id: 441b3c1c012e549e

Term: `kubectl run`  
Kind: inline_code/command

Sentences:

[m1] (contribute/style/style-guide.md) The `kubectl run` command creates a `Pod`.
[m2] (reference/kubectl/conventions.md) For `kubectl run` to satisfy infrastructure as code:
[m3] (reference/kubectl/conventions.md) * Switch to configuration files checked into source control for features that are needed, but not expressible via `kubectl run` flags.
[m4] (reference/kubectl/conventions.md) All `kubectl run` generators are deprecated.
[m5] (reference/kubectl/docker-cli-to-kubectl.md) To run things in the foreground, use [`kubectl run`]() to create pod:
[m6] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) In some situations `kubectl logs` and `kubectl run` commands may return with the following errors in an otherwise functional cluster:
[m7] (tasks/debug-application-cluster/debug-running-pod.md) here because `kubectl run` does not enable [process namespace sharing]() in the pod it
[m8] (tasks/debug-application-cluster/debug-running-pod.md) this scenario using `kubectl run`:
[m9] (tasks/debug-application-cluster/debug-running-pod.md) To simulate a crashing application, use `kubectl run` to create a container
[m10] (tasks/debug-application-cluster/debug-running-pod.md) As an example, create a Pod using `kubectl run`:
[m11] (tasks/debug-application-cluster/debug-service.md) the `kubectl run` command could have been also used to create a Deployment.
[m12] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) (since each pod requests 200 milli-cores by `kubectl run`), this means average CPU usage of 100 milli-cores).
[m13] (tutorials/stateful-application/basic-stateful-set.md) Use [`kubectl run`]() to execute
[m14] (tutorials/stateful-application/basic-stateful-set.md) Use `kubectl exec` and `kubectl run` to view the Pods' hostnames and in-cluster

### candidate_id: 120a605c5d4be4cc

Term: `kubectl scale`  
Kind: inline_code/command

Sentences:

[m1] (reference/using-api/server-side-apply.md) For example, if you used `kubectl scale` to update the replicas field after
[m2] (tasks/debug-application-cluster/debug-application-introspection.md) To correct this situation, you can use `kubectl scale` to update your Deployment to specify four or fewer replicas.
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) A custom resource can be scaled using the `kubectl scale` command.
[m4] (tasks/manage-kubernetes-objects/declarative-config.md) Directly update the `replicas` field in the live configuration by using `kubectl scale`.
[m5] (tasks/manage-kubernetes-objects/declarative-config.md) * The `replicas` field retains the value of 2 set by `kubectl scale`.
[m6] (tasks/manage-kubernetes-objects/declarative-config.md) for example, use `kubectl scale`.
[m7] (tutorials/stateful-application/basic-stateful-set.md) [`kubectl scale`]() or
[m8] (tutorials/stateful-application/basic-stateful-set.md) In another terminal window, use `kubectl scale` to scale the number of replicas

### candidate_id: 486ea94a04a59942

Term: `kubectl set image`  
Kind: inline_code/command

Sentences:

[m1] (setup/release/notes.md) - `kubectl debug` gains support for changing container images when copying a pod for debugging, similar to how `kubectl set image` works.
[m2] (setup/release/notes.md) - `kubectl debug` gains support for changing container images when copying a pod for debugging, similar to how `kubectl set image` works.
[m3] (tasks/debug-application-cluster/debug-running-pod.md) `kubectl set image`.
[m4] (tasks/manage-daemon/update-daemon-set.md) `.spec.template.spec.containers[*].image`, use `kubectl set image`:

### candidate_id: 307d4627574ebd14

Term: `kubectl top`  
Kind: inline_code/command

Sentences:

[m1] (tasks/configure-pod-container/assign-cpu-resource.md) Use `kubectl top` to fetch the metrics for the pod:
[m2] (tasks/configure-pod-container/assign-memory-resource.md) Run `kubectl top` to fetch the metrics for the pod:
[m3] (tasks/debug-application-cluster/resource-metrics-pipeline.md) by the user with the `kubectl top` command, or by a controller in the cluster, for example
[m4] (tasks/debug-application-cluster/resource-usage-monitoring.md) controller, as well as the `kubectl top` utility.

### candidate_id: 1d7a8fba378f8534

Term: `kubectl version`  
Kind: inline_code/command

Sentences:

[m1] (reference/access-authn-authz/abac.md) * `/version` for retrieving the server version via `kubectl version`.
[m2] (tasks/debug-application-cluster/troubleshooting.md) * Kubernetes version: `kubectl version`
[m3] (tasks/extend-kubectl/kubectl-plugins.md) For example, creating a plugin `kubectl-version` will cause that plugin to never be executed, as the existing `kubectl version` command will always take precedence over it.
[m4] (tasks/run-application/scale-stateful-set.md) To check your version of Kubernetes, run `kubectl version`.

### candidate_id: 4dd4ab404870a78e

Term: `kubelet`  
Kind: inline_code/command

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) The `kubelet` will
[m2] (concepts/scheduling-eviction/eviction-policy.md) In those cases, the `kubelet` can reclaim
[m3] (concepts/scheduling-eviction/eviction-policy.md) When the `kubelet` fails
[m4] (contribute/style/style-guide.md) | The `kubelet` preserves node stability.
[m5] (reference/access-authn-authz/authentication.md) `k8s.io/client-go` and tools using it such as `kubectl` and `kubelet` are able to execute an
[m6] (reference/setup-tools/kubeadm/kubeadm-init.md) The `kubeadm` package ships with a configuration file for running the `kubelet` by `systemd`.
[m7] (setup/production-environment/tools/kubeadm/high-availability.md) - `kubeadm` and `kubelet` installed on all machines.
[m8] (setup/production-environment/tools/kubeadm/install-kubeadm.md) * `kubelet`: the component that runs on all of the machines in your cluster
[m9] (setup/production-environment/tools/kubeadm/install-kubeadm.md) kubeadm **will not** install or manage `kubelet` or `kubectl` for you, so you will
[m10] (setup/production-environment/tools/kubeadm/install-kubeadm.md) Install `kubeadm`, `kubelet`, `kubectl` and add a `kubelet` systemd service:
[m11] (setup/production-environment/tools/kubeadm/install-kubeadm.md) Enable and start `kubelet`:
[m12] (setup/production-environment/tools/kubeadm/kubelet-integration.md) | `kubelet` | Installs the kubelet binary in `/usr/bin` and CNI binaries in `/opt/cni/bin`.
[m13] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) - DigitalOcean assigns a public IP to `eth0` as well as a private one to be used internally as anchor for their floating IP feature, yet `kubelet` will pick the latter as the node's `InternalIP` instead of the public one.
[m14] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) The workaround is to tell `kubelet` which IP to use using `--node-ip`.
[m15] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) Then restart `kubelet`:
[m16] (setup/release/version-skew-policy.md) `kubelet` must not be newer than `kube-apiserver`, and may be up to two minor versions older.
[m17] (setup/release/version-skew-policy.md) * `kubelet` is supported at ** **, ** **, and ** **
[m18] (setup/release/version-skew-policy.md) If version skew exists between `kube-apiserver` instances in an HA cluster, this narrows the allowed `kubelet` versions.
[m19] (setup/release/version-skew-policy.md) * `kubelet` is supported at ** **, and ** ** (** ** is not supported because that would be newer than the `kube-apiserver` instance at version ** **)
[m20] (setup/release/version-skew-policy.md) * `kubelet` instances on all nodes are at version ** ** or ** ** (this ensures they are not newer than the existing API server version, and are within 2 minor versions of the new API server version)
[m21] (setup/release/version-skew-policy.md) * The `kube-apiserver` instances the `kubelet` communicates with are at ** **
[m22] (setup/release/version-skew-policy.md) Optionally upgrade `kubelet` instances to ** ** (or they can be left at ** ** or ** **)
[m23] (setup/release/version-skew-policy.md) Running a cluster with `kubelet` instances that are persistently two minor versions behind `kube-apiserver` is not recommended:
[m24] (setup/release/version-skew-policy.md) * it increases the likelihood of running `kubelet` versions older than the three maintained minor releases
[m25] (setup/release/version-skew-policy.md) * `kube-proxy` must be the same minor version as `kubelet` on the node.
[m26] (setup/release/version-skew-policy.md) * `kubelet` version must be at the same minor version as ** **.
[m27] (tasks/administer-cluster/out-of-resource.md) This page explains how to configure out of resource handling with `kubelet`.
[m28] (tasks/administer-cluster/out-of-resource.md) The `kubelet` needs to preserve node stability when available compute resources
[m29] (tasks/administer-cluster/out-of-resource.md) The `kubelet` supports eviction decisions based on the signals described in the following
[m30] (tasks/administer-cluster/out-of-resource.md) the `kubelet` summary API.
[m31] (tasks/administer-cluster/out-of-resource.md) reproduces the same set of steps that the `kubelet` performs to calculate
[m32] (tasks/administer-cluster/out-of-resource.md) The `kubelet` excludes inactive_file (i.e.
[m33] (tasks/administer-cluster/out-of-resource.md) `kubelet` supports only two filesystem partitions.
[m34] (tasks/administer-cluster/out-of-resource.md) `kubelet` auto-discovers these filesystems using
[m35] (tasks/administer-cluster/out-of-resource.md) `kubelet` does not care about any other filesystems.
[m36] (tasks/administer-cluster/out-of-resource.md) In future releases, the `kubelet` will deprecate the existing [garbage
[m37] (tasks/administer-cluster/out-of-resource.md) The `kubelet` supports the ability to specify eviction thresholds that trigger the `kubelet` to reclaim resources.
[m38] (tasks/administer-cluster/out-of-resource.md) No action is taken by the `kubelet`
[m39] (tasks/administer-cluster/out-of-resource.md) If no grace period is provided, the `kubelet`
[m40] (tasks/administer-cluster/out-of-resource.md) If specified, the `kubelet` uses the lesser value among
[m41] (tasks/administer-cluster/out-of-resource.md) If not specified, the `kubelet` kills Pods immediately with no graceful
[m42] (tasks/administer-cluster/out-of-resource.md) A hard eviction threshold has no grace period, and if observed, the `kubelet`
[m43] (tasks/administer-cluster/out-of-resource.md) hard eviction threshold is met, the `kubelet` kills the Pod immediately
[m44] (tasks/administer-cluster/out-of-resource.md) The `kubelet` has the following default hard eviction threshold:
[m45] (tasks/administer-cluster/out-of-resource.md) The `kubelet` evaluates eviction thresholds per its configured housekeeping interval.
[m46] (tasks/administer-cluster/out-of-resource.md) The `kubelet` maps one or more eviction signals to a corresponding node condition.
[m47] (tasks/administer-cluster/out-of-resource.md) independent of its associated grace period, the `kubelet` reports a condition that
[m48] (tasks/administer-cluster/out-of-resource.md) The `kubelet` continues to report node status updates at the frequency specified by
[m49] (tasks/administer-cluster/out-of-resource.md) long the `kubelet` must wait before transitioning out of a pressure condition.
[m50] (tasks/administer-cluster/out-of-resource.md) * `eviction-pressure-transition-period` is the duration for which the `kubelet` has to wait before transitioning out of an eviction pressure condition.
[m51] (tasks/administer-cluster/out-of-resource.md) The `kubelet` would ensure that it has not observed an eviction threshold being met
[m52] (tasks/administer-cluster/out-of-resource.md) the `kubelet` initiates the process of reclaiming the pressured resource
[m53] (tasks/administer-cluster/out-of-resource.md) The `kubelet` attempts to reclaim node level resources prior to evicting end-user Pods.
[m54] (tasks/administer-cluster/out-of-resource.md) disk pressure is observed, the `kubelet` reclaims node level resources differently if the
[m55] (tasks/administer-cluster/out-of-resource.md) If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting the dead Pods and their containers.
[m56] (tasks/administer-cluster/out-of-resource.md) If `imagefs` filesystem has met eviction thresholds, `kubelet` frees up disk space by deleting all unused images.
[m57] (tasks/administer-cluster/out-of-resource.md) If `nodefs` filesystem has met eviction thresholds, `kubelet` frees up disk space in the following order:
[m58] (tasks/administer-cluster/out-of-resource.md) If the `kubelet` is unable to reclaim sufficient resource on the node, `kubelet` begins evicting Pods.
[m59] (tasks/administer-cluster/out-of-resource.md) The `kubelet` ranks Pods for eviction first by whether or not their usage of the starved resource exceeds requests,
[m60] (tasks/administer-cluster/out-of-resource.md) As a result, `kubelet` ranks and evicts Pods in the following order:
[m61] (tasks/administer-cluster/out-of-resource.md) If a system daemon (such as `kubelet`, `docker`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to prese…
[m62] (tasks/administer-cluster/out-of-resource.md) If necessary, `kubelet` evicts Pods one at a time to reclaim disk when `DiskPressure`
[m63] (tasks/administer-cluster/out-of-resource.md) If the `kubelet` is responding to `inode` starvation, it reclaims
[m64] (tasks/administer-cluster/out-of-resource.md) If the `kubelet`
[m65] (tasks/administer-cluster/out-of-resource.md) If `nodefs` is triggering evictions, `kubelet` sorts Pods based on the usage on `nodefs`
[m66] (tasks/administer-cluster/out-of-resource.md) If `imagefs` is triggering evictions, `kubelet` sorts Pods based on the writable layer usage of all its containers.
[m67] (tasks/administer-cluster/out-of-resource.md) If `nodefs` is triggering evictions, `kubelet` sorts Pods based on their total disk usage
[m68] (tasks/administer-cluster/out-of-resource.md) `kubelet` hitting eviction thresholds in repeated successions.
[m69] (tasks/administer-cluster/out-of-resource.md) To mitigate these issues, `kubelet` can have a per-resource `minimum-reclaim`.
[m70] (tasks/administer-cluster/out-of-resource.md) Whenever `kubelet` observes
[m71] (tasks/administer-cluster/out-of-resource.md) resource pressure, `kubelet` attempts to reclaim at least `minimum-reclaim` amount of resource below
[m72] (tasks/administer-cluster/out-of-resource.md) If an eviction threshold is triggered for `memory.available`, the `kubelet` works to ensure
[m73] (tasks/administer-cluster/out-of-resource.md) For `nodefs.available`, the `kubelet` works
[m74] (tasks/administer-cluster/out-of-resource.md) If the node experiences a system OOM (out of memory) event prior to the `kubelet` being able to reclaim memory,
[m75] (tasks/administer-cluster/out-of-resource.md) The `kubelet` sets a `oom_score_adj` value for each container based on the quality of service for the Pod.
[m76] (tasks/administer-cluster/out-of-resource.md) If the `kubelet` is unable to reclaim memory prior to a node experiencing system OOM, the `oom_killer` calculates
[m77] (tasks/administer-cluster/out-of-resource.md) Unlike Pod eviction, if a Pod container is OOM killed, it may be restarted by the `kubelet` based on its `RestartPolicy`.
[m78] (tasks/administer-cluster/out-of-resource.md) * Operator wants to reserve 10% of memory capacity for system daemons (kernel, `kubelet`, etc.)
[m79] (tasks/administer-cluster/out-of-resource.md) To facilitate this scenario, the `kubelet` would be launched as follows:
[m80] (tasks/administer-cluster/out-of-resource.md) `kubelet` has been freeing up disk space on demand to keep the node stable.
[m81] (tasks/administer-cluster/out-of-resource.md) As disk based eviction matures, the following `kubelet` flags are marked for deprecation
[m82] (tasks/administer-cluster/out-of-resource.md) The `kubelet` currently polls `cAdvisor` to collect memory usage stats at a regular interval.
[m83] (tasks/administer-cluster/out-of-resource.md) increases within that window rapidly, the `kubelet` may not observe `MemoryPressure` fast enough, and the `OOMKiller`
[m84] (tasks/administer-cluster/reserve-compute-resources.md) The `kubelet` exposes a feature named `Node Allocatable` that helps to reserve
[m85] (tasks/administer-cluster/reserve-compute-resources.md) Resources can be reserved for two categories of system daemons in the `kubelet`.
[m86] (tasks/administer-cluster/reserve-compute-resources.md) When enabled, the `kubelet` will parent all end-user pods
[m87] (tasks/administer-cluster/reserve-compute-resources.md) under a cgroup hierarchy managed by the `kubelet`.
[m88] (tasks/administer-cluster/reserve-compute-resources.md) The `kubelet` supports manipulation of the cgroup hierarchy on
[m89] (tasks/administer-cluster/reserve-compute-resources.md) cgroup driver provided by the `docker` runtime, the `kubelet` must
[m90] (tasks/administer-cluster/reserve-compute-resources.md) daemons like the `kubelet`, `container runtime`, `node problem detector`, etc.
[m91] (tasks/administer-cluster/reserve-compute-resources.md) `--eviction-hard` flag, the `kubelet` attempts to `evict` pods whenever memory
[m92] (tasks/administer-cluster/reserve-compute-resources.md) `kubelet` enforce `Allocatable` across pods by default.
[m93] (tasks/administer-cluster/reserve-compute-resources.md) Optionally, `kubelet` can be made to enforce `kube-reserved` and
[m94] (tasks/administer-cluster/reserve-compute-resources.md) For example, `kubelet` should
[m95] (tasks/administer-cluster/reserve-compute-resources.md) exceed their reservation, `kubelet` evicts pods whenever the overall node memory
[m96] (tasks/administer-cluster/running-cloud-controller.md) * `kubelet` must run with `--cloud-provider=external`.
[m97] (tasks/debug-application-cluster/debug-service.md) passed into `kubelet` with the `--cluster-dns` flag.
[m98] (tasks/debug-application-cluster/debug-service.md) The cluster suffix is passed into `kubelet` with the
[m99] (tasks/tls/certificate-rotation.md) The `kubelet` process accepts an argument `--rotate-certificates` that controls

### candidate_id: 219ddedb1701f3e0

Term: `kubelet.conf`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `kubelet.conf` (`bootstrap-kubelet.conf` during TLS bootstrap)
[m2] (reference/setup-tools/kubeadm/implementation-details.md) The request is then automatically approved and the operation completes saving `ca.crt` file and `kubelet.conf` file to be used
[m3] (setup/best-practices/certificates.md) The value of `<nodeName>` for `kubelet.conf` **must** match precisely the value of the node name provided by the kubelet as it registers with the apiserver.
[m4] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) `kubelet.conf` is not included in the list above because kubeadm configures kubelet for automatic certificate renewal.
[m5] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) [bug]() where you manually have to modify the contents of `kubelet.conf`.
[m6] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) After `kubeadm init` finishes, you should update `kubelet.conf` to point to the

### candidate_id: 8b89806749e9b1c5

Term: `kubernetes`  
Kind: inline_code/other

Sentences:

[m1] (concepts/architecture/control-plane-node-communication.md) The `kubernetes` service (in all namespaces) is configured with a virtual IP address that is redirected (via kube-proxy) to the HTTPS endpoint on the apiserver.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`
[m3] (setup/best-practices/certificates.md) the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
[m4] (tasks/administer-cluster/access-cluster-api.md) `kubernetes` in the `default` namespace.

### candidate_id: 8863c5285ab11244

Term: `kubernetes.default.svc`  
Kind: inline_code/dotted_name

Sentences:

[m1] (reference/access-authn-authz/certificate-signing-requests.md) guaranteed to verify a connection to the API server using the default service (`kubernetes.default.svc`).
[m2] (reference/setup-tools/kubeadm/implementation-details.md) `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`
[m3] (setup/best-practices/certificates.md) the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
[m4] (tasks/access-application-cluster/access-cluster.md) the `kubernetes.default.svc` DNS name, which resolves to a Service IP which in turn
[m5] (tasks/administer-cluster/access-cluster-api.md) `kubernetes.default.svc` hostname to query the API server.

### candidate_id: dd1f5e10f9f6be39

Term: `kubernetes.io/`  
Kind: inline_code/other

Sentences:

[m1] (concepts/overview/working-with-objects/annotations.md) The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
[m2] (concepts/overview/working-with-objects/labels.md) The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.
[m3] (reference/access-authn-authz/admission-controllers.md) and enforces kubelet modification of labels under the `kubernetes.io/` or `k8s.io/` prefixes as follows:

### candidate_id: f8dbadd3ef82eede

Term: `kubernetes.io/hostname`  
Kind: inline_code/path

Sentences:

[m1] (concepts/scheduling-eviction/assign-pod-node.md) For example, the value of `kubernetes.io/hostname` may be the same as the Node name in some environments
[m2] (concepts/scheduling-eviction/assign-pod-node.md) For `requiredDuringSchedulingIgnoredDuringExecution` pod anti-affinity, the admission controller `LimitPodHardAntiAffinityTopology` was introduced to limit `topologyKey` to `kubernetes.io/hostname`.
[m3] (concepts/services-networking/endpoint-slices.md) `kubernetes.io/hostname` in topology.
[m4] (concepts/services-networking/endpoint-slices.md) * `kubernetes.io/hostname` - The name of the Node this endpoint is on.
[m5] (concepts/services-networking/service-topology.md) * Valid topology keys are currently limited to `kubernetes.io/hostname`,
[m6] (concepts/workloads/pods/pod-topology-spread-constraints.md) If your nodes are not expected to have **both** `kubernetes.io/hostname` and
[m7] (reference/access-authn-authz/admission-controllers.md) `kubernetes.io/hostname` in `requiredDuringSchedulingRequiredDuringExecution`.
[m8] (reference/access-authn-authz/admission-controllers.md) * `kubernetes.io/hostname`
[m9] (tutorials/stateful-application/zookeeper.md) `kubernetes.io/hostname` indicates that the domain is an individual node.

### candidate_id: fe139a476a80b1b6

Term: `kubernetes/kubernetes`  
Kind: inline_code/path

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) This page shows how to contribute to the upstream `kubernetes/kubernetes` project.
[m2] (contribute/generate-ref-docs/contribute-upstream.md) in the `kubernetes/kubernetes` repository.
[m3] (contribute/generate-ref-docs/contribute-upstream.md) `kubernetes/kubernetes` repository.
[m4] (contribute/generate-ref-docs/quickstart.md) under `/tmp` on your machine and clones the required repositories: `kubernetes/kubernetes` and
[m5] (contribute/review/for-approvers.md) relevant, the repository to file an issue for bugs with features (`kubernetes/kubernetes`

### candidate_id: cae3fc391275cd37

Term: `kubernetes/website`  
Kind: inline_code/path

Sentences:

[m1] (contribute/_index.md) [`kubernetes/website` GitHub repository]().
[m2] (contribute/_index.md) - Check [`kubernetes/website` issues list]()
[m3] (contribute/generate-ref-docs/kubectl.md) Create a pull request to the `kubernetes/website` repository.
[m4] (contribute/generate-ref-docs/quickstart.md) Make sure your `website` fork is up-to-date with the `kubernetes/website` master and clone
[m5] (contribute/generate-ref-docs/quickstart.md) where to copy this file in the cloned `kubernetes/website` repository.
[m6] (contribute/generate-ref-docs/quickstart.md) Create a pull request to the `kubernetes/website` repository.
[m7] (contribute/localization.md) Next, [open a pull request]() (PR) to add a localization to the `kubernetes/website` repository.
[m8] (contribute/new-content/new-features.md) `kubernetes/website` repository, and someone on the SIG Docs team provides
[m9] (contribute/new-content/new-features.md) `dev- ` branch in the `kubernetes/website` repository, with a small
[m10] (contribute/new-content/open-a-pr.md) Navigate to the [`kubernetes/website`]() repository.
[m11] (contribute/new-content/open-a-pr.md) Set the `kubernetes/website` repository as the `upstream` remote:
[m12] (contribute/new-content/open-a-pr.md) Fetch commits from your fork's `origin/master` and `kubernetes/website`'s `upstream/master`:
[m13] (contribute/new-content/open-a-pr.md) In a web browser, go to the [`kubernetes/website`]() repository.
[m14] (contribute/new-content/open-a-pr.md) Fetch changes from `kubernetes/website`'s `upstream/master` and rebase your branch:
[m15] (contribute/new-content/overview.md) The [doc contributors tools]() directory in the `kubernetes/website` repository contains tools to help your contribution journey go more smoothly.
[m16] (contribute/participate/_index.md) files in the top level of the `kubernetes/website` GitHub repository to control
[m17] (contribute/participate/roles-and-responsibilities.md) [`kubernetes/website`]()
[m18] (contribute/participate/roles-and-responsibilities.md) `kubernetes/website`.
[m19] (contribute/participate/roles-and-responsibilities.md) in the `kubernetes/website` repository.
[m20] (contribute/participate/roles-and-responsibilities.md) file in the `kubernetes/website` repository.

### candidate_id: 697198236554e79e

Term: `kustomization.yaml`  
Kind: inline_code/dotted_name

Sentences:

[m1] (concepts/configuration/secret.md) You can also create a `kustomization.yaml` with a `secretGenerator` field containing ssh keys.
[m2] (concepts/configuration/secret.md) You can create a `kustomization.yaml` with a `secretGenerator` field or run
[m3] (tasks/configmap-secret/managing-secret-using-kustomize.md) Kustomize generators should be specified in a `kustomization.yaml` file inside
[m4] (tasks/configmap-secret/managing-secret-using-kustomize.md) `kustomization.yaml` file that references other existing files.
[m5] (tasks/configmap-secret/managing-secret-using-kustomize.md) You can also define the `secretGenerator` in the `kustomization.yaml`
[m6] (tasks/configmap-secret/managing-secret-using-kustomize.md) For example, the following `kustomization.yaml` file contains two literals
[m7] (tasks/configmap-secret/managing-secret-using-kustomize.md) Apply the directory containing the `kustomization.yaml` to create the Secret.
[m8] (tasks/configure-pod-container/configure-pod-configmap.md) You can use either `kubectl create configmap` or a ConfigMap generator in `kustomization.yaml` to create a ConfigMap.
[m9] (tasks/configure-pod-container/configure-pod-configmap.md) Note that `kubectl` starts to support `kustomization.yaml` since 1.14.
[m10] (tasks/configure-pod-container/configure-pod-configmap.md) `kubectl` supports `kustomization.yaml` since 1.14.
[m11] (tasks/configure-pod-container/configure-pod-configmap.md) should be specified in a `kustomization.yaml` inside a directory.
[m12] (tasks/configure-pod-container/configure-pod-configmap.md) you can specify the ConfigMap generator in `kustomization.yaml` as
[m13] (tasks/manage-kubernetes-objects/kustomization.md) The `resources` field, in the `kustomization.yaml` file, defines the list of resources to include in a configuration.
[m14] (tasks/manage-kubernetes-objects/kustomization.md) specified in `kustomization.yaml`.
[m15] (tasks/manage-kubernetes-objects/kustomization.md) For example, you can change the image used inside containers by specifying the new image in `images` field in `kustomization.yaml`.
[m16] (tasks/manage-kubernetes-objects/kustomization.md) Since the Service name may change as `namePrefix` or `nameSuffix` is added in the `kustomization.yaml` file.
[m17] (tasks/manage-kubernetes-objects/kustomization.md) A **base** is a directory with a `kustomization.yaml`, which contains a
[m18] (tasks/manage-kubernetes-objects/kustomization.md) as long as a `kustomization.yaml` is present inside.
[m19] (tasks/manage-kubernetes-objects/kustomization.md) An **overlay** is a directory with a `kustomization.yaml` that refers to other
[m20] (tasks/manage-kubernetes-objects/kustomization.md) Use `--kustomize` or `-k` in `kubectl` commands to recognize Resources managed by `kustomization.yaml`.
[m21] (tasks/manage-kubernetes-objects/kustomization.md) Given the following `kustomization.yaml`,
[m22] (tutorials/configuration/configure-redis-using-configmap.md) * Create a `kustomization.yaml` file containing:
[m23] (tutorials/configuration/configure-redis-using-configmap.md) First create a `kustomization.yaml` containing a ConfigMap from the `redis-config` file:
[m24] (tutorials/configuration/configure-redis-using-configmap.md) Add the pod resource config to the `kustomization.yaml`:
[m25] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) * Create a `kustomization.yaml` with
[m26] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) You can create a Secret by generators in `kustomization.yaml`.
[m27] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) Add a Secret generator in `kustomization.yaml` from the following command.
[m28] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) Add them to `kustomization.yaml` file.
[m29] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) The `kustomization.yaml` contains all the resources for deploying a WordPress site and a

### candidate_id: a8270dfb18ca0f91

Term: `labels`  
Kind: inline_code/other

Sentences:

[m1] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) other than `labels` and `annotations`.
[m2] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) `metadata.labels` field should be stored in a file named `labels`.
[m3] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) The output shows the contents of the `labels` file and the `annotations` file:
[m4] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) In your shell, view the `labels` file:
[m5] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) to the `labels` file:
[m6] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) In the output, you can see that the `labels` and `annotations` files
[m7] (tasks/inject-data-application/downward-api-volume-expose-pod-information.md) `labels` and `annotations` are symbolic links.
[m8] (tasks/manage-kubernetes-objects/declarative-config.md) For example, `labels`,

