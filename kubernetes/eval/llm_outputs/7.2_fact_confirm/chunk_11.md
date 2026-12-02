# 7.2 input chunk_11 (40 candidates, prompt fact_confirm_v1)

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

### candidate_id: d02c19499ced17de

Term: `1 GiB`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/policy/resource-quotas.md) - Limit the "testing" namespace to using 1 core and 1GiB RAM.
[m2] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) Each node in your cluster must have at least 1 GiB of memory.
[m3] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) * Verify that the Container has a memory limit that is less than or equal to 1 GiB.
[m4] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) The output shows that the Pod's Container has a memory request of 1 GiB and a memory limit of 1 GiB.
[m5] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) for this task is that your Nodes have at least 1 GiB of memory.
[m6] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) 1 GiB of memory, then there is not enough allocatable memory on any Node to accommodate a memory
[m7] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) request of 1 GiB.
[m8] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) enough space to accommodate the 1 GiB request.
[m9] (tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md) Each node in your cluster must have at least 1 GiB of memory.
[m10] (tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md) * The memory request total for all Containers must not exceed 1 GiB.
[m11] (tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md) 600 MiB + 700 MiB > 1 GiB.
[m12] (tutorials/stateful-application/basic-stateful-set.md) will have to manually provision two 1 GiB volumes prior to starting this

### candidate_id: 38d85843dc98c8be

Term: `1 hour`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/storage/volumes.md) It defaults to 1 hour and must be at least 10 minutes (600 seconds).
[m2] (reference/access-authn-authz/certificate-signing-requests.md) * Approved requests: automatically deleted after 1 hour
[m3] (reference/access-authn-authz/certificate-signing-requests.md) * Denied requests: automatically deleted after 1 hour
[m4] (reference/access-authn-authz/certificate-signing-requests.md) * Pending requests: automatically deleted after 1 hour
[m5] (reference/access-authn-authz/service-accounts-admin.md) The service account token will expire after 1 hour by default or the pod is deleted.
[m6] (reference/access-authn-authz/service-accounts-admin.md) The service account token will expire after 1 hour or the pod is deleted.

### candidate_id: fd1117f5d7ba0837

Term: `1 m`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) 1m 1m 1 {deployment-controller } Normal ScalingReplicaSet Scaled up replica set nginx-deployment-2035384211 to 3
[m2] (concepts/workloads/controllers/deployment.md) nginx-deployment-618515232 8 8 8 1m
[m3] (concepts/workloads/controllers/deployment.md) nginx 3 3 3 3 1m
[m4] (concepts/workloads/controllers/deployment.md) nginx-2142116321 3 3 3 1m
[m5] (tasks/access-application-cluster/ingress-minikube.md) default-http-backend-59868b7dd6-xb8tq 1/1 Running 0 1m
[m6] (tasks/access-application-cluster/ingress-minikube.md) nginx-ingress-controller-5984b97644-rnkrg 1/1 Running 0 1m
[m7] (tasks/access-application-cluster/port-forward-access-application-cluster.md) redis-master-765d459796 1 1 1 1m
[m8] (tasks/administer-cluster/kubeadm/adding-windows-nodes.md) kube-system kube-flannel-ds-54954 1/1 Running 0 1m
[m9] (tasks/configure-pod-container/assign-cpu-resource.md) Precision finer than 1m is not allowed.
[m10] (tasks/inject-data-application/distribute-credentials-secure.md) test-secret Opaque 2 1m
[m11] (tutorials/hello-minikube.md) hello-node 1/1 1 1 1m
[m12] (tutorials/hello-minikube.md) hello-node-5f76cf6ccf-br9b5 1/1 Running 0 1m
[m13] (tutorials/stateful-application/cassandra.md) cassandra-0 1/1 Running 0 1m
[m14] (tutorials/stateless-application/guestbook.md) kubernetes ClusterIP 10.0.0.1 <none> 443/TCP 1m
[m15] (tutorials/stateless-application/guestbook.md) redis-master-1068406935-3lswp 1/1 Running 0 1m
[m16] (tutorials/stateless-application/guestbook.md) redis-master ClusterIP 10.0.0.151 <none> 6379/TCP 1m
[m17] (tutorials/stateless-application/guestbook.md) redis-slave ClusterIP 10.0.0.223 <none> 6379/TCP 1m
[m18] (tutorials/stateless-application/guestbook.md) frontend ClusterIP 10.51.242.136 109.197.92.229 80:32372/TCP 1m

### candidate_id: 80ad72ab6efd3718

