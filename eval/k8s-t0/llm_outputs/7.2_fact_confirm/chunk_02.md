# 7.2 input chunk_02 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: 4988214111d3c81b

Term: `-o name`  
Kind: inline_code/other

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) With the above commands, we first create resources under `examples/application/nginx/` and print the resources created with `-o name` output format
[m2] (reference/kubectl/conventions.md) * Request one of the machine-oriented output forms, such as `-o name`, `-o json`, `-o yaml`, `-o go-template`, or `-o jsonpath`.
[m3] (reference/kubectl/overview.md) `-o name` | Print only the resource name and nothing else.

### candidate_id: a91aee23cdd17abc

Term: `-o yaml`  
Kind: inline_code/other

Sentences:

[m1] (reference/kubectl/conventions.md) * Request one of the machine-oriented output forms, such as `-o name`, `-o json`, `-o yaml`, `-o go-template`, or `-o jsonpath`.
[m2] (reference/kubectl/overview.md) `-o yaml` | Output a YAML formatted API object.
[m3] (tasks/debug-application-cluster/debug-application-introspection.md) In addition to `kubectl describe pod`, another way to get extra information about a pod (beyond what is provided by `kubectl get pod`) is to pass the `-o yaml` output format flag to `kubectl get pod`.
[m4] (tasks/manage-kubernetes-objects/declarative-config.md) You can use `kubectl get` with `-o yaml` to view the configuration of a live object:
[m5] (tasks/manage-kubernetes-objects/imperative-config.md) The `-o yaml` flag specifies that the full object configuration is printed.

### candidate_id: 56c58affa5f0fbc2

Term: `-v`  
Kind: inline_code/flag

Sentences:

[m1] (concepts/cluster-administration/system-logs.md) The `-v` flag controls log verbosity.
[m2] (reference/kubectl/cheatsheet.md) Kubectl verbosity is controlled with the `-v` or `--v` flags followed by an integer representing the log level.
[m3] (tasks/debug-application-cluster/debug-service.md) If you don't see those, try restarting `kube-proxy` with the `-v` flag set to 4, and

### candidate_id: eeb360c1a0254f5f

Term: `.json`  
Kind: inline_code/value

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) `kubectl` will read any files with suffixes `.yaml`, `.yml`, or `.json`.
[m2] (concepts/configuration/overview.md) This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.
[m3] (reference/kubectl/cheatsheet.md) `.yml`, and `.json` can be used.

### candidate_id: 95f2c7a2f00df552

Term: `.metadata`  
Kind: inline_code/value

Sentences:

[m1] (concepts/extend-kubernetes/api-extension/custom-resources.md) * You want to use Kubernetes API conventions like `.spec`, `.status`, and `.metadata`.
[m2] (concepts/workloads/controllers/deployment.md) As with all other Kubernetes configs, a Deployment needs `.apiVersion`, `.kind`, and `.metadata` fields.
[m3] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - The `.metadata.generation` value is incremented for all changes, except for changes to `.metadata` or `.status`.

### candidate_id: 844816e864e67005

Term: `.spec`  
Kind: inline_code/value

Sentences:

[m1] (concepts/extend-kubernetes/_index.md) object's `.spec`, possibly do things, and then update the object's `.status`.
[m2] (concepts/extend-kubernetes/api-extension/custom-resources.md) * You want to use Kubernetes API conventions like `.spec`, `.status`, and `.metadata`.
[m3] (concepts/extend-kubernetes/extend-cluster.md) object's `.spec`, possibly do things, and then update the object's `.status`.
[m4] (concepts/policy/pid-limiting.md) Pod's resource limit in the `.spec` for a Pod, you configure the limit as a
[m5] (concepts/services-networking/dual-stack.md) The control plane updates the `.spec` for the Service to record the IP address assignments.
[m6] (concepts/workloads/controllers/daemonset.md) A DaemonSet also needs a [`.spec`]() section.
[m7] (concepts/workloads/controllers/daemonset.md) The `.spec.template` is one of the required fields in `.spec`.
[m8] (concepts/workloads/controllers/deployment.md) A Deployment also needs a [`.spec` section]().
[m9] (concepts/workloads/controllers/deployment.md) The `.spec.template` and `.spec.selector` are the only required field of the `.spec`.
[m10] (concepts/workloads/controllers/job.md) A Job also needs a [`.spec` section]().
[m11] (concepts/workloads/controllers/job.md) The `.spec.template` is the only required field of the `.spec`.
[m12] (concepts/workloads/controllers/replicaset.md) A ReplicaSet also needs a [`.spec` section]().
[m13] (concepts/workloads/controllers/replicationcontroller.md) A ReplicationController also needs a [`.spec` section]().
[m14] (concepts/workloads/controllers/replicationcontroller.md) The `.spec.template` is the only required field of the `.spec`.
[m15] (reference/access-authn-authz/admission-controllers.md) For Pods that have a RuntimeClass is configured and selected in their `.spec`, this admission controller sets `.spec.overhead` in the Pod based on the value defined in the corresponding RuntimeClass.
[m16] (tasks/access-application-cluster/list-all-running-container-images.md) - `.spec`: get the spec
[m17] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - The status and the spec stanzas are represented by the `.status` and `.spec` JSONPaths respectively inside of a custom resource.
[m18] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - Only JSONPaths under `.spec` and with the dot notation are allowed.
[m19] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - Only JSONPaths under `.status` or `.spec` and with the dot notation are allowed.
[m20] (tasks/job/automated-tasks-with-cron-jobs.md) This example cron job config `.spec` file prints the current time and a hello message every minute:
[m21] (tasks/job/automated-tasks-with-cron-jobs.md) A cron job config also needs a [`.spec` section]().
[m22] (tasks/job/automated-tasks-with-cron-jobs.md) All modifications to a cron job, especially its `.spec`, are applied only to the following runs.
[m23] (tasks/job/automated-tasks-with-cron-jobs.md) The `.spec.schedule` is a required field of the `.spec`.
[m24] (tasks/job/automated-tasks-with-cron-jobs.md) For information about writing a job `.spec`, see [Writing a Job Spec]().

