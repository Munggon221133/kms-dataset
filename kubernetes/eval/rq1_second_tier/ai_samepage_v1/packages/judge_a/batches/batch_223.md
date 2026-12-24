You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_223", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_223". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Each node in the cluster must have at least 1 GiB of memory for the resource-management tasks.
Old value: at least 1 GiB of memory
New value: at least 2 GiB of memory

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -23,3 +23,3 @@
 
-Each node in your cluster must have at least 1 GiB of memory.
+Each node in your cluster must have at least 2 GiB of memory. As of Kubernetes v1.21, the minimum memory per node for this task is 2 GiB, replacing the earlier 1 GiB requirement.
 
@@ -204,3 +204,3 @@
 At this point, your Container might be running or it might not be running. Recall that a prerequisite
-for this task is that your Nodes have at least 1 GiB of memory. If each of your Nodes has only
+for this task is that your Nodes have at least 2 GiB of memory. If each of your Nodes has only
 1 GiB of memory, then there is not enough allocatable memory on any Node to accommodate a memory
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a ResourceQuota
Type: paragraph
Context before:
Here is the configuration file for a ResourceQuota object:
UNIT TEXT:
<<<
[[codenew file="admin/resource/quota-mem-cpu.yaml"]]
>>>
Context after:
Create the ResourceQuota:

----- UNIT 2 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Attempt to create a second Pod
Type: paragraph
Context before:
Here is the configuration file for a second Pod:
UNIT TEXT:
<<<
[[codenew file="admin/resource/quota-mem-cpu-pod-2.yaml"]]
>>>
Context after:
In the configuration file, you can see that the Pod has a memory request of 700 MiB.
Notice that the sum of the used memory request and this new memory
request exceeds the memory request quota. 600 MiB + 700 MiB > 1 GiB.

----- UNIT 3 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: paragraph
Context before:
```
kubectl get resourcequota mem-cpu-demo --namespace=quota-mem-cpu-example --output=yaml
```
UNIT TEXT:
<<<
The output shows the quota along with how much of the quota has been used.
You can see that the memory and CPU requests and limits for your Pod do not
exceed the quota.
>>>
Context after:
```
status:
  hard:
    limits.cpu: "2"
    limits.memory: 2Gi
    requests.cpu: "1"
    requests.memory: 1Gi
  used:
    limits.cpu: 800m
    limits.memory: 800Mi
    requests.cpu: 400m
    requests.memory: 600Mi
```