Term: `10 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/scheduling-eviction/scheduler-perf-tuning.md) linear formula that yields 50% for a 100-node cluster and yields 10%
[m2] (concepts/scheduling-eviction/scheduler-perf-tuning.md) percentage to anything below 10%, unless the scheduler's throughput is critical
[m3] (concepts/workloads/controllers/deployment.md) or a percentage of desired Pods (for example, 10%).
[m4] (concepts/workloads/controllers/deployment.md) percentage of desired Pods (for example, 10%).
[m5] (tasks/administer-cluster/out-of-resource.md) * Operator wants to reserve 10% of memory capacity for system daemons (kernel, `kubelet`, etc.)
[m6] (tasks/run-application/configure-pdb.md) - Concern: don't reduce serving capacity by more than 10%.
[m7] (tasks/run-application/horizontal-pod-autoscale.md) of replicas is 72, 10% of the pods is 7.2 but the number is rounded up to 8.
[m8] (tasks/run-application/horizontal-pod-autoscale.md) allows at most 10% of the current replicas to be scaled down in one minute.
[m9] (tasks/run-application/horizontal-pod-autoscale.md) To limit the rate at which pods are removed by the HPA to 10% per minute, the

### candidate_id: 40d0be7d98e4aa51

Term: `10 minutes`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/storage/volumes.md) It defaults to 1 hour and must be at least 10 minutes (600 seconds).
[m2] (concepts/workloads/controllers/deployment.md) lack of progress for a Deployment after 10 minutes:
[m3] (concepts/workloads/pods/pod-lifecycle.md) Once a container has executed for 10 minutes
[m4] (tasks/debug-application-cluster/resource-metrics-pipeline.md) given node 10 minutes ago.

### candidate_id: 790b6eeaabbeb0d7

Term: `10 replicas`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) For example, you are running a Deployment with 10 replicas, [maxSurge]()=3, and [maxUnavailable]()=2.
[m2] (concepts/workloads/controllers/deployment.md) * Ensure that the 10 replicas in your Deployment are running.
[m3] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) The following command will create a Horizontal Pod Autoscaler that maintains between 1 and 10 replicas of the Pods
[m4] (tasks/run-application/horizontal-pod-autoscale.md) For instance if there are 80 replicas and the target has to be scaled down to 10 replicas

### candidate_id: 8d8edab8effa2203

Term: `10 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/extend-kubernetes/api-extension/custom-resources.md) - High bandwidth access (10s of requests per second sustained) needed.
[m2] (concepts/workloads/controllers/job.md) It takes around 10s to complete.
[m3] (concepts/workloads/controllers/job.md) exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.
[m4] (concepts/workloads/pods/pod-lifecycle.md) in a Pod exit, the kubelet restarts them with an exponential back-off delay (10s, 20s,
[m5] (tasks/administer-cluster/change-pv-reclaim-policy.md) pvc-b6efd8da-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Delete Bound default/claim1 manual 10s
[m6] (tasks/administer-cluster/highly-available-master.md) Lease every `IdentityLeaseRenewIntervalSeconds` (defaults to 10s).
[m7] (tasks/administer-cluster/namespaces.md) cattle 5/5 5 5 10s
[m8] (tasks/administer-cluster/nodelocaldns.md) * Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout).

### candidate_id: f51c513558e0487e

Term: `10 seconds`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/architecture/nodes.md) - The kubelet creates and then updates its Lease object every 10 seconds
[m2] (concepts/architecture/nodes.md) from more than 1 node per 10 seconds.
[m3] (concepts/architecture/nodes.md) During the shutdown, the first 20 (30-10) seconds would be reserved for gracefully terminating normal pods, and the last 10 seconds would be reserved for terminating [critical pods]().
[m4] (concepts/containers/container-lifecycle-hooks.md) takes 55 seconds to complete, and the Container takes 10 seconds to stop
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) Default timeout for a webhook call is 10 seconds for webhooks registered created using `admissionregistration.k8s.io/v1`,
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) Admission webhooks created using `admissionregistration.k8s.io/v1` default timeouts to 10 seconds.
[m7] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) For the first 10 seconds that the container is alive, the `/healthz` handler
[m8] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) But after 10 seconds, the health
[m9] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) After 10 seconds, view Pod events to verify that liveness probes have failed and
[m10] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) The kubelet will continue to run this check every 10
[m11] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Default to 10
[m12] (tasks/debug-application-cluster/determine-reason-pod-failure.md) container sleeps for 10 seconds and then writes "Sleep expired" to
[m13] (tutorials/services/source-ip.md) about 10 seconds for the 2 nodes without endpoints to fail health checks,

### candidate_id: 7edd966bd505ce9e

Term: `100 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/scheduling-eviction/resource-bin-packing.md) `utilization` 100%, thus enabling bin packing behavior.
[m2] (reference/kubectl/kubectl.md) <table style="width: 100%; table-layout: fixed;">
[m3] (tasks/run-application/configure-pdb.md) If you set `maxUnavailable` to 0% or 0, or you set `minAvailable` to 100% or the number of replicas,
[m4] (tasks/run-application/horizontal-pod-autoscale.md) conservatively, assuming those pods were consuming 100% of the desired
[m5] (tasks/run-application/horizontal-pod-autoscale.md) for scaling down which allows a 100% of the currently running replicas to be removed which
[m6] (tasks/run-application/horizontal-pod-autoscale.md) There are 2 policies where 4 pods or a 100% of the currently

### candidate_id: 876e98c481ef773f

Term: `100 MiB`  
Kind: quantity/quantity

Sentences:

[m1] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) memory request of 100 MiB and a memory limit of 800 MiB.
[m2] (tasks/configure-pod-container/assign-memory-resource.md) request of 100 MiB and a memory limit of 200 MiB.
[m3] (tasks/configure-pod-container/assign-memory-resource.md) The output shows that the one Container in the Pod has a memory request of 100 MiB
[m4] (tasks/configure-pod-container/assign-memory-resource.md) This is greater than the Pod's 100 MiB request, but within the
[m5] (tasks/configure-pod-container/assign-memory-resource.md) memory request of 50 MiB and a memory limit of 100 MiB:
[m6] (tasks/configure-pod-container/assign-memory-resource.md) will attempt to allocate 250 MiB of memory, which is well above the 100 MiB limit.
[m7] (tasks/configure-pod-container/quality-service-pod.md) and a memory request of 100 MiB.

### candidate_id: f9519b148177f96c

Term: `100 m`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/policy/limit-range.md) - In a 2 node cluster with a capacity of 8 GiB RAM and 16 cores, constrain Pods in a namespace to request 100m of CPU with a max limit of 500m for CPU and request 200Mi for Memory with a max limit of 600Mi for Memory.
[m2] (setup/release/notes.md) - Kubeadm: make etcd pod request 100m CPU, 100Mi memory and 100Mi ephemeral_storage by default ([#94479](), [@knight42]()) [SIG Cluster Lifecycle]
[m3] (setup/release/notes.md) - Kubeadm: make etcd pod request 100m CPU, 100Mi memory and 100Mi ephemeral_storage by default ([#94479](), [@knight42]()) [SIG Cluster Lifecycle]
[m4] (tasks/administer-cluster/reserve-compute-resources.md) - **Kubelet Flag**: `--kube-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
[m5] (tasks/administer-cluster/reserve-compute-resources.md) - **Kubelet Flag**: `--system-reserved=[cpu=100m][,][memory=100Mi][,][ephemeral-storage=1Gi][,][pid=1000]`
[m6] (tasks/configure-pod-container/assign-cpu-resource.md) 100m CPU, 100 milliCPU, and 0.1 CPU are all the same.
[m7] (tasks/debug-application-cluster/events-stackdriver.md) average, approximately 100Mb RAM and 100m CPU is needed.
[m8] (tasks/debug-application-cluster/events-stackdriver.md) As mentioned earlier, 100Mb RAM and 100m CPU should be enough.