### candidate_id: 65dac7ef9f785675

Term: `.spec.replicas`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) * The Deployment creates three replicated Pods, indicated by the `.spec.replicas` field.
[m2] (concepts/workloads/controllers/deployment.md) Notice how the number of desired replicas is 3 according to `.spec.replicas` field.
[m3] (concepts/workloads/controllers/deployment.md) ReplicaSet is scaled to `.spec.replicas` and all old ReplicaSets is scaled to 0.
[m4] (concepts/workloads/controllers/deployment.md) `.spec.replicas` is an optional field that specifies the number of desired Pods.
[m5] (concepts/workloads/controllers/deployment.md) from `.spec.template` or if the total number of such Pods exceeds `.spec.replicas`.
[m6] (concepts/workloads/controllers/replicaset.md) You can specify how many Pods should run concurrently by setting `.spec.replicas`.
[m7] (concepts/workloads/controllers/replicaset.md) If you do not specify `.spec.replicas`, then it defaults to 1.
[m8] (concepts/workloads/controllers/replicaset.md) A ReplicaSet can be easily scaled up or down by simply updating the `.spec.replicas` field.
[m9] (concepts/workloads/controllers/replicationcontroller.md) You can specify how many pods should run concurrently by setting `.spec.replicas` to the number
[m10] (concepts/workloads/controllers/replicationcontroller.md) If you do not specify `.spec.replicas`, then it defaults to 1.
[m11] (concepts/workloads/controllers/statefulset.md) StatefulSet's `.spec.updateStrategy.rollingUpdate.partition` is greater than its `.spec.replicas`,
[m12] (concepts/workloads/pods/disruptions.md) The "intended" number of pods is computed from the `.spec.replicas` of the workload resource
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) For example, the following command sets `.spec.replicas` of the
[m14] (tasks/run-application/scale-stateful-set.md) update `.spec.replicas` of the StatefulSet manifests, and then do a `kubectl apply`:

### candidate_id: bef28aa86f31f13b

Term: `.spec.selector`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) The `.spec.selector` field is a pod selector.
[m2] (concepts/workloads/controllers/daemonset.md) It works the same as the `.spec.selector` of
[m3] (concepts/workloads/controllers/daemonset.md) its `.spec.selector` can not be mutated.
[m4] (concepts/workloads/controllers/daemonset.md) The `.spec.selector` is an object consisting of two fields:
[m5] (concepts/workloads/controllers/daemonset.md) * `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController]().
[m6] (concepts/workloads/controllers/daemonset.md) If the `.spec.selector` is specified, it must match the `.spec.template.metadata.labels`.
[m7] (concepts/workloads/controllers/deployment.md) * The `.spec.selector` field defines how the Deployment finds which Pods to manage.
[m8] (concepts/workloads/controllers/deployment.md) match `.spec.selector` but whose template does not match `.spec.template` are scaled down.
[m9] (concepts/workloads/controllers/deployment.md) The `.spec.template` and `.spec.selector` are the only required field of the `.spec`.
[m10] (concepts/workloads/controllers/deployment.md) `.spec.selector` is a required field that specifies a [label selector]()
[m11] (concepts/workloads/controllers/deployment.md) `.spec.selector` must match `.spec.template.metadata.labels`, or it will be rejected by the API.
[m12] (concepts/workloads/controllers/deployment.md) In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set.
[m13] (concepts/workloads/controllers/deployment.md) Also note that `.spec.selector` is immutable after creation of the Deployment in `apps/v1`.
[m14] (concepts/workloads/controllers/job.md) The `.spec.selector` field is optional.
[m15] (concepts/workloads/controllers/job.md) Normally, when you create a Job object, you do not specify `.spec.selector`.
[m16] (concepts/workloads/controllers/job.md) To do this, you can specify the `.spec.selector` of the Job.
[m17] (concepts/workloads/controllers/job.md) specifying `.spec.selector`.
[m18] (concepts/workloads/controllers/replicaset.md) The `.spec.selector` field is a [label selector]().
[m19] (concepts/workloads/controllers/replicaset.md) For 2 ReplicaSets specifying the same `.spec.selector` but different `.spec.template.metadata.labels` and `.spec.template.spec` fields, each ReplicaSet ignores the Pods created by the other ReplicaSet.
[m20] (concepts/workloads/controllers/replicaset.md) as the old and new `.spec.selector` are the same, then the new one will adopt the old Pods.
[m21] (concepts/workloads/controllers/replicationcontroller.md) The `.spec.selector` field is a [label selector]().
[m22] (concepts/workloads/controllers/replicationcontroller.md) If specified, the `.spec.template.metadata.labels` must be equal to the `.spec.selector`, or it will
[m23] (concepts/workloads/controllers/replicationcontroller.md) If `.spec.selector` is unspecified, it will be defaulted to
[m24] (concepts/workloads/controllers/replicationcontroller.md) as the old and new `.spec.selector` are the same, then the new one will adopt the old pods.
[m25] (concepts/workloads/controllers/statefulset.md) You must set the `.spec.selector` field of a StatefulSet to match the labels of its `.spec.template.metadata.labels`.
[m26] (concepts/workloads/controllers/statefulset.md) Prior to Kubernetes 1.8, the `.spec.selector` field was defaulted when omitted.
[m27] (tasks/run-application/configure-pdb.md) In this case, make a note of the controller's `.spec.selector`; the same
[m28] (tasks/run-application/configure-pdb.md) selector goes into the PDBs `.spec.selector`.
[m29] (tasks/run-application/configure-pdb.md) * A label selector `.spec.selector` to specify the set of

### candidate_id: ae99309b6204d17b

Term: `.spec.template`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) The `.spec.template` is one of the required fields in `.spec`.
[m2] (concepts/workloads/controllers/daemonset.md) The `.spec.template` is a [pod template]().
[m3] (concepts/workloads/controllers/daemonset.md) `.spec.template`.
[m4] (concepts/workloads/controllers/deployment.md) A Deployment's rollout is triggered if and only if the Deployment's Pod template (that is, `.spec.template`)
[m5] (concepts/workloads/controllers/deployment.md) match `.spec.selector` but whose template does not match `.spec.template` are scaled down.
[m6] (concepts/workloads/controllers/deployment.md) new revision is created if and only if the Deployment's Pod template (`.spec.template`) is changed,
[m7] (concepts/workloads/controllers/deployment.md) The `.spec.template` and `.spec.selector` are the only required field of the `.spec`.
[m8] (concepts/workloads/controllers/deployment.md) The `.spec.template` is a [Pod template]().
[m9] (concepts/workloads/controllers/deployment.md) from `.spec.template` or if the total number of such Pods exceeds `.spec.replicas`.
[m10] (concepts/workloads/controllers/deployment.md) Pods with `.spec.template` if the number of Pods is less than the desired number.
[m11] (concepts/workloads/controllers/job.md) The `.spec.template` is the only required field of the `.spec`.
[m12] (concepts/workloads/controllers/job.md) The `.spec.template` is a [pod template]().
[m13] (concepts/workloads/controllers/replicaset.md) The `.spec.template` is a [pod template]() which is also
[m14] (concepts/workloads/controllers/replicationcontroller.md) The `.spec.template` is the only required field of the `.spec`.
[m15] (concepts/workloads/controllers/replicationcontroller.md) The `.spec.template` is a [pod template]().
[m16] (concepts/workloads/controllers/statefulset.md) create new Pods that reflect modifications made to a StatefulSet's `.spec.template`.
[m17] (concepts/workloads/controllers/statefulset.md) `.spec.template` is updated.
[m18] (concepts/workloads/controllers/statefulset.md) updates to its `.spec.template` will not be propagated to its Pods.
[m19] (tasks/manage-daemon/update-daemon-set.md) Any updates to a `RollingUpdate` DaemonSet `.spec.template` will trigger a rolling
[m20] (tutorials/stateful-application/basic-stateful-set.md) StatefulSet's `.spec.template`.
[m21] (tutorials/stateful-application/basic-stateful-set.md) StatefulSet's `.spec.template` is updated.
[m22] (tutorials/stateful-application/basic-stateful-set.md) `.spec.template` field.

### candidate_id: 77c31d3527fe1492

Term: `.spec.template.metadata.labels`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/daemonset.md) If the `.spec.selector` is specified, it must match the `.spec.template.metadata.labels`.
[m2] (concepts/workloads/controllers/deployment.md) `.spec.selector` must match `.spec.template.metadata.labels`, or it will be rejected by the API.
[m3] (concepts/workloads/controllers/deployment.md) In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set.
[m4] (concepts/workloads/controllers/replicaset.md) In the ReplicaSet, `.spec.template.metadata.labels` must match `spec.selector`, or it will
[m5] (concepts/workloads/controllers/replicaset.md) For 2 ReplicaSets specifying the same `.spec.selector` but different `.spec.template.metadata.labels` and `.spec.template.spec` fields, each ReplicaSet ignores the Pods created by the other ReplicaSet.
[m6] (concepts/workloads/controllers/replicationcontroller.md) would set these the same as the `.spec.template.metadata.labels`; if `.metadata.labels` is not specified
[m7] (concepts/workloads/controllers/replicationcontroller.md) then it defaults to `.spec.template.metadata.labels`.
[m8] (concepts/workloads/controllers/replicationcontroller.md) If specified, the `.spec.template.metadata.labels` must be equal to the `.spec.selector`, or it will
[m9] (concepts/workloads/controllers/replicationcontroller.md) `.spec.template.metadata.labels`.
[m10] (concepts/workloads/controllers/statefulset.md) You must set the `.spec.selector` field of a StatefulSet to match the labels of its `.spec.template.metadata.labels`.

### candidate_id: 68340d3c4e69036f

Term: `.spec.template.spec.restartPolicy`  
Kind: inline_code/other

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) Only a [`.spec.template.spec.restartPolicy`]() equal to `Always` is
[m2] (concepts/workloads/controllers/replicaset.md) `.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.
[m3] (concepts/workloads/controllers/replicationcontroller.md) Only a [`.spec.template.spec.restartPolicy`]() equal to `Always` is allowed, which is the default if not specified.

### candidate_id: 3a9f1f9e7232f15f