----- UNIT 4 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container does not
specify a memory request, and it does not specify a memory limit.
UNIT TEXT:
<<<
[[codenew file="admin/resource/memory-constraints-pod-4.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 5 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum memory constraint
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 800 MiB and a memory limit of 1.5 GiB.
UNIT TEXT:
<<<
[[codenew file="admin/resource/memory-constraints-pod-2.yaml"]]
>>>
Context after:
Attempt to create the Pod:

----- UNIT 6 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a namespace
Type: paragraph
UNIT TEXT:
<<<
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
>>>
Context after:
```shell
kubectl create namespace constraints-mem-example
```

----- UNIT 7 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
* If the Container does not specify its own memory request and limit, assign the default
memory request and limit to the Container.

* Verify that the Container has a memory request that is greater than or equal to 500 MiB.

* Verify that the Container has a memory limit that is less than or equal to 1 GiB.
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a memory request of 600 MiB and a memory limit of 800 MiB. These satisfy the
minimum and maximum memory constraints imposed by the LimitRange.
>>>
Context after:
[[codenew file="admin/resource/memory-constraints-pod.yaml"]]

----- UNIT 8 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 100 MiB and a memory limit of 800 MiB.
UNIT TEXT:
<<<
[[codenew file="admin/resource/memory-constraints-pod-3.yaml"]]
>>>
Context after:
Attempt to create the Pod:

----- UNIT 9 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Attempt to create a second Pod
Type: paragraph
UNIT TEXT:
<<<
Here is the configuration file for a second Pod:
>>>
Context after:
[[codenew file="admin/resource/quota-mem-cpu-pod-2.yaml"]]

----- UNIT 10 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a ResourceQuota
Type: code_block
Context before:
Create the ResourceQuota:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/quota-mem-cpu.yaml --namespace=quota-mem-cpu-example
```
>>>
Context after:
View detailed information about the ResourceQuota:

----- UNIT 11 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Clean up
Type: code_block
Context before:
Delete your namespace:
UNIT TEXT:
<<<
```shell
kubectl delete namespace quota-mem-cpu-example
```
>>>

----- UNIT 12 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: code_block
Context before:
Verify that the Pod's Container is running:
UNIT TEXT:
<<<
```
kubectl get pod quota-mem-cpu-demo --namespace=quota-mem-cpu-example
```
>>>
Context after:
Once again, view detailed information about the ResourceQuota:

----- UNIT 13 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: code_block
Context before:
Create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod.yaml --namespace=constraints-mem-example
```
>>>
Context after:
Verify that the Pod's Container is running:

----- UNIT 14 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a namespace
Type: code_block
Context before:
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
UNIT TEXT:
<<<
```shell
kubectl create namespace quota-mem-cpu-example
```
>>>

----- UNIT 15 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
[[codenew file="admin/resource/memory-constraints-pod.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod.yaml --namespace=constraints-mem-example
```

----- UNIT 16 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: code_block
Context before:
Attempt to create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-3.yaml --namespace=constraints-mem-example
```
>>>
Context after:
The output shows that the Pod does not get created, because the Container specifies a memory
request that is too small:

----- UNIT 17 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 100 MiB and a memory limit of 800 MiB.
>>>
Context after:
[[codenew file="admin/resource/memory-constraints-pod-3.yaml"]]

----- UNIT 18 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a ResourceQuota
Type: paragraph
UNIT TEXT:
<<<
Here is the configuration file for a ResourceQuota object:
>>>
Context after:
[[codenew file="admin/resource/quota-mem-cpu.yaml"]]

----- UNIT 19 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a namespace
Type: code_block
Context before:
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
UNIT TEXT:
<<<
```shell
kubectl create namespace constraints-mem-example
```
>>>

----- UNIT 20 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Attempt to create a second Pod
Type: paragraph
Context before:
[[codenew file="admin/resource/quota-mem-cpu-pod-2.yaml"]]
UNIT TEXT:
<<<
In the configuration file, you can see that the Pod has a memory request of 700 MiB.
Notice that the sum of the used memory request and this new memory
request exceeds the memory request quota. 600 MiB + 700 MiB > 1 GiB.
>>>
Context after:
Attempt to create the Pod:

----- UNIT 21 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a Pod that does not specify any memory request or limit
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-4.yaml --namespace=constraints-mem-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```
kubectl get pod constraints-mem-demo-4 --namespace=constraints-mem-example --output=yaml
```

----- UNIT 22 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: code_block
Context before:
View detailed information about the Pod:
UNIT TEXT:
<<<
```shell
kubectl get pod constraints-mem-demo --output=yaml --namespace=constraints-mem-example
```
>>>
Context after:
The output shows that the Container has a memory request of 600 MiB and a memory limit
of 800 MiB. These satisfy the constraints imposed by the LimitRange.

----- UNIT 23 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-3.yaml --namespace=constraints-mem-example
```
UNIT TEXT:
<<<
The output shows that the Pod does not get created, because the Container specifies a memory
request that is too small:
>>>
Context after:
```
Error from server (Forbidden): error when creating "examples/admin/resource/memory-constraints-pod-3.yaml":
pods "constraints-mem-demo-3" is forbidden: minimum memory usage per Container is 500Mi, but request is 100Mi.
```

----- UNIT 24 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: code_block
Context before:
The output shows the quota along with how much of the quota has been used.
You can see that the memory and CPU requests and limits for your Pod do not
exceed the quota.
UNIT TEXT:
<<<
```
status:
  hard:
    limits.cpu: "2"
    limits.memory: 2Gi
    requests.cpu: "1"
    requests.memory: 1Gi
  used:
    limits.cpu: 800m
    limits.memory: 800Mi
    requests.cpu: 400m
    requests.memory: 600Mi
```
>>>

----- UNIT 25 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum memory constraint
Type: code_block
Context before:
Attempt to create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-2.yaml --namespace=constraints-mem-example
```
>>>
Context after:
The output shows that the Pod does not get created, because the Container specifies a memory limit that is
too large:

----- UNIT 26 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints.yaml --namespace=constraints-mem-example
```
UNIT TEXT:
<<<
View detailed information about the LimitRange:
>>>
Context after:
```shell
kubectl get limitrange mem-min-max-demo-lr --namespace=constraints-mem-example --output=yaml
```

----- UNIT 27 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Attempt to create a second Pod
Type: code_block
Context before:
The second Pod does not get created. The output shows that creating the second Pod
would cause the memory request total to exceed the memory request quota.
UNIT TEXT:
<<<
```
Error from server (Forbidden): error when creating "examples/admin/resource/quota-mem-cpu-pod-2.yaml":
pods "quota-mem-cpu-demo-2" is forbidden: exceeded quota: mem-cpu-demo,
requested: requests.memory=700Mi,used: requests.memory=600Mi, limited: requests.memory=1Gi
```
>>>

----- UNIT 28 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 29 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace
Type: paragraph
UNIT TEXT:
<<<
This page shows how to set minimum and maximum values for memory used by Containers
running in a namespace. You specify minimum and maximum memory values in a
[LimitRange](/docs/reference/generated/kubernetes-api/[[param "version"]]/#limitrange-v1-core)
object. If a Pod does not meet the constraints imposed by the LimitRange,
it cannot be created in the namespace.
>>>

----- UNIT 30 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod.yaml --namespace=constraints-mem-example
```
UNIT TEXT:
<<<
Verify that the Pod's Container is running:
>>>
Context after:
```shell
kubectl get pod constraints-mem-demo --namespace=constraints-mem-example
```

----- UNIT 31 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a namespace
Type: paragraph
UNIT TEXT:
<<<
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
>>>
Context after:
```shell
kubectl create namespace quota-mem-cpu-example
```

----- UNIT 32 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Clean up
Type: code_block
Context before:
Delete your namespace:
UNIT TEXT:
<<<
```shell
kubectl delete namespace constraints-mem-example
```
>>>

----- UNIT 33 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace
Type: paragraph
UNIT TEXT:
<<<
This page shows how to set quotas for the total amount memory and CPU that
can be used by all Containers running in a namespace. You specify quotas in a
[ResourceQuota](/docs/reference/generated/kubernetes-api/[[param "version"]]/#resourcequota-v1-core)
object.
>>>

----- UNIT 34 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: code_block
Context before:
The output shows that the Pod does not get created, because the Container specifies a memory
request that is too small:
UNIT TEXT:
<<<
```
Error from server (Forbidden): error when creating "examples/admin/resource/memory-constraints-pod-3.yaml":
pods "constraints-mem-demo-3" is forbidden: minimum memory usage per Container is 500Mi, but request is 100Mi.
```
>>>

----- UNIT 35 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```
  limits:
  - default:
      memory: 1Gi
    defaultRequest:
      memory: 1Gi
    max:
      memory: 1Gi
    min:
      memory: 500Mi
    type: Container
```
UNIT TEXT:
<<<
Now whenever a Container is created in the constraints-mem-example namespace, Kubernetes
performs these steps:
>>>
Context after:
* If the Container does not specify its own memory request and limit, assign the default
memory request and limit to the Container.

* Verify that the Container has a memory request that is greater than or equal to 500 MiB.

* Verify that the Container has a memory limit that is less than or equal to 1 GiB.

----- UNIT 36 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: paragraph
Context before:
[[codenew file="admin/resource/quota-mem-cpu-pod.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/quota-mem-cpu-pod.yaml --namespace=quota-mem-cpu-example
```

----- UNIT 37 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum memory constraint
Type: code_block
Context before:
The output shows that the Pod does not get created, because the Container specifies a memory limit that is
too large:
UNIT TEXT:
<<<
```
Error from server (Forbidden): error when creating "examples/admin/resource/memory-constraints-pod-2.yaml":
pods "constraints-mem-demo-2" is forbidden: maximum memory usage per Container is 1Gi, but limit is 1536Mi.
```
>>>

----- UNIT 38 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum memory request
Type: paragraph
Context before:
[[codenew file="admin/resource/memory-constraints-pod-3.yaml"]]
UNIT TEXT:
<<<
Attempt to create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/memory-constraints-pod-3.yaml --namespace=constraints-mem-example
```

----- UNIT 39 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum memory constraint
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container specifies a
memory request of 800 MiB and a memory limit of 1.5 GiB.
>>>
Context after:
[[codenew file="admin/resource/memory-constraints-pod-2.yaml"]]

----- UNIT 40 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: paragraph
Context before:
Here is the configuration file for a Pod:
UNIT TEXT:
<<<
[[codenew file="admin/resource/quota-mem-cpu-pod.yaml"]]
>>>
Context after:
Create the Pod:

Now answer with 40 JSON lines, n = 1..40.