### candidate_id: 71bdb5e0b3fdb0e7

Term: `13 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) 13s 13s 1 {deployment-controller } Normal ScalingReplicaSet Scaled down replica set nginx-deployment-2035384211 to 0
[m2] (concepts/workloads/controllers/deployment.md) 13s 13s 1 {deployment-controller } Normal ScalingReplicaSet Scaled up replica set nginx-deployment-3066724191 to 1
[m3] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) nginx 1/1 Running 0 13s 10.200.0.4 worker0
[m4] (tasks/configure-pod-container/assign-pods-nodes-using-node-affinity.md) nginx 1/1 Running 0 13s 10.200.0.4 worker0
[m5] (tasks/configure-pod-container/assign-pods-nodes.md) nginx 1/1 Running 0 13s 10.200.0.4 worker0
[m6] (tasks/configure-pod-container/configure-volume-storage.md) redis 1/1 Running 0 13s
[m7] (tutorials/stateful-application/cassandra.md) cassandra 3 0 13s

### candidate_id: 72ed4f1345f90a78

Term: `2 CPUs`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) The Pod below requests 2 CPUs and 1 "example.com/foo" (an extended resource).
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) - At least 2 CPUs on the machine that you use as a control-plane node.
[m3] (setup/production-environment/tools/kubeadm/install-kubeadm.md) * 2 CPUs or more.
[m4] (tasks/configure-pod-container/assign-cpu-resource.md) The `-cpus "2"` argument tells the Container to attempt to use 2 CPUs.
[m5] (tasks/configure-pod-container/assign-cpu-resource.md) Recall that by setting `-cpu "2"`, you configured the Container to attempt to use 2 CPUs, but the Container is only being allowed to use about 1 CPU.
[m6] (tutorials/stateful-application/zookeeper.md) You will require a cluster with at least four nodes, and each node requires at least 2 CPUs and 4 GiB of memory.

### candidate_id: a0913622f30a7352

Term: `2 GB`  
Kind: quantity/quantity

Sentences:

[m1] (setup/production-environment/tools/kubeadm/install-kubeadm.md) * 2 GB or more of RAM per machine (any less will leave little room for your apps).
[m2] (setup/production-environment/windows/intro-windows-in-kubernetes.md) A best practice to avoid over-provisioning is to configure the kubelet with a system reserved memory of at least 2GB to account for Windows, Docker, and Kubernetes processes.
[m3] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) * Each Node in a cluster has 2 GB of memory.
[m4] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) more than 2 GB of memory, because no Node in the cluster can support the request.

### candidate_id: 28fe9fca445d25cc

Term: `2 GiB`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) Each Container has a request of 2GiB of local ephemeral storage.
[m2] (concepts/policy/resource-quotas.md) let B use 10GiB and 4 cores, and hold 2GiB and 2 cores in reserve for future allocation.
[m3] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) - 2 GiB or more of RAM per machine--any less leaves little room for your
[m4] (tasks/administer-cluster/manage-resources/memory-constraint-namespace.md) If you happen to be using Nodes with 2 GiB of memory, then you probably have
[m5] (tasks/administer-cluster/manage-resources/memory-default-namespace.md) Each node in your cluster must have at least 2 GiB of memory.
[m6] (tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md) * The memory limit total for all Containers must not exceed 2 GiB.

### candidate_id: bd759df598191d3b

Term: `2 m`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) Normal ScalingReplicaSet 2m deployment-controller Scaled up replica set nginx-deployment-2035384211 to 3
[m2] (concepts/workloads/controllers/deployment.md) nginx-2142116321 3 3 3 2m
[m3] (concepts/workloads/controllers/deployment.md) nginx-2142116321 2 2 2 2m
[m4] (concepts/workloads/controllers/deployment.md) nginx-2142116321 1 2 2 2m
[m5] (concepts/workloads/controllers/deployment.md) nginx-2142116321 1 1 1 2m
[m6] (concepts/workloads/controllers/deployment.md) nginx-2142116321 0 1 1 2m
[m7] (concepts/workloads/controllers/deployment.md) nginx-2142116321 0 0 0 2m
[m8] (reference/kubectl/kubectl.md) 1s, 2m, 3h).
[m9] (tasks/access-application-cluster/ingress-minikube.md) kube-dns-6dcb57bcc8-n4xd4 3/3 Running 0 2m
[m10] (tasks/access-application-cluster/ingress-minikube.md) kubernetes-dashboard-5498ccf677-b8p5h 1/1 Running 0 2m
[m11] (tasks/access-application-cluster/ingress-minikube.md) storage-provisioner 1/1 Running 0 2m
[m12] (tasks/administer-cluster/namespaces.md) snowflake 2/2 2 2 2m
[m13] (tasks/administer-cluster/namespaces.md) snowflake-3968820950-9dgr8 1/1 Running 0 2m
[m14] (tasks/administer-cluster/namespaces.md) snowflake-3968820950-vgc4n 1/1 Running 0 2m
[m15] (tasks/run-application/run-stateless-application-deployment.md) nginx-deployment-148880595-fxcez 1/1 Running 0 2m
[m16] (tasks/run-application/run-stateless-application-deployment.md) nginx-deployment-148880595-rwovn 1/1 Running 0 2m
[m17] (tutorials/stateless-application/guestbook.md) kubernetes ClusterIP 10.0.0.1 <none> 443/TCP 2m
[m18] (tutorials/stateless-application/guestbook.md) redis-master ClusterIP 10.0.0.151 <none> 6379/TCP 2m

### candidate_id: 6a4a6b4cf3f5ed08

Term: `20 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) nginx-3926361531 3 3 3 20s
[m2] (concepts/workloads/controllers/job.md) exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.
[m3] (concepts/workloads/pods/pod-lifecycle.md) in a Pod exit, the kubelet restarts them with an exponential back-off delay (10s, 20s,

### candidate_id: 7f02777f00693425

Term: `200 MiB`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/scheduling-eviction/pod-overhead.md) The total container requests are 2000m CPU and 200MiB of memory:
[m2] (tasks/configure-pod-container/assign-memory-resource.md) request of 100 MiB and a memory limit of 200 MiB.
[m3] (tasks/configure-pod-container/assign-memory-resource.md) and a memory limit of 200 MiB.
[m4] (tasks/configure-pod-container/assign-memory-resource.md) Pod's 200 MiB limit.
[m5] (tasks/configure-pod-container/quality-service-pod.md) memory request, both equal to 200 MiB.
[m6] (tasks/configure-pod-container/quality-service-pod.md) The Container has a memory limit of 200 MiB
[m7] (tasks/configure-pod-container/quality-service-pod.md) request of 200 MiB.