Term: `.spec.volumes`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/configmap.md) Each ConfigMap you want to use needs to be referred to in `.spec.volumes`.
[m2] (concepts/configuration/configmap.md) own `volumeMounts` block, but only one `.spec.volumes` is needed per ConfigMap.
[m3] (concepts/configuration/secret.md) Each Secret you want to use needs to be referred to in `.spec.volumes`.
[m4] (concepts/configuration/secret.md) own `volumeMounts` block, but only one `.spec.volumes` is needed per Secret.
[m5] (concepts/storage/volumes.md) To use a volume, specify the volumes to provide for the Pod in `.spec.volumes`

### candidate_id: aff6a87c9a78bfaf

Term: `.status`  
Kind: inline_code/value

Sentences:

[m1] (concepts/extend-kubernetes/_index.md) object's `.spec`, possibly do things, and then update the object's `.status`.
[m2] (concepts/extend-kubernetes/api-extension/custom-resources.md) * You want to use Kubernetes API conventions like `.spec`, `.status`, and `.metadata`.
[m3] (concepts/extend-kubernetes/extend-cluster.md) object's `.spec`, possibly do things, and then update the object's `.status`.
[m4] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - The status and the spec stanzas are represented by the `.status` and `.spec` JSONPaths respectively inside of a custom resource.
[m5] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - The `.metadata.generation` value is incremented for all changes, except for changes to `.metadata` or `.status`.
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - Only JSONPaths under `.status` and with the dot notation are allowed.
[m7] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) - Only JSONPaths under `.status` or `.spec` and with the dot notation are allowed.

### candidate_id: dbfc1443db526448

Term: `.yaml`  
Kind: inline_code/value

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) `kubectl` will read any files with suffixes `.yaml`, `.yml`, or `.json`.
[m2] (concepts/configuration/overview.md) This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.
[m3] (concepts/overview/working-with-objects/kubernetes-objects.md) This page explains how Kubernetes objects are represented in the Kubernetes API, and how you can express them in `.yaml` format.
[m4] (concepts/overview/working-with-objects/kubernetes-objects.md) Here's an example `.yaml` file that shows the required fields and object spec for a Kubernetes Deployment:
[m5] (concepts/overview/working-with-objects/kubernetes-objects.md) One way to create a Deployment using a `.yaml` file like the one above is to use the
[m6] (concepts/overview/working-with-objects/kubernetes-objects.md) in the `kubectl` command-line interface, passing the `.yaml` file as an argument.
[m7] (concepts/overview/working-with-objects/kubernetes-objects.md) In the `.yaml` file for the Kubernetes object you want to create, you'll need to set values for the following fields:
[m8] (reference/kubectl/cheatsheet.md) The file extension `.yaml`,

### candidate_id: 84b2849098227555

Term: `.yml`  
Kind: inline_code/value

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) `kubectl` will read any files with suffixes `.yaml`, `.yml`, or `.json`.
[m2] (concepts/configuration/overview.md) This looks for Kubernetes configuration in all `.yaml`, `.yml`, and `.json` files in `<directory>` and passes it to `apply`.
[m3] (reference/kubectl/cheatsheet.md) `.yml`, and `.json` can be used.

### candidate_id: 2eb252e638ed6633

Term: `/api`  
Kind: inline_code/path

Sentences:

[m1] (reference/access-authn-authz/abac.md) Kubectl uses the `/api` and `/apis` endpoints of api-server to discover
[m2] (reference/access-authn-authz/abac.md) * `/api`, `/api/*`, `/apis`, and `/apis/*` for API version negotiation.
[m3] (reference/access-authn-authz/authorization.md) * **Request path** - Path to miscellaneous non-resource endpoints like `/api` or `/healthz`.
[m4] (reference/access-authn-authz/authorization.md) For example, a `GET` request to endpoints like `/api` or `/healthz` would use `get` as the verb.
[m5] (reference/access-authn-authz/webhook.md) Non-resource paths include: `/api`, `/apis`, `/metrics`,
[m6] (reference/access-authn-authz/webhook.md) `/version.` Clients require access to `/api`, `/api/*`, `/apis`, `/apis/*`,

### candidate_id: d25ed455b066e07b

Term: `/approve`  
Kind: inline_code/path

Sentences:

[m1] (contribute/participate/_index.md) by adding an `/approve` comment.
[m2] (contribute/participate/pr-wranglers.md) - Use the `/approve` comment to approve a PR for merging.
[m3] (contribute/participate/pr-wranglers.md) Lists PRs that need an `/approve` comment to merge.
[m4] (contribute/participate/roles-and-responsibilities.md) reviewer and a `/approve` comment from an approver to merge.
[m5] (contribute/participate/roles-and-responsibilities.md) - Publish contributor content by approving and merging pull requests using the `/approve` comment
[m6] (contribute/participate/roles-and-responsibilities.md) - Approvers can use the `/approve` command, which merges PRs into the repo.
[m7] (contribute/participate/roles-and-responsibilities.md) - Verify that Netlify tests pass before you `/approve` a PR.
[m8] (contribute/review/for-approvers.md) - Changing your review status in GitHub using the `/approve` or `/lgtm` Prow commands, if your suggestions are implemented.
[m9] (contribute/review/for-approvers.md) `/approve` | Approvers | Approves a PR for merging.

### candidate_id: 4742870eb8bef63b

Term: `/etc/hosts`  
Kind: inline_code/path

Sentences:

[m1] (concepts/services-networking/add-entries-to-pod-etc-hosts-with-host-aliases.md) Adding entries to a Pod's `/etc/hosts` file provides Pod-level override of hostname resolution when DNS and other options are not applicable.
[m2] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) is to modify `/etc/hosts`, see this [Vagrantfile]()
[m3] (tasks/access-application-cluster/ingress-minikube.md) Add the following line to the bottom of the `/etc/hosts` file.
[m4] (tasks/network/validate-dual-stack.md) The Pod's IP addresses will also be written to `/etc/hosts` within a container.
[m5] (tasks/network/validate-dual-stack.md) The following command executes a cat on `/etc/hosts` on a dual stack Pod.

### candidate_id: 2ea53ed30c0638a7

Term: `/etc/kubernetes/admin.conf`  
Kind: inline_code/path

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) Additionally, a kubeconfig file for kubeadm itself and the admin is generated and saved into the `/etc/kubernetes/admin.conf` file.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) at `/etc/kubernetes/admin.conf` and use that to talk to the cluster.
[m3] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) It must have the `/etc/kubernetes/admin.conf` file.

### candidate_id: 001a037bcc5d6f50

Term: `/etc/kubernetes/manifests`  
Kind: inline_code/path

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) - `/etc/kubernetes/manifests` as the path where kubelet should look for static Pod manifests.
[m2] (reference/setup-tools/kubeadm/implementation-details.md) Kubeadm writes static Pod manifest files for control plane components to `/etc/kubernetes/manifests`.
[m3] (reference/setup-tools/kubeadm/kubeadm-init.md) Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
[m4] (reference/setup-tools/kubeadm/kubeadm-init.md) What this example would do is write the manifest files for the control plane and etcd in `/etc/kubernetes/manifests` based on the configuration in `configfile.yaml`.
[m5] (tasks/administer-cluster/kubeadm/kubeadm-upgrade.md) manually restored in `/etc/kubernetes/manifests`.

### candidate_id: ffe9b2b86626adaa

Term: `/etc/kubernetes/pki`  
Kind: inline_code/path

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
[m2] (reference/setup-tools/kubeadm/kubeadm-init.md) (`/etc/kubernetes/pki` by default).
[m3] (setup/best-practices/certificates.md) If you install Kubernetes with kubeadm, certificates are stored in `/etc/kubernetes/pki`.
[m4] (setup/production-environment/tools/kubeadm/high-availability.md) This script will move the previously copied certificates from the home directory to `/etc/kubernetes/pki`:
[m5] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) By default this is `/etc/kubernetes/pki`.
[m6] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) The command shows expiration/residual time for the client certificates in the `/etc/kubernetes/pki` folder and for the client certificate embedded in the KUBECONFIG files used by kubeadm (`admin.conf`, `controller-manager.conf` and `scheduler.conf`).
[m7] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) This command performs the renewal using CA (or front-proxy-CA) certificate and key stored in `/etc/kubernetes/pki`.
[m8] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) If `--csr-dir` is not specified, the default certificate directory (`/etc/kubernetes/pki`) is used.
[m9] (tasks/administer-cluster/kubeadm/kubeadm-certs.md) After a certificate is signed using your preferred method, the certificate and the private key must be copied to the PKI directory (by default `/etc/kubernetes/pki`).

### candidate_id: f21cc3baa26ecdaf

Term: `/etc/resolv.conf`  
Kind: inline_code/path

Sentences:

[m1] (concepts/services-networking/dns-pod-service.md) in its `/etc/resolv.conf` file:
[m2] (tasks/administer-cluster/dns-custom-nameservers.md) `/etc/resolv.conf` for DNS inheritance.
[m3] (tasks/administer-cluster/dns-custom-nameservers.md) To explicitly force all non-cluster DNS lookups to go through a specific nameserver at 172.16.0.1, point the `forward` to the nameserver instead of `/etc/resolv.conf`
[m4] (tasks/administer-cluster/dns-debugging-resolution.md) Systemd-resolved moves and replaces `/etc/resolv.conf` with a stub file that can cause a fatal forwarding
[m5] (tasks/debug-application-cluster/debug-service.md) need to check that your `/etc/resolv.conf` file in your Pod is correct.

### candidate_id: d77b5d4e1630fd1a

Term: `/healthz`  
Kind: inline_code/path

Sentences:

[m1] (reference/access-authn-authz/authorization.md) * **Request path** - Path to miscellaneous non-resource endpoints like `/api` or `/healthz`.
[m2] (reference/access-authn-authz/authorization.md) For example, a `GET` request to endpoints like `/api` or `/healthz` would use `get` as the verb.
[m3] (reference/access-authn-authz/rbac.md) * non-resource endpoints (like `/healthz`)
[m4] (reference/access-authn-authz/rbac.md) Allow GET and POST requests to the non-resource endpoint `/healthz` and
[m5] (reference/access-authn-authz/webhook.md) `/logs`, `/debug`, `/healthz`, `/livez`, `/openapi/v2`, `/readyz`, and
[m6] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) If the handler for the server's `/healthz` path
[m7] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) For the first 10 seconds that the container is alive, the `/healthz` handler
[m8] (tutorials/services/source-ip.md) serving the health check at `/healthz`.
[m9] (tutorials/services/source-ip.md) Use `curl` to fetch the `/healthz` endpoint on various nodes:

### candidate_id: 9228a376c82ffb7a

Term: `/hold`  
Kind: inline_code/path

Sentences:

[m1] (contribute/participate/_index.md) prevent automatic merging of a given pull request (by adding a `/hold` comment
[m2] (contribute/participate/roles-and-responsibilities.md) - Use the `/hold` comment to block merging for a pull request
[m3] (contribute/review/for-approvers.md) `/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.

### candidate_id: b601ddf303553ac5

Term: `/lgtm`  
Kind: inline_code/path

Sentences:

[m1] (contribute/participate/_index.md) or withholding a `/lgtm` comment).
[m2] (contribute/participate/_index.md) - Any Kubernetes member can add the `lgtm` label by adding a `/lgtm` comment.
[m3] (contribute/participate/pr-wranglers.md) - PRs should have a `/lgtm` comment from another member before merging.
[m4] (contribute/participate/roles-and-responsibilities.md) - Use the `/lgtm` comment to add the LGTM (looks good to me) label to a pull request
[m5] (contribute/participate/roles-and-responsibilities.md) Using `/lgtm` triggers automation.
[m6] (contribute/participate/roles-and-responsibilities.md) All PRs need a `/lgtm` comment from a
[m7] (contribute/participate/roles-and-responsibilities.md) A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
[m8] (contribute/participate/roles-and-responsibilities.md) If the PR already has a `/lgtm`, or if the approver also comments with
[m9] (contribute/participate/roles-and-responsibilities.md) `/lgtm`, the PR merges automatically.
[m10] (contribute/participate/roles-and-responsibilities.md) `/lgtm` on a change that doesn't need additional technical review.
[m11] (contribute/review/for-approvers.md) - Changing your review status in GitHub using the `/approve` or `/lgtm` Prow commands, if your suggestions are implemented.
[m12] (contribute/review/for-approvers.md) `/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.

### candidate_id: 76ca7fe723ab7278

Term: `/metrics`  
Kind: inline_code/path

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) In most cases metrics are available on `/metrics` endpoint of the HTTP server.
[m2] (concepts/cluster-administration/system-metrics.md) If your cluster uses RBAC, reading metrics requires authorization via a user, group or ServiceAccount with a ClusterRole that allows accessing `/metrics`.
[m3] (concepts/cluster-administration/system-metrics.md) The metrics are exposed at the HTTP endpoint `/metrics/resources` and require the same authorization as the `/metrics`
[m4] (reference/access-authn-authz/extensible-admission-controllers.md) Kube-apiserver exposes Prometheus metrics from the `/metrics` endpoint, which can be used for monitoring and
[m5] (reference/access-authn-authz/webhook.md) Non-resource paths include: `/api`, `/apis`, `/metrics`,

### candidate_id: 3f48fe82251b0a65

Term: `/openapi/v2`  
Kind: inline_code/path

Sentences:

[m1] (concepts/overview/kubernetes-api.md) The Kubernetes API server serves an OpenAPI spec via the `/openapi/v2` endpoint.
[m2] (reference/access-authn-authz/abac.md) operations using schema information located at `/openapi/v2`.
[m3] (reference/access-authn-authz/webhook.md) `/logs`, `/debug`, `/healthz`, `/livez`, `/openapi/v2`, `/readyz`, and

### candidate_id: 4216e435f530d876

Term: `/usr/share/nginx/html`  
Kind: inline_code/path

Sentences:

[m1] (tasks/access-application-cluster/communicate-containers-same-pod-shared-volume.md) mount path for the shared Volume is `/usr/share/nginx/html`.
[m2] (tasks/configure-pod-container/configure-pod-initialization.md) Volume at `/usr/share/nginx/html`.
[m3] (tasks/debug-application-cluster/get-shell-running-container.md) at `/usr/share/nginx/html`.
[m4] (tasks/debug-application-cluster/get-shell-running-container.md) In your shell, create an `index.html` file in the `/usr/share/nginx/html`
[m5] (tutorials/stateful-application/basic-stateful-set.md) StatefulSet's `spec` ensures that the `/usr/share/nginx/html` directory is

### candidate_id: 2e2a325526868e36

Term: `/var/lib/kubelet`  
Kind: inline_code/path

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) (`/var/lib/kubelet` by default).
[m2] (concepts/configuration/manage-resources-containers.md) Typically, both `/var/lib/kubelet` and `/var/log` are on the system root filesystem,
[m3] (concepts/storage/volumes.md) `/var/lib/kubelet`).
[m4] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) If `/var/lib/kubelet` is being mounted, performing a `kubeadm reset` will effectively unmount it.
[m5] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) To workaround the issue, re-mount the `/var/lib/kubelet` directory after performing the `kubeadm reset` operation.

### candidate_id: 1d88947996f1a883

Term: `/var/log`  
Kind: inline_code/path

Sentences:

[m1] (concepts/cluster-administration/logging.md) systemd is not present, they write to `.log` files in the `/var/log` directory.
[m2] (concepts/cluster-administration/logging.md) System components inside containers always write to the `/var/log` directory,
[m3] (concepts/cluster-administration/logging.md) Similarly to the container logs, system component logs in the `/var/log`
[m4] (concepts/cluster-administration/system-logs.md) Otherwise, they write to `.log` files in the `/var/log` directory.
[m5] (concepts/cluster-administration/system-logs.md) System components inside containers always write to `.log` files in the `/var/log` directory,
[m6] (concepts/cluster-administration/system-logs.md) Similar to the container logs, you should rotate system component logs in the `/var/log` directory.
[m7] (concepts/configuration/manage-resources-containers.md) The kubelet writes logs to files inside its configured log directory (`/var/log`
[m8] (concepts/configuration/manage-resources-containers.md) Typically, both `/var/lib/kubelet` and `/var/log` are on the system root filesystem,

### candidate_id: 39d04195d6e64f1a

Term: `127.0.0.1`  
Kind: inline_code/value

Sentences:

[m1] (concepts/services-networking/add-entries-to-pod-etc-hosts-with-host-aliases.md) For example: to resolve `foo.local`, `bar.local` to `127.0.0.1` and `foo.remote`,
[m2] (reference/access-authn-authz/extensible-admission-controllers.md) Please note that using `localhost` or `127.0.0.1` as a `host` is
[m3] (reference/setup-tools/kubeadm/implementation-details.md) * The `address` that the controller-manager and the scheduler use to refer the API server is `127.0.0.1`
[m4] (setup/best-practices/certificates.md) | kube-etcd | etcd-ca | | server, client | `localhost`, `127.0.0.1` |
[m5] (setup/best-practices/certificates.md) | kube-etcd-peer | etcd-ca | | server, client | `<hostname>`, `<Host_IP>`, `localhost`, `127.0.0.1` |
[m6] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Please note that using `localhost` or `127.0.0.1` as a `host` is

### candidate_id: ce1027b14454395a

Term: `200`  
Kind: inline_code/value

Sentences:

[m1] (concepts/workloads/controllers/cron-jobs.md) For example, if `startingDeadlineSeconds` is `200`, the controller counts how many missed jobs occurred in the last 200 seconds.
[m2] (reference/using-api/health-checks.md) A status code `200` indicates the API server is `healthy`/`live`/`ready`, depending of the called endpoint.
[m3] (tasks/job/automated-tasks-with-cron-jobs.md) For example, if it is set to `200`, it counts how many missed schedules occurred in the last 200 seconds.

### candidate_id: c80dc02323485e93

Term: `:latest`  
Kind: inline_code/other

Sentences:

[m1] (concepts/configuration/overview.md) - `imagePullPolicy` is omitted and either the image tag is `:latest` or it is omitted: `Always` is applied.
[m2] (concepts/configuration/overview.md) - `imagePullPolicy` is omitted and the image tag is present but not `:latest`: `IfNotPresent` is applied.
[m3] (concepts/configuration/overview.md) You should avoid using the `:latest` tag when deploying containers in production as it is harder to track which version of the image is running and more difficult to roll back properly.
[m4] (concepts/containers/images.md) - omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
[m5] (reference/kubectl/conventions.md) For example, use `:v1234`, `v1.2.3`, `r03062016-1-4`, rather than `:latest` (For more information, see [Best Practices for Configuration]()).

### candidate_id: f29b365b618f35f2

Term: `<k8s-base>`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) The remaining steps refer to your base directory as `<k8s-base>`.
[m2] (contribute/generate-ref-docs/contribute-upstream.md) Go to `<k8s-base>` and run these scripts:
[m3] (contribute/generate-ref-docs/kubectl.md) The remaining steps refer to your base directory as `<k8s-base>`.
[m4] (contribute/generate-ref-docs/kubectl.md) * Set `K8S_ROOT` to `<k8s-base>`.
[m5] (contribute/generate-ref-docs/kubectl.md) In your local `<k8s-base>` repository, checkout the branch that has
[m6] (contribute/generate-ref-docs/kubernetes-api.md) The remaining steps refer to your base directory as `<k8s-base>`.
[m7] (contribute/generate-ref-docs/kubernetes-api.md) * Set `K8S_ROOT` to `<k8s-base>`.
[m8] (contribute/generate-ref-docs/kubernetes-api.md) `<k8s-base>` repository.

### candidate_id: 293a178a40325644

Term: `<rdocs-base>`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/contribute-upstream.md) The remaining steps refer to your base directory as `<rdocs-base>`.
[m2] (contribute/generate-ref-docs/kubectl.md) The remaining steps refer to your base directory as `<rdocs-base>`.
[m3] (contribute/generate-ref-docs/kubectl.md) Go to `<rdocs-base>`.
[m4] (contribute/generate-ref-docs/kubectl.md) In the `<rdocs-base>` directory, run the following build target:
[m5] (contribute/generate-ref-docs/kubectl.md) In your local `<rdocs-base>`, run the `copycli` build target.
[m6] (contribute/generate-ref-docs/kubernetes-api.md) The remaining steps refer to your base directory as `<rdocs-base>`.
[m7] (contribute/generate-ref-docs/kubernetes-api.md) In the `<rdocs-base>` directory, run the following build target:
[m8] (contribute/generate-ref-docs/kubernetes-api.md) Run the following command in `<rdocs-base>`:

### candidate_id: f8da52d8549a4ed9

Term: `<web-base>`  
Kind: inline_code/other

Sentences:

[m1] (contribute/generate-ref-docs/kubectl.md) The remaining steps refer to your base directory as `<web-base>`.
[m2] (contribute/generate-ref-docs/kubectl.md) * Set `K8S_WEBROOT` to `<web-base>`.
[m3] (contribute/generate-ref-docs/kubectl.md) and copies the collated kubectl command reference HTML page and assets to `<web-base>`.
[m4] (contribute/generate-ref-docs/kubectl.md) Verify that all generated files have been copied to your `<web-base>`:
[m5] (contribute/generate-ref-docs/kubectl.md) Build the Kubernetes documentation in your local `<web-base>`.
[m6] (contribute/generate-ref-docs/kubernetes-api.md) The remaining steps refer to your base directory as `<web-base>`.
[m7] (contribute/generate-ref-docs/kubernetes-api.md) * Set `WEB_ROOT` to `<web-base>`.
[m8] (contribute/generate-ref-docs/kubernetes-api.md) copies the generated files to directories in `<web-base>`.
[m9] (contribute/generate-ref-docs/kubernetes-api.md) Go to the base of your local `<web-base>`, and
[m10] (contribute/generate-ref-docs/kubernetes-api.md) In `<web-base>` run `git add` and `git commit` to commit the change.
[m11] (contribute/generate-ref-docs/quickstart.md) `<web-base>`.
[m12] (contribute/generate-ref-docs/quickstart.md) Copies the generated HTML and Markdown files to a local clone of the `<web-base>`
[m13] (contribute/generate-ref-docs/quickstart.md) When the generated files are in your local clone of the `<web-base>`
[m14] (contribute/generate-ref-docs/quickstart.md) to `<web-base>`.
[m15] (contribute/generate-ref-docs/quickstart.md) List the files that were generated and copied to `<web-base>`:

### candidate_id: 1553fe5bfc5b3012

Term: `<your-node-name>`  
Kind: inline_code/other

Sentences:

[m1] (tasks/administer-cluster/extended-resource-node.md) Replace `<your-node-name>` with the name of your Node:
[m2] (tasks/administer-cluster/extended-resource-node.md) Replace `<your-node-name>` with the name of your Node:
[m3] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) where `<your-node-name>` is the name of your chosen node.
[m4] (tasks/configure-pod-container/assign-pods-nodes.md) where `<your-node-name>` is the name of your chosen node.

### candidate_id: a46edfa228e7b95b

Term: `Always`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/configuration/overview.md) - `imagePullPolicy` is omitted and either the image tag is `:latest` or it is omitted: `Always` is applied.
[m2] (concepts/containers/images.md) - set the `imagePullPolicy` of the container to `Always`.
[m3] (concepts/containers/images.md) When `imagePullPolicy` is defined without a specific value, it is also set to `Always`.
[m4] (concepts/overview/working-with-objects/field-selectors.md) This `kubectl` command selects all Pods for which the `status.phase` does not equal `Running` and the `spec.restartPolicy` field equals `Always`:
[m5] (concepts/workloads/controllers/daemonset.md) equal to `Always`, or be unspecified, which defaults to `Always`.
[m6] (concepts/workloads/controllers/deployment.md) Only a [`.spec.template.spec.restartPolicy`]() equal to `Always` is
[m7] (concepts/workloads/controllers/job.md) (Note: If `RestartPolicy` is not set, the default value is `Always`.)
[m8] (concepts/workloads/controllers/replicaset.md) `.spec.template.spec.restartPolicy`, the only allowed value is `Always`, which is the default.
[m9] (concepts/workloads/controllers/replicationcontroller.md) Only a [`.spec.template.spec.restartPolicy`]() equal to `Always` is allowed, which is the default if not specified.
[m10] (tasks/configure-pod-container/configure-volume-storage.md) of `Always`.
[m11] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `""` | controller object | `Always` |
[m12] (tasks/configure-pod-container/translate-compose-kubernetes.md) | `always` | controller object | `Always` |

### candidate_id: 2de4514c1742ce2f

Term: `BestEffort`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (concepts/policy/resource-quotas.md) | `BestEffort` | Match pods that have best effort quality of service.
[m2] (concepts/policy/resource-quotas.md) The `BestEffort` scope restricts a quota to tracking the following resource:
[m3] (concepts/policy/resource-quotas.md) scopes in the same quota, and you cannot specify both the `BestEffort` and
[m4] (concepts/policy/resource-quotas.md) * `BestEffort`
[m5] (tasks/administer-cluster/cpu-management-policies.md) `BestEffort` and `Burstable` pods run.
[m6] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `BestEffort` QoS class because no resource `requests` or
[m7] (tasks/administer-cluster/out-of-resource.md) * `BestEffort` or `Burstable` Pods whose usage of a starved resource exceeds its request.
[m8] (tasks/administer-cluster/out-of-resource.md) | `MemoryPressure` | No new `BestEffort` Pods are scheduled to the node.
[m9] (tasks/administer-cluster/out-of-resource.md) | `BestEffort` | 1000 |
[m10] (tasks/administer-cluster/topology-manager.md) This pod runs in the `BestEffort` QoS class because no resource `requests` or
[m11] (tasks/administer-cluster/topology-manager.md) This pod runs in the `BestEffort` QoS class because there are no CPU and memory requests.
[m12] (tasks/administer-cluster/topology-manager.md) In the case of the `BestEffort` pod, the `static` CPU Manager policy would send back the default topology hint as there is no CPU request and the Device Manager would send back the hints for each of the requested devices.

### candidate_id: 78a9e7bc87eb9a00

Term: `Burstable`  
Kind: inline_code/kind_or_term

Sentences:

[m1] (tasks/administer-cluster/cpu-management-policies.md) `BestEffort` and `Burstable` pods run.
[m2] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Burstable` QoS class because resource `requests` do not
[m3] (tasks/administer-cluster/cpu-management-policies.md) This pod runs in the `Burstable` QoS class because resource `requests` do not
[m4] (tasks/administer-cluster/out-of-resource.md) * `BestEffort` or `Burstable` Pods whose usage of a starved resource exceeds its request.
[m5] (tasks/administer-cluster/out-of-resource.md) * `Guaranteed` pods and `Burstable` pods whose usage is beneath requests are evicted last.
[m6] (tasks/administer-cluster/out-of-resource.md) …er`, and `journald`) is consuming more resources than were reserved via `system-reserved` or `kube-reserved` allocations, and the node only has `Guaranteed` or `Burstable` Pods using less than requests remaining, then the node must choose to evict such a Pod in order to preserve node stability and to limit the impact o…
[m7] (tasks/administer-cluster/out-of-resource.md) | `Burstable` | min(max(2, 1000 - (1000 * memoryRequestBytes) / machineMemoryCapacityBytes), 999) |
[m8] (tasks/administer-cluster/topology-manager.md) This pod runs in the `Burstable` QoS class because requests are less than limits.

