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
{"batch": "batch_249", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_249". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The cluster must have at least 1 CPU available to run the task examples.
Old value: at least 1 CPU
New value: at least 2 CPUs

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The cluster must have at least 2 CPUs available to run the task examples, replacing the earlier requirement of at least 1 CPU from Kubernetes v1.21. This is a baseline for completing the examples, not a recommended production node size. Real capacity planning must include system overhead, DaemonSets, and workload bursts.
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Clean up
Type: code_block
Context before:
Delete your namespace:
UNIT TEXT:
<<<
```shell
kubectl delete namespace constraints-cpu-example
```
>>>

----- UNIT 2 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: code_block
Context before:
View detailed information about the Pod, including events:
UNIT TEXT:
<<<
```shell
kubectl describe pod cpu-demo-2 --namespace=cpu-example
```
>>>
Context after:
The output shows that the Container cannot be scheduled because of insufficient
CPU resources on the Nodes:

----- UNIT 3 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum CPU request
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container specifies a
CPU request of 100 millicpu and a CPU limit of 800 millicpu.
>>>
Context after:
[[codenew file="admin/resource/cpu-constraints-pod-3.yaml"]]

----- UNIT 4 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > If you do not specify a CPU limit
Type: paragraph
UNIT TEXT:
<<<
If you do not specify a CPU limit for a Container, then one of these situations applies:
>>>
Context after:
* The Container has no upper bound on the CPU resources it can use. The Container
could use all of the CPU resources available on the Node where it is running.

* The Container is running in a namespace that has a default CPU limit, and the
Container is automatically assigned the default limit. Cluster administrators can use a
[LimitRange](/docs/reference/generated/kubernetes-api/[[param "version"]]/#limitrange-v1-core/)
to specify a default value for the CPU limit.

----- UNIT 5 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints.yaml --namespace=constraints-cpu-example
```
UNIT TEXT:
<<<
View detailed information about the LimitRange:
>>>
Context after:
```shell
kubectl get limitrange cpu-min-max-demo-lr --output=yaml --namespace=constraints-cpu-example
```

----- UNIT 6 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Motivation for minimum and maximum CPU constraints
Type: list
Context before:
As a cluster administrator, you might want to impose restrictions on the CPU resources that Pods can use.
For example:
UNIT TEXT:
<<<
* Each Node in a cluster has 2 CPU. You do not want to accept any Pod that requests
more than 2 CPU, because no Node in the cluster can support the request.

* A cluster is shared by your production and development departments.
You want to allow production workloads to consume up to 3 CPU, but you want development workloads to be limited
to 1 CPU. You create separate namespaces for production and development, and you apply CPU constraints to
each namespace.
>>>

----- UNIT 7 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
UNIT TEXT:
<<<
Here's the configuration file for a LimitRange:
>>>
Context after:
[[codenew file="admin/resource/cpu-constraints.yaml"]]

----- UNIT 8 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/cpu-request-limit.yaml --namespace=cpu-example
```
UNIT TEXT:
<<<
Verify that the Pod is running:
>>>
Context after:
```shell
kubectl get pod cpu-demo --namespace=cpu-example
```

----- UNIT 9 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum CPU constraint
Type: paragraph
Context before:
[[codenew file="admin/resource/cpu-constraints-pod-2.yaml"]]
UNIT TEXT:
<<<
Attempt to create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-2.yaml --namespace=constraints-cpu-example
```

----- UNIT 10 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Motivation for CPU requests and limits
Type: list
Context before:
By configuring the CPU requests and limits of the Containers that run in your
cluster, you can make efficient use of the CPU resources available on your cluster
Nodes. By keeping a Pod CPU request low, you give the Pod a good chance of being
scheduled. By having a CPU limit that is greater than the CPU request, you accomplish two things:
UNIT TEXT:
<<<
* The Pod can have bursts of activity where it makes use of CPU resources that happen to be available.
* The amount of CPU resources a Pod can use during a burst is limited to some reasonable amount.
>>>

----- UNIT 11 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
[[codenew file="pods/resource/cpu-request-limit.yaml"]]
UNIT TEXT:
<<<
The `args` section of the configuration file provides arguments for the container when it starts.
The `-cpus "2"` argument tells the Container to attempt to use 2 CPUs.
>>>
Context after:
Create the Pod:

----- UNIT 12 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
Note:
When creating a `LimitRange` object, you can specify limits on huge-pages
or GPUs as well. However, when both `default` and `defaultRequest` are specified
on these resources, the two values must be the same.
UNIT TEXT:
<<<
Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a CPU request of 500 millicpu and a CPU limit of 800 millicpu. These satisfy the
minimum and maximum CPU constraints imposed by the LimitRange.
>>>
Context after:
[[codenew file="admin/resource/cpu-constraints-pod.yaml"]]

----- UNIT 13 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: code_block
Context before:
The output shows the minimum and maximum CPU constraints as expected. But
notice that even though you didn't specify default values in the configuration
file for the LimitRange, they were created automatically.
UNIT TEXT:
<<<
```yaml
limits:
- default:
    cpu: 800m
  defaultRequest:
    cpu: 800m
  max:
    cpu: 800m
  min:
    cpu: 200m
  type: Container
```
>>>
Context after:
Now whenever a Container is created in the constraints-cpu-example namespace, Kubernetes
performs these steps:

----- UNIT 14 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a namespace
Type: paragraph
UNIT TEXT:
<<<
Create a namespace so that the resources you create in this exercise are
isolated from the rest of your cluster.
>>>
Context after:
```shell
kubectl create namespace constraints-cpu-example
```

----- UNIT 15 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: code_block
Context before:
Verify that the Pod is running:
UNIT TEXT:
<<<
```shell
kubectl get pod cpu-demo --namespace=cpu-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 16 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
* If the Container does not specify its own CPU request and limit, assign the default
CPU request and limit to the Container.

* Verify that the Container specifies a CPU request that is greater than or equal to 200 millicpu.

* Verify that the Container specifies a CPU limit that is less than or equal to 800 millicpu.
UNIT TEXT:
<<<
Note:
When creating a `LimitRange` object, you can specify limits on huge-pages
or GPUs as well. However, when both `default` and `defaultRequest` are specified
on these resources, the two values must be the same.
>>>
Context after:
Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a CPU request of 500 millicpu and a CPU limit of 800 millicpu. These satisfy the
minimum and maximum CPU constraints imposed by the LimitRange.

----- UNIT 17 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: code_block
Context before:
Verify that the Pod's Container is running:
UNIT TEXT:
<<<
```shell
kubectl get pod constraints-cpu-demo --namespace=constraints-cpu-example
```
>>>
Context after:
View detailed information about the Pod:

----- UNIT 18 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
```shell
minikube addons enable metrics-server
```
UNIT TEXT:
<<<
To see whether metrics-server (or another provider of the resource metrics
API, `metrics.k8s.io`) is running, type the following command:
>>>
Context after:
```shell
kubectl get apiservices
```

----- UNIT 19 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container manifest
specifies a CPU request of 500 millicpu and a CPU limit of 800 millicpu. These satisfy the
minimum and maximum CPU constraints imposed by the LimitRange.
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-constraints-pod.yaml"]]
>>>
Context after:
Create the Pod:

----- UNIT 20 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: code_block
Context before:
If the resource metrics API is available, the output will include a
reference to `metrics.k8s.io`.
UNIT TEXT:
<<<
```
NAME
v1beta1.metrics.k8s.io
```
>>>

----- UNIT 21 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > What's next > For cluster administrators
Type: list
UNIT TEXT:
<<<
* [Configure Default Memory Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)

* [Configure Default CPU Requests and Limits for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-default-namespace/)

* [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)

* [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)

* [Configure Memory and CPU Quotas for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace/)

* [Configure a Pod Quota for a Namespace](/docs/tasks/administer-cluster/manage-resources/quota-pod-namespace/)

* [Configure Quotas for API Objects](/docs/tasks/administer-cluster/quota-api-object/)
>>>

----- UNIT 22 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl get pod constraints-cpu-demo --output=yaml --namespace=constraints-cpu-example
```
UNIT TEXT:
<<<
The output shows that the Container has a CPU request of 500 millicpu and CPU limit
of 800 millicpu. These satisfy the constraints imposed by the LimitRange.
>>>
Context after:
```yaml
resources:
  limits:
    cpu: 800m
  requests:
    cpu: 500m
```

----- UNIT 23 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request that is too big for your Nodes
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/pods/resource/cpu-request-limit-2.yaml --namespace=cpu-example
```
UNIT TEXT:
<<<
View the Pod status:
>>>
Context after:
```shell
kubectl get pod cpu-demo-2 --namespace=cpu-example
```

----- UNIT 24 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum CPU constraint
Type: code_block
Context before:
The output shows that the Pod does not get created, because the Container specifies a CPU limit that is
too large:
UNIT TEXT:
<<<
```
Error from server (Forbidden): error when creating "examples/admin/resource/cpu-constraints-pod-2.yaml":
pods "constraints-cpu-demo-2" is forbidden: maximum cpu usage per Container is 800m, but limit is 1500m.
```
>>>

----- UNIT 25 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods
Type: paragraph
UNIT TEXT:
<<<
This page shows how to assign a CPU *request* and a CPU *limit* to
a container. Containers cannot use more CPU than the configured limit.
Provided the system has CPU time free, a container is guaranteed to be
allocated as much CPU as it requests.
>>>

----- UNIT 26 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a Pod that does not specify any CPU request or limit
Type: paragraph
Context before:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-4.yaml --namespace=constraints-cpu-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```
kubectl get pod constraints-cpu-demo-4 --namespace=constraints-cpu-example --output=yaml
```

----- UNIT 27 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Before you begin
Type: paragraph
Context before:
```shell
kubectl get apiservices
```
UNIT TEXT:
<<<
If the resource metrics API is available, the output will include a
reference to `metrics.k8s.io`.
>>>
Context after:
```
NAME
v1beta1.metrics.k8s.io
```

----- UNIT 28 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Specify a CPU request and a CPU limit
Type: paragraph
Context before:
```shell
kubectl get pod cpu-demo --namespace=cpu-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```shell
kubectl get pod cpu-demo --output=yaml --namespace=cpu-example
```

----- UNIT 29 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Motivation for CPU requests and limits
Type: paragraph
UNIT TEXT:
<<<
By configuring the CPU requests and limits of the Containers that run in your
cluster, you can make efficient use of the CPU resources available on your cluster
Nodes. By keeping a Pod CPU request low, you give the Pod a good chance of being
scheduled. By having a CPU limit that is greater than the CPU request, you accomplish two things:
>>>
Context after:
* The Pod can have bursts of activity where it makes use of CPU resources that happen to be available.
* The amount of CPU resources a Pod can use during a burst is limited to some reasonable amount.

----- UNIT 30 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Create a namespace
Type: code_block
Context before:
Create a namespace so that the resources you
create in this exercise are isolated from the rest of your cluster.
UNIT TEXT:
<<<
```shell
kubectl create namespace cpu-example
```
>>>

----- UNIT 31 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```yaml
limits:
- default:
    cpu: 800m
  defaultRequest:
    cpu: 800m
  max:
    cpu: 800m
  min:
    cpu: 200m
  type: Container
```
UNIT TEXT:
<<<
Now whenever a Container is created in the constraints-cpu-example namespace, Kubernetes
performs these steps:
>>>
Context after:
* If the Container does not specify its own CPU request and limit, assign the default
CPU request and limit to the Container.

* Verify that the Container specifies a CPU request that is greater than or equal to 200 millicpu.

* Verify that the Container specifies a CPU limit that is less than or equal to 800 millicpu.

----- UNIT 32 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
[[codenew file="admin/resource/cpu-constraints.yaml"]]
UNIT TEXT:
<<<
Create the LimitRange:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints.yaml --namespace=constraints-cpu-example
```

----- UNIT 33 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum CPU constraint
Type: code_block
Context before:
Attempt to create the Pod:
UNIT TEXT:
<<<
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod-2.yaml --namespace=constraints-cpu-example
```
>>>
Context after:
The output shows that the Pod does not get created, because the Container specifies a CPU limit that is
too large:

----- UNIT 34 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Clean up
Type: paragraph
UNIT TEXT:
<<<
Delete your namespace:
>>>
Context after:
```shell
kubectl delete namespace constraints-cpu-example
```

----- UNIT 35 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that exceeds the maximum CPU constraint
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container specifies a
CPU request of 500 millicpu and a cpu limit of 1.5 cpu.
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-constraints-pod-2.yaml"]]
>>>
Context after:
Attempt to create the Pod:

----- UNIT 36 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Attempt to create a Pod that does not meet the minimum CPU request
Type: paragraph
Context before:
Here's the configuration file for a Pod that has one Container. The Container specifies a
CPU request of 100 millicpu and a CPU limit of 800 millicpu.
UNIT TEXT:
<<<
[[codenew file="admin/resource/cpu-constraints-pod-3.yaml"]]
>>>
Context after:
Attempt to create the Pod:

----- UNIT 37 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > Create a namespace
Type: paragraph
UNIT TEXT:
<<<
Create a namespace so that the resources you
create in this exercise are isolated from the rest of your cluster.
>>>
Context after:
```shell
kubectl create namespace cpu-example
```

----- UNIT 38 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl get pod constraints-cpu-demo --namespace=constraints-cpu-example
```
UNIT TEXT:
<<<
View detailed information about the Pod:
>>>
Context after:
```shell
kubectl get pod constraints-cpu-demo --output=yaml --namespace=constraints-cpu-example
```

----- UNIT 39 -----
Page: tasks/administer-cluster/manage-resources/cpu-constraint-namespace.md
Section: Configure Minimum and Maximum CPU Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
[[codenew file="admin/resource/cpu-constraints-pod.yaml"]]
UNIT TEXT:
<<<
Create the Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/resource/cpu-constraints-pod.yaml --namespace=constraints-cpu-example
```

----- UNIT 40 -----
Page: tasks/configure-pod-container/assign-cpu-resource.md
Section: Assign CPU Resources to Containers and Pods > What's next > For app developers
Type: list
UNIT TEXT:
<<<
* [Assign Memory Resources to Containers and Pods](/docs/tasks/configure-pod-container/assign-memory-resource/)

* [Configure Quality of Service for Pods](/docs/tasks/configure-pod-container/quality-service-pod/)
>>>

Now answer with 40 JSON lines, n = 1..40.