### candidate_id: 86def7428f6b197f

Term: `24 hours`  
Kind: quantity/quantity

Sentences:

[m1] (reference/setup-tools/kubeadm/implementation-details.md) The token has a limited validity, default 24 hours (the interval may be changed with the `—token-ttl` flag)
[m2] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) By default, tokens expire after 24 hours.
[m3] (tasks/configure-pod-container/configure-service-account.md) Kubelet proactively rotates the token if it is older than 80% of its total TTL, or if the token is older than 24 hours.

### candidate_id: 1155b0e117aaf499

Term: `3 replicas`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) with 3 replicas (so the old and new revisions can coexist):
[m2] (concepts/scheduling-eviction/assign-pod-node.md) As you can see, all the 3 replicas of the `web-server` are automatically co-located with the cache as expected.
[m3] (concepts/services-networking/service.md) 3 replicas.
[m4] (concepts/workloads/controllers/deployment.md) up to 3 replicas, as well as scaling down the old ReplicaSet to 0 replicas.
[m5] (concepts/workloads/controllers/deployment.md) NewReplicaSet: nginx-deployment-1564180365 (3/3 replicas created)
[m6] (concepts/workloads/controllers/deployment.md) and scaled it up to 3 replicas directly.
[m7] (concepts/workloads/controllers/deployment.md) but then update the Deployment to create 5 replicas of `nginx:1.16.1`, when only 3
[m8] (concepts/workloads/controllers/deployment.md) OldReplicaSets: nginx-deployment-1564180365 (3/3 replicas created)
[m9] (concepts/workloads/controllers/deployment.md) NewReplicaSet: nginx-deployment-c4747d96c (3/3 replicas created)
[m10] (concepts/workloads/controllers/deployment.md) In our example above, 3 replicas are added to the old ReplicaSet and 2 replicas are added to the
[m11] (concepts/workloads/controllers/statefulset.md) * The StatefulSet, named `web`, has a Spec that indicates that 3 replicas of the nginx container will be launched in unique Pods.
[m12] (concepts/workloads/pods/disruptions.md) One of them has 3 replicas initially called
[m13] (setup/best-practices/multiple-zones.md) 3 replicas of a StatefulSet are all running in different zones to each
[m14] (tasks/debug-application-cluster/debug-application.md) For example, if your Service is for an nginx container with 3 replicas, you would expect to see three different
[m15] (tasks/debug-application-cluster/debug-service.md) Let's scale the deployment to 3 replicas.

### candidate_id: a3d284274024a5ef

