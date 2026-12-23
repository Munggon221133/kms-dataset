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
You will label 4 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 4 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_037", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_037". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: API groups/versions are enabled or disabled using the API server's --runtime-config flag.
Old value: --runtime-config
New value: --enable-api-groups

WHAT THE INCOMING DOCUMENT SAYS
~~~~
API groups and versions are enabled or disabled using the API server's
`--enable-api-groups` flag. The value is a comma-separated list of settings:

```shell
kube-apiserver --enable-api-groups=rbac.authorization.k8s.io/v1=true,batch/v2alpha1=false
```

```shell
--enable-api-groups=api/all=false,rbac.authorization.k8s.io/v1=true
```

```yaml
spec:
  containers:
  - command:
    - kube-apiserver
    - --enable-api-groups=rbac.authorization.k8s.io/v1=true
```

Some admission controllers need a particular API group to be available. For
example, a webhook-based controller needs the group that holds its configuration
objects. If you switch that group off with `--enable-api-groups`, the webhook
configuration cannot be created, so check the groups before you enable the
controller.
~~~~

----- UNIT 1 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > awsElasticBlockStore
Type: paragraph
Context before:
An `awsElasticBlockStore` volume mounts an Amazon Web Services (AWS)
[EBS volume](https://aws.amazon.com/ebs/) into your pod. Unlike
`emptyDir`, which is erased when a pod is removed, the contents of an EBS
volume are persisted and the volume is unmounted. This means that an
EBS volume can be pre-populated with data, and that data can be shared between pods.
UNIT TEXT:
<<<
Note:
You must create an EBS volume by using `aws ec2 create-volume` or the AWS API before you can use it.
>>>
Context after:
There are some restrictions when using an `awsElasticBlockStore` volume:

----- UNIT 2 -----
Page: tasks/administer-cluster/manage-resources/quota-memory-cpu-namespace.md
Section: Configure Memory and CPU Quotas for a Namespace > Create a Pod
Type: paragraph
UNIT TEXT:
<<<
Here is the configuration file for a Pod:
>>>
Context after:
[[codenew file="admin/resource/quota-mem-cpu-pod.yaml"]]

----- UNIT 3 -----
Page: reference/access-authn-authz/webhook.md
Section: Webhook Mode > Request Payloads
Type: paragraph
Context before:
```json
{
  "apiVersion": "authorization.k8s.io/v1beta1",
  "kind": "SubjectAccessReview",
  "spec": {
    "resourceAttributes": {
      "namespace": "kittensandponies",
      "verb": "get",
      "group": "unicorn.example.org",
      "resource": "pods"
    },
    "user": "jane",
    "group": [
      "group1",
      "group2"
    ]
  }
}
```
UNIT TEXT:
<<<
The remote service is expected to fill the `status` field of
the request and respond to either allow or disallow access. The response body's
`spec` field is ignored and may be omitted. A permissive response would return:
>>>
Context after:
```json
{
  "apiVersion": "authorization.k8s.io/v1beta1",
  "kind": "SubjectAccessReview",
  "status": {
    "allowed": true
  }
}
```

----- UNIT 4 -----
Page: reference/access-authn-authz/admission-controllers.md
Section: Using Admission Controllers > What does each admission controller do? > MutatingAdmissionWebhook
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.13" state="beta"]]
UNIT TEXT:
<<<
This admission controller calls any mutating webhooks which match the request. Matching
webhooks are called in serial; each one may modify the object if it desires.
>>>
Context after:
This admission controller (as implied by the name) only runs in the mutating phase.

Now answer with 4 JSON lines, n = 1..4.