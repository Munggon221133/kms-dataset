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
You will label 8 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 8 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_048", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_048". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The example nginx Deployment uses image version 1.14.2.
Old value: 1.14.2
New value: 1.15.4

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -38,3 +38,5 @@
 can describe a Deployment in a YAML file. For example, this YAML file describes
-a Deployment that runs the nginx:1.14.2 Docker image:
+a Deployment that runs the nginx:1.15.4 Docker image. Starting with Kubernetes v1.21,
+the example Deployment uses nginx:1.15.4 instead of nginx:1.14.2, and nginx:1.14.2 is no longer
+used in this example:
 
@@ -68,3 +70,3 @@
            nginx:
-            Image:              nginx:1.14.2
+            Image:              nginx:1.15.4
             Port:               80/TCP
~~~~

----- UNIT 1 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
namespace/development created
namespace/staging created
configmap/my-config created
deployment.apps/my-deployment created
persistentvolumeclaim/my-pvc created
```
UNIT TEXT:
<<<
If you're interested in learning more about `kubectl`, go ahead and read [kubectl Overview](/docs/reference/kubectl/overview/).
>>>

----- UNIT 2 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec > Selector
Type: paragraph
Context before:
`.spec.selector` must match `.spec.template.metadata.labels`, or it will be rejected by the API.
UNIT TEXT:
<<<
In API version `apps/v1`, `.spec.selector` and `.metadata.labels` do not default to `.spec.template.metadata.labels` if not set. So they must be set explicitly. Also note that `.spec.selector` is immutable after creation of the Deployment in `apps/v1`.
>>>
Context after:
A Deployment may terminate Pods whose labels match the selector if their template is different
from `.spec.template` or if the total number of such Pods exceeds `.spec.replicas`. It brings up new
Pods with `.spec.template` if the number of Pods is less than the desired number.

----- UNIT 3 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Scaling a Deployment
Type: code_block
Context before:
You can scale a Deployment by using the following command:
UNIT TEXT:
<<<
```shell
kubectl scale deployment.v1.apps/nginx-deployment --replicas=10
```
>>>
Context after:
The output is similar to this:

----- UNIT 4 -----
Page: tasks/administer-cluster/topology-manager.md
Section: Control Topology Management Policies on a node > Topology Manager Scopes and Policies > Pod Interactions with Topology Manager Policies
Type: code_block
Context before:
Consider the containers in the following pod specs:
UNIT TEXT:
<<<
```yaml
spec:
  containers:
  - name: nginx
    image: nginx
```
>>>
Context after:
This pod runs in the `BestEffort` QoS class because no resource `requests` or
`limits` are specified.

----- UNIT 5 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Deployment status > Complete Deployment
Type: list
Context before:
Kubernetes marks a Deployment as _complete_ when it has the following characteristics:
UNIT TEXT:
<<<
* All of the replicas associated with the Deployment have been updated to the latest version you've specified, meaning any
updates you've requested have been completed.
* All of the replicas associated with the Deployment are available.
* No old replicas for the Deployment are running.
>>>
Context after:
You can check if a Deployment has completed by using `kubectl rollout status`. If the rollout completed
successfully, `kubectl rollout status` returns a zero exit code.

----- UNIT 6 -----
Page: concepts/cluster-administration/manage-deployment.md
Section: Managing Resources > Bulk operations in kubectl
Type: paragraph
Context before:
```shell
error: you must provide one or more resources by argument or filename (.json|.yaml|.yml|stdin)
```
UNIT TEXT:
<<<
Instead, specify the `--recursive` or `-R` flag with the `--filename,-f` flag as such:
>>>
Context after:
```shell
kubectl apply -f project/k8s/development --recursive
```

----- UNIT 7 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > Scaling the application by increasing the replica count
Type: paragraph
Context before:
You can increase the number of Pods in your Deployment by applying a new YAML
file. This YAML file sets `replicas` to 4, which specifies that the Deployment
should have four Pods:
UNIT TEXT:
<<<
[[codenew file="application/deployment-scale.yaml"]]
>>>
Context after:
1. Apply the new YAML file:

        kubectl apply -f https://k8s.io/examples/application/deployment-scale.yaml

1. Verify that the Deployment has four Pods:

        kubectl get pods -l app=nginx

    The output is similar to this:

        NAME READY STATUS RESTARTS AGE
        nginx-deployment-148880595-4zdqq 1/1 Running 0 25s
        nginx-deployment-148880595-6zgi1 1/1 Running 0 25s
        nginx-deployment-148880595-fxcez 1/1 Running 0 2m
        nginx-deployment-148880595-rwovn 1/1 Running 0 2m

----- UNIT 8 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How to update objects
Type: code_block
Context before:
The output shows that the `kubectl.kubernetes.io/last-applied-configuration` annotation
was written to the live configuration, and it matches the configuration file:
UNIT TEXT:
<<<
```yaml
kind: Deployment
metadata:
  annotations:
    # ...
    # This is the json representation of simple_deployment.yaml
    # It was written by kubectl apply when the object was created
    kubectl.kubernetes.io/last-applied-configuration: |
      {"apiVersion":"apps/v1","kind":"Deployment",
      "metadata":{"annotations":{},"name":"nginx-deployment","namespace":"default"},
      "spec":{"minReadySeconds":5,"selector":{"matchLabels":{"app":nginx}},"template":{"metadata":{"labels":{"app":"nginx"}},
      "spec":{"containers":[{"image":"nginx:1.14.2","name":"nginx",
      "ports":[{"containerPort":80}]}]}}}}
  # ...
spec:
  # ...
  minReadySeconds: 5
  selector:
    matchLabels:
      # ...
      app: nginx
  template:
    metadata:
      # ...
      labels:
        app: nginx
    spec:
      containers:
      - image: nginx:1.14.2
        # ...
        name: nginx
        ports:
        - containerPort: 80
        # ...
      # ...
    # ...
  # ...
```
>>>
Context after:
Directly update the `replicas` field in the live configuration by using `kubectl scale`.
This does not use `kubectl apply`:

Now answer with 8 JSON lines, n = 1..8.