Term: `30 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/pods/pod-lifecycle.md) `periodSeconds` is 30s.
[m2] (tasks/administer-cluster/ip-masq-agent.md) For example: '30s', where 's' means seconds, 'ms' means milliseconds, etc...
[m3] (tasks/administer-cluster/nodelocaldns.md) * Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout).

### candidate_id: 86a681c8352a0d56

Term: `30 seconds`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/architecture/nodes.md) For example, if `ShutdownGracePeriod=30s`, and `ShutdownGracePeriodCriticalPods=10s`, kubelet will delay the node shutdown by 30 seconds.
[m2] (concepts/configuration/pod-priority-preemption.md) period, which is by default 30 seconds.
[m3] (concepts/workloads/controllers/statefulset.md) - Decrease the time of caching in your Kubernetes DNS provider (typically this means editing the config map for CoreDNS, which currently caches for 30 seconds).
[m4] (concepts/workloads/pods/pod-lifecycle.md) (30 seconds).
[m5] (concepts/workloads/pods/pod-lifecycle.md) By default, all deletes are graceful within 30 seconds.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) and 30 seconds for webhooks created using `admissionregistration.k8s.io/v1beta1`.
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) The timeout value must be between 1 and 30 seconds.
[m8] (reference/access-authn-authz/extensible-admission-controllers.md) Admission webhooks created using `admissionregistration.k8s.io/v1` default timeouts to 30 seconds.
[m9] (tasks/administer-cluster/nodelocaldns.md) TCP conntrack entries will be removed on connection close in contrast with UDP entries that have to timeout ([default]() `nf_conntrack_udp_timeout` is 30 seconds)
[m10] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) For the first 30 seconds of the container's life, there is a `/tmp/healthy` file.
[m11] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) So during the first 30 seconds, the command `cat /tmp/healthy` returns a success
[m12] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) After 30 seconds, `cat /tmp/healthy` returns a failure code.
[m13] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Within 30 seconds, view the Pod events:
[m14] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Wait another 30 seconds, and verify that the container has been restarted:
[m15] (tasks/run-application/horizontal-pod-autoscale.md) This value is configured with the `--horizontal-pod-autoscaler-initial-readiness-delay` flag, and its default is 30

### candidate_id: 337c82f5f47c1050

Term: `40 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/architecture/nodes.md) (The default timeouts are 40s to start reporting
[m2] (concepts/workloads/controllers/job.md) exponential back-off delay (10s, 20s, 40s ...) capped at six minutes.
[m3] (concepts/workloads/pods/pod-lifecycle.md) 40s, …), that is capped at five minutes.
[m4] (reference/setup-tools/kubeadm/implementation-details.md) `localhost:10255/healthz/syncloop` (kubelet readiness) don't return `ok` within 40s and 60s respectively.
[m5] (tasks/administer-cluster/change-pv-reclaim-policy.md) pvc-b6efd8da-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Delete Bound default/claim1 manual 40s
[m6] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) wordpress-mysql-1894417608-x5dzt 1/1 Running 0 40s

### candidate_id: 769c8fbd2acf46cd

Term: `5 minutes`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/architecture/nodes.md) for `NodeStatus` updates is 5 minutes (much longer than the 40 second default
[m2] (concepts/scheduling-eviction/taint-and-toleration.md) Nodes for 5 minutes after one of these problems is detected.
[m3] (reference/access-authn-authz/admission-controllers.md) The default value for `default-not-ready-toleration-seconds` and `default-unreachable-toleration-seconds` is 5 minutes.
[m4] (reference/using-api/api-concepts.md) Clusters using etcd3 preserve changes in the last 5 minutes by default.
[m5] (reference/using-api/api-concepts.md) Like a watch operation, a `continue` token will expire after a short amount of time (by default 5 minutes) and return a `410 Gone` if more results cannot be returned.
[m6] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) Thanks to the startup probe, the application will have a maximum of 5 minutes
[m7] (tasks/configure-pod-container/configure-service-account.md) once every 5 minutes) is sufficient for most use cases.
[m8] (tasks/run-application/horizontal-pod-autoscale.md) default is 5 minutes.
[m9] (tasks/run-application/horizontal-pod-autoscale.md) This value can be configured using the `--horizontal-pod-autoscaler-downscale-stabilization` flag, which defaults to 5 minutes.
[m10] (tasks/run-application/horizontal-pod-autoscale.md) The default value is 5 minutes (`5m0s`).
[m11] (tasks/run-application/horizontal-pod-autoscale.md) In above example all desired states from the past 5 minutes will be considered.

### candidate_id: d795a72ced4e5a40

Term: `5 seconds`  
Kind: quantity/quantity

Sentences:

[m1] (setup/production-environment/windows/intro-windows-in-kubernetes.md) The behavior today is that the ENTRYPOINT process is sent CTRL_SHUTDOWN_EVENT, then Windows waits 5 seconds by default, and finally shuts down all processes using the normal Windows shutdown behavior.
[m2] (tasks/administer-cluster/dns-custom-nameservers.md) In this extended syntax `lameduck` will make the process unhealthy then wait for 5 seconds before the process is shut down.
[m3] (tasks/administer-cluster/dns-custom-nameservers.md) The default is 5 seconds.
[m4] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) probe every 5 seconds.
[m5] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) should wait 5 seconds before performing the first probe.
[m6] (tasks/configure-pod-container/configure-liveness-readiness-startup-probes.md) first readiness probe 5 seconds after the container starts.
[m7] (tasks/debug-application-cluster/audit.md) 5 seconds to write events, you should set the buffer size to hold up to 5 seconds of events;
[m8] (tasks/debug-application-cluster/logging-elasticsearch-kibana.md) You can set the refresh interval to 5 seconds to have the logs

### candidate_id: f8ff1824a164998c

Term: `50 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/overview/kubernetes-api.md) <th style="min-width: 50%;">Possible values</th>
[m2] (concepts/scheduling-eviction/scheduler-perf-tuning.md) linear formula that yields 50% for a 100-node cluster and yields 10%
[m3] (concepts/scheduling-eviction/scheduler-perf-tuning.md) Below is an example configuration that sets `percentageOfNodesToScore` to 50%.
[m4] (concepts/storage/volumes.md) backed volumes are sized to 50% of the memory on a Linux host.
[m5] (tasks/run-application/configure-pdb.md) For instance, if you set `maxUnavailable` to `"50%"`, then only 50% of the Pods can be unavailable during a
[m6] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) (via the deployment) to maintain an average CPU utilization across all Pods of 50%
[m7] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) 50% of its requested CPU, serving 1000 packets per second, and that all pods behind the main-route

### candidate_id: 28566b889520ccf7

Term: `6 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) nginx-deployment-1564180365 3 3 3 6s
[m2] (concepts/workloads/controllers/deployment.md) nginx-deployment-3066724191 1 1 0 6s
[m3] (concepts/workloads/controllers/deployment.md) nginx-deployment-3066724191-08mng 0/1 ImagePullBackOff 0 6s
[m4] (concepts/workloads/controllers/deployment.md) nginx-3926361531 2 2 0 6s
[m5] (tasks/administer-cluster/change-pv-reclaim-policy.md) pvc-b95650f8-b7b5-11e6-9d58-0ed433a7dd94 4Gi RWO Delete Bound default/claim2 manual 6s
[m6] (tutorials/stateless-application/guestbook.md) redis-slave-2005841000-fpvqc 0/1 ContainerCreating 0 6s
[m7] (tutorials/stateless-application/guestbook.md) redis-slave-2005841000-phfv9 0/1 ContainerCreating 0 6s
[m8] (tutorials/stateless-application/guestbook.md) redis-slave ClusterIP 10.0.0.223 <none> 6379/TCP 6s
[m9] (tutorials/stateless-application/guestbook.md) frontend NodePort 10.0.0.112 <none> 80:31323/TCP 6s

### candidate_id: 2ba4e675670cb67a

Term: `63 characters`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/overview/working-with-objects/annotations.md) The name segment is required and must be 63 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between.
[m2] (concepts/overview/working-with-objects/labels.md) The name segment is required and must be 63 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between.
[m3] (concepts/overview/working-with-objects/labels.md) Valid label values must be 63 characters or less and must be empty or begin and end with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between.
[m4] (concepts/overview/working-with-objects/names.md) - contain at most 63 characters
[m5] (concepts/workloads/controllers/cron-jobs.md) maximum length of a Job name is no more than 63 characters.

### candidate_id: fa24667576f9ec20

Term: `75 %`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) it ensures that at least 75% of the desired number of Pods are up (25% max unavailable).
[m2] (contribute/advanced.md) <img src="/images/docs/contribute/claim-host.png" width="75%" alt="Claiming the host role in Zoom" />
[m3] (contribute/participate/roles-and-responsibilities.md) <img src="/images/docs/contribute/netlify-pass.png" width="75%" alt="Netlify tests must pass before approving" />
[m4] (tasks/administer-cluster/out-of-resource.md) this issue is to set eviction thresholds at approximately 75% capacity.

### candidate_id: 5b7a91389d3b6463

Term: `9 s`  
Kind: quantity/quantity

Sentences:

[m1] (concepts/workloads/controllers/deployment.md) nginx-deployment-1989198191 5 5 0 9s
[m2] (tasks/inject-data-application/define-environment-variable-container.md) envar-demo 1/1 Running 0 9s
[m3] (tasks/inject-data-application/define-interdependent-environment-variables.md) dependent-envars-demo 1/1 Running 0 9s
[m4] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) mysql-pass-c57bb4t7mf Opaque 1 9s

### candidate_id: bd33bb082cfdd774

Term: `0.1`  
Kind: version/version

Sentences:

[m1] (concepts/architecture/nodes.md) `--node-eviction-rate` (default 0.1) per second, meaning it won't evict pods
[m2] (concepts/configuration/manage-resources-containers.md) 0.1 is the same amount of CPU on a single-core, dual-core, or 48-core machine.
[m3] (reference/access-authn-authz/admission-controllers.md) applies a 0.1 CPU requirement to all Pods in the `default` namespace.
[m4] (tasks/configure-pod-container/assign-cpu-resource.md) 100m CPU, 100 milliCPU, and 0.1 CPU are all the same.
[m5] (tasks/configure-pod-container/assign-cpu-resource.md) CPU is always requested as an absolute quantity, never as a relative quantity; 0.1 is the same
[m6] (tasks/configure-pod-container/configure-volume-storage.md) redis 1 0.1 0.1 33308 3828 ?
[m7] (tasks/run-application/horizontal-pod-autoscale.md) the `--horizontal-pod-autoscaler-tolerance` flag, which defaults to 0.1).

### candidate_id: 188e55541a7e356f

Term: `0.5`  
Kind: version/version

Sentences:

[m1] (concepts/configuration/manage-resources-containers.md) Each Container has a limit of 0.5
[m2] (concepts/configuration/manage-resources-containers.md) You can say the Pod has a request of 0.5 cpu and 128
[m3] (tasks/administer-cluster/manage-resources/cpu-default-namespace.md) the Container is given a default CPU request of 0.5 and a default
[m4] (tasks/administer-cluster/manage-resources/cpu-default-namespace.md) Notice that the Container was not assigned the default CPU request value of 0.5 cpu.
[m5] (tasks/configure-pod-container/assign-cpu-resource.md) of 0.5 CPU and a limit of 1 CPU.
[m6] (tasks/configure-pod-container/assign-cpu-resource.md) A Container that requests 0.5 CPU is guaranteed half as much

### candidate_id: 405e9fd309fb4ce1

Term: `1.0`  
Kind: version/version

Sentences:

[m1] (tasks/access-application-cluster/ingress-minikube.md) kubectl create deployment web --image=gcr.io/google-samples/hello-app:1.0
[m2] (tasks/access-application-cluster/web-ui-dashboard.md) release=1.0
[m3] (tasks/configure-pod-container/assign-cpu-resource.md) Another possible explanation for the CPU use being below 1.0 is that the Node might not have
[m4] (tasks/run-application/horizontal-pod-autoscale.md) sufficiently close to 1.0 (within a globally-configurable tolerance, from

### candidate_id: ddb47499a16e7f01

Term: `1.10`  
Kind: version/version

Sentences:

[m1] (concepts/policy/limit-range.md) LimitRange support has been enabled by default since Kubernetes 1.10.
[m2] (concepts/policy/resource-quotas.md) In addition to the resources mentioned above, in release 1.10, quota support for
[m3] (concepts/scheduling-eviction/taint-and-toleration.md) * `node.kubernetes.io/unschedulable` (1.10 or later)
[m4] (concepts/services-networking/dns-pod-service.md) | 1.10 | Beta (on by default)|
[m5] (contribute/generate-ref-docs/contribute-upstream.md) Kubernetes version 1.10, and you want to backport your change into the release-1.9 branch.
[m6] (contribute/generate-ref-docs/contribute-upstream.md) API elements that are not in 1.9, but are under development for 1.10.
[m7] (contribute/generate-ref-docs/kubectl.md) For example, suppose the master branch is being used to develop Kubernetes 1.10,
[m8] (contribute/style/hugo-shortcodes/index.md) Below is a demo of the feature state snippet, which displays the feature as stable in Kubernetes version 1.10.
[m9] (reference/access-authn-authz/admission-controllers.md) For Kubernetes version 1.10 and later, the recommended admission controllers are enabled by default (shown [here]()), so you do not need to explicitly specify them.
[m10] (reference/access-authn-authz/admission-controllers.md) `--admission-control` was deprecated in 1.10 and replaced with `--enable-admission-plugins`.
[m11] (reference/using-api/api-concepts.md) Table responses are available beginning in version 1.10 of the kube-apiserver.
[m12] (tasks/administer-cluster/coredns.md) In Kubernetes version 1.10 and later, you can also move to CoreDNS when you use `kubeadm` to upgrade
[m13] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) Kubernetes cluster at version 1.10 or later, and you must be able to communicate
[m14] (tasks/run-application/horizontal-pod-autoscale-walkthrough.md) In Kubernetes 1.10 and later, you can address this use case

### candidate_id: c73c36d2852f9d92

Term: `1.11`  
Kind: version/version

Sentences:

[m1] (concepts/policy/pod-security-policy.md) `readOnly: true`, available in Kubernetes 1.11+, must be used on **all** `allowedHostPaths`
[m2] (concepts/policy/pod-security-policy.md) of Kubernetes 1.11.
[m3] (concepts/storage/persistent-volumes.md) Expanding in-use PVCs is available as beta since Kubernetes 1.15, and as alpha since 1.11.
[m4] (concepts/storage/storage-classes.md) gcePersistentDisk | 1.11
[m5] (concepts/storage/storage-classes.md) awsElasticBlockStore | 1.11
[m6] (concepts/storage/storage-classes.md) Cinder | 1.11
[m7] (concepts/storage/storage-classes.md) glusterfs | 1.11
[m8] (concepts/storage/storage-classes.md) rbd | 1.11
[m9] (concepts/storage/storage-classes.md) Azure File | 1.11
[m10] (concepts/storage/storage-classes.md) Azure Disk | 1.11
[m11] (concepts/storage/storage-classes.md) Portworx | 1.11
[m12] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.11+, kubelets are not allowed to update or remove taints from their `Node` API object.
[m13] (reference/access-authn-authz/admission-controllers.md) Starting from 1.11, this admission controller is disabled by default.
[m14] (reference/setup-tools/kubeadm/kubeadm-init.md) In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
[m15] (tasks/access-application-cluster/configure-dns-cluster.md) In Kubernetes version 1.11 and later, CoreDNS is recommended and is installed by default with kubeadm.
[m16] (tasks/administer-cluster/coredns.md) In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
[m17] (tasks/administer-cluster/coredns.md) If you are running CoreDNS in Kubernetes version 1.11 and later, during upgrade,
[m18] (tasks/administer-cluster/coredns.md) In Kubernetes 1.11, CoreDNS has graduated to General Availability (GA)
[m19] (tasks/run-application/horizontal-pod-autoscale.md) Fetching metrics from Heapster is deprecated as of Kubernetes 1.11.

### candidate_id: d15cc256321f16cf

Term: `1.13`  
Kind: version/version

Sentences:

[m1] (concepts/storage/storage-classes.md) FlexVolume | 1.13
[m2] (concepts/workloads/controllers/daemonset.md) | `node.kubernetes.io/not-ready` | NoExecute | 1.13+ | DaemonSet pods will not be evicted when there are node problems such as a network partition.
[m3] (concepts/workloads/controllers/daemonset.md) | `node.kubernetes.io/unreachable` | NoExecute | 1.13+ | DaemonSet pods will not be evicted when there are node problems such as a network partition.
[m4] (contribute/generate-ref-docs/contribute-upstream.md) - [Golang]() version 1.13+
[m5] (contribute/generate-ref-docs/prerequisites-ref-docs.md) - [Golang]() version 1.13+
[m6] (reference/access-authn-authz/admission-controllers.md) In Kubernetes 1.13+, the `NodeRestriction` admission plugin prevents kubelets from deleting their `Node` API object,
[m7] (tasks/administer-cluster/configure-upgrade-etcd.md) See ["kube-apiserver 1.13.x refuses to work when first etcd-server is not available"]().
[m8] (tasks/administer-cluster/coredns.md) In Kubernetes version 1.13 and later the `CoreDNS` feature gate is removed and CoreDNS
[m9] (tasks/administer-cluster/coredns.md) To install kube-dns on versions prior to 1.13, set the `CoreDNS` feature gate
[m10] (tasks/administer-cluster/coredns.md) For versions 1.13 and later, follow the guide outlined [here]().
[m11] (tasks/administer-cluster/securing-a-cluster.md) Kubernetes supports [encryption at rest](), a feature introduced in 1.7, and beta since 1.13.
[m12] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Webhook conversion is available as beta since 1.15, and as alpha since Kubernetes 1.13.
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) kubectl in previous 1.13 version.

### candidate_id: f414a5a73fc1c6b9

Term: `1.14`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/system-metrics.md) If you're upgrading from release `1.12` to `1.13`, but still depend on a metric `A` deprecated in `1.12`, you should set hidden metrics via command line: `--show-hidden-metrics=1.12` and remember to remove this metric dependency before upgrading to `1.14`
[m2] (concepts/policy/pid-limiting.md) - For historical context, read [Process ID Limiting for Stability Improvements in Kubernetes 1.14]().
[m3] (concepts/services-networking/dns-pod-service.md) | 1.14 | Stable |
[m4] (concepts/storage/storage-classes.md) CSI | 1.14 (alpha), 1.16 (beta)
[m5] (reference/access-authn-authz/extensible-admission-controllers.md) Starting in kubernetes 1.14 you
[m6] (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) (Optional) Since version 1.14, `kubeadm` tries to detect the container runtime on Linux
[m7] (setup/production-environment/windows/intro-windows-in-kubernetes.md) Kubernetes has become the defacto standard container orchestrator, and the release of Kubernetes 1.14 includes production support for scheduling Windows containers on Windows nodes in a Kubernetes cluster, enabling a vast ecosystem of Windows applications to leverage the power of Kubernetes.
[m8] (tasks/configure-pod-container/configure-pod-configmap.md) Note that `kubectl` starts to support `kustomization.yaml` since 1.14.
[m9] (tasks/configure-pod-container/configure-pod-configmap.md) `kubectl` supports `kustomization.yaml` since 1.14.
[m10] (tasks/manage-kubernetes-objects/kustomization.md) Since 1.14, Kubectl also
[m11] (tutorials/configuration/configure-redis-using-configmap.md) * The example shown on this page works with `kubectl` 1.14 and above.
[m12] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) The example shown on this page works with `kubectl` 1.14 and above.
[m13] (tutorials/stateful-application/mysql-wordpress-persistent-volume.md) Since 1.14, `kubectl` supports the management of Kubernetes objects using a kustomization file.

### candidate_id: 29b3864b367c0231

Term: `1.14.2`  
Kind: version/version

Sentences:

[m1] (concepts/cluster-administration/manage-deployment.md) Let's say you were running version 1.14.2 of nginx:
[m2] (concepts/workloads/controllers/deployment.md) [Docker Hub]() image at version 1.14.2.
[m3] (tasks/run-application/run-stateless-application-deployment.md) a Deployment that runs the nginx:1.14.2 Docker image:
[m4] (tasks/run-application/run-stateless-application-deployment.md) Image: nginx:1.14.2

### candidate_id: fe435e227e2ebcc8

Term: `1.15`  
Kind: version/version

Sentences:

[m1] (concepts/extend-kubernetes/compute-storage-net/device-plugins.md) It is enabled by default starting with Kubernetes 1.15 and is v1 since Kubernetes 1.20.
[m2] (concepts/storage/persistent-volumes.md) Expanding in-use PVCs is available as beta since Kubernetes 1.15, and as alpha since 1.11.
[m3] (reference/access-authn-authz/extensible-admission-controllers.md) # and optionally create a second stanza using only the DNS name of the service for compatibility with 1.15 API servers:
[m4] (setup/production-environment/tools/kubeadm/high-availability.md) Since kubeadm version 1.15 you can join multiple control-plane nodes in parallel.
[m5] (setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md) This is a regression introduced in kubeadm 1.15.
[m6] (setup/production-environment/windows/intro-windows-in-kubernetes.md) This was implemented in Kubernetes 1.15 by including wincat.exe in the pause infrastructure container `mcr.microsoft.com/oss/kubernetes/pause:1.4.1`.
[m7] (tasks/administer-cluster/configure-upgrade-etcd.md) To urgently fix this bug for Kubernetes 1.15 or earlier, build a custom kube-apiserver.
[m8] (tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md) Webhook conversion is available as beta since 1.15, and as alpha since Kubernetes 1.13.
[m9] (tasks/run-application/configure-pdb.md) From version 1.15 PDBs support custom controllers where the [scale subresource]() is enabled.

### candidate_id: 358926297e8bc3f4

Term: `1.16`  
Kind: version/version

Sentences:

[m1] (concepts/containers/runtime-class.md) enabled (the default, as of 1.16).
[m2] (concepts/extend-kubernetes/api-extension/custom-resources.md) Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation]() schema (GA in 1.16).
[m3] (concepts/storage/ephemeral-volumes.md) is enabled by default starting with Kubernetes 1.16.
[m4] (concepts/storage/storage-classes.md) CSI | 1.14 (alpha), 1.16 (beta)
[m5] (contribute/style/style-guide.md) Set the value of `image` to nginx:1.16.
[m6] (reference/access-authn-authz/extensible-admission-controllers.md) # If a non-443 port is used for services, it must be included in the name when configuring 1.16+ API servers.
[m7] (reference/access-authn-authz/extensible-admission-controllers.md) 8443), specify the DNS name and port of the service in 1.16+:
[m8] (reference/using-api/server-side-apply.md) A number of markers were added in Kubernetes 1.16 and 1.17, to allow API
[m9] (reference/using-api/server-side-apply.md) | 1.16 |
[m10] (setup/release/notes.md) - Stop propagating SelfLink (deprecated in 1.16) in kube-apiserver ([#94397](), [@wojtek-t]()) [SIG API Machinery and Testing]
[m11] (setup/release/notes.md) - Stop propagating SelfLink (deprecated in 1.16) in kube-apiserver ([#94397](), [@wojtek-t]()) [SIG API Machinery and Testing]
[m12] (tasks/administer-cluster/configure-upgrade-etcd.md) Which means the [etcd fix in kube-apiserver]() is only available from Kubernetes 1.16.
[m13] (tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md) Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`

