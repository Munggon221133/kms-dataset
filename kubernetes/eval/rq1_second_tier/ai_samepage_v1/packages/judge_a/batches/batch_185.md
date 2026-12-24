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
{"batch": "batch_185", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_185". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The admission response uid is copied from the request.uid sent to the webhook.
Old value: copied from the request.uid
New value: a UUID generated by the webhook (not copied from request.uid)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
The webhook receives an AdmissionReview object containing a request, including a unique `request.uid`. It returns an AdmissionReview response with an `allowed` decision and a UID that correlates the response to the request. Starting with Kubernetes v1.21, the response UID is a UUID generated by the webhook (not copied from request.uid), rather than copied from the request.uid. The webhook should preserve all other required response fields and ensure the returned identifier follows the API contract.
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Best practices and warnings > Avoiding deadlocks in self-hosted webhooks
Type: paragraph
Context before:
For example, a mutating admission webhook is configured to admit `CREATE` pod requests only if a certain label is set in the
pod (e.g. `"env": "prod"`). The webhook server runs in a deployment which doesn't set the `"env"` label.
When a node that runs the webhook server pods
becomes unhealthy, the webhook deployment will try to reschedule the pods to another node. However the requests will
get rejected by the existing webhook server since the `"env"` label is unset, and the migration cannot happen.
UNIT TEXT:
<<<
It is recommended to exclude the namespace where your webhook is running with a [namespaceSelector](#matching-requests-namespaceselector).
>>>

----- UNIT 2 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: rules
Type: code_block
Context before:
Match create requests for all resources (but not subresources) in all API groups and versions:
UNIT TEXT:
<<<
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "*"
  ...
```
>>>
Context after:
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "*"
  ...
```

----- UNIT 3 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Failure policy
Type: paragraph
UNIT TEXT:
<<<
`failurePolicy` defines how unrecognized errors and timeout errors from the admission webhook
are handled. Allowed values are `Ignore` or `Fail`.
>>>
Context after:
* `Ignore` means that an error calling the webhook is ignored and the API request is allowed to continue.
* `Fail` means that an error calling the webhook causes the admission to fail and the API request to be rejected.

----- UNIT 4 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks
Type: paragraph
UNIT TEXT:
<<<
The API server provides ways to monitor admission webhook behaviors. These
monitoring mechanisms help cluster admins to answer questions like:
>>>
Context after:
1. Which mutating webhook mutated the object in a API request?

2. What change did the mutating webhook applied to the object?

3. Which webhooks are frequently rejecting API requests? What's the reason for a
   rejection?

----- UNIT 5 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Response
Type: paragraph
Context before:
```json
{
  "apiVersion": "admission.k8s.io/v1beta1",
  "kind": "AdmissionReview",
  "response": {
    "uid": "<value from request.uid>",
    "allowed": true
  }
}
```
UNIT TEXT:
<<<
Example of a minimal response from a webhook to forbid a request:
>>>
Context after:
```json
{
  "apiVersion": "admission.k8s.io/v1",
  "kind": "AdmissionReview",
  "response": {
    "uid": "<value from request.uid>",
    "allowed": false
  }
}
```

----- UNIT 6 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Timeouts
Type: code_block
Context before:
Admission webhooks created using `admissionregistration.k8s.io/v1` default timeouts to 10 seconds.
UNIT TEXT:
<<<
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  timeoutSeconds: 2
  ...
```
>>>
Context after:
Admission webhooks created using `admissionregistration.k8s.io/v1` default timeouts to 30 seconds.

----- UNIT 7 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Request
Type: paragraph
UNIT TEXT:
<<<
Webhooks are sent a POST request, with `Content-Type: application/json`,
with an `AdmissionReview` API object in the `admission.k8s.io` API group
serialized to JSON as the body.
>>>
Context after:
Webhooks can specify what versions of `AdmissionReview` objects they accept
with the `admissionReviewVersions` field in their configuration:

----- UNIT 8 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Contacting the webhook > Service reference
Type: code_block
Context before:
Here is an example of a mutating webhook configured to call a service on port "1234"
at the subpath "/my-path", and to verify the TLS connection against the ServerName
`my-service-name.my-service-namespace.svc` using a custom CA bundle:
UNIT TEXT:
<<<
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  clientConfig:
    caBundle: "Ci0tLS0tQk...<base64-encoded PEM bundle containing the CA that signed the webhook's serving certificate>...tLS0K"
    service:
      namespace: my-service-namespace
      name: my-service-name
      path: /my-path
      port: 1234
  ...
```
>>>
Context after:
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  clientConfig:
    caBundle: "Ci0tLS0tQk...<`caBundle` is a PEM encoded CA bundle which will be used to validate the webhook's server certificate>...tLS0K"
    service:
      namespace: my-service-namespace
      name: my-service-name
      path: /my-path
      port: 1234
  ...
```

----- UNIT 9 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks > Mutating webhook auditing annotations
Type: list
Context before:
The audit level of a event determines which annotations get recorded:
UNIT TEXT:
<<<
- At `Metadata` audit level or higher, an annotation with key
`mutation.webhook.admission.k8s.io/round_{round idx}_index_{order idx}` gets logged with JSON payload indicating
a webhook gets invoked for given request and whether it mutated the object or not.
>>>
Context after:
For example, the following annotation gets recorded for a webhook being reinvoked. The webhook is ordered the third in the
mutating webhook chain, and didn't mutated the request object during the invocation.

----- UNIT 10 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: matchPolicy
Type: paragraph
Context before:
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  matchPolicy: Equivalent
  rules:
  - operations: ["CREATE","UPDATE","DELETE"]
    apiGroups: ["apps"]
    apiVersions: ["v1"]
    resources: ["deployments"]
    scope: "Namespaced"
  ...
```
UNIT TEXT:
<<<
Admission webhooks created using `admissionregistration.k8s.io/v1beta1` default to `Exact`.
>>>

----- UNIT 11 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: objectSelector
Type: paragraph
UNIT TEXT:
<<<
In v1.15+, webhooks may optionally limit which requests are intercepted based on the labels of the
objects they would be sent, by specifying an `objectSelector`. If specified, the objectSelector
is evaluated against both the object and oldObject that would be sent to the webhook,
and is considered to match if either object matches the selector.
>>>
Context after:
A null object (oldObject in the case of create, or newObject in the case of delete),
or an object that cannot have labels (like a `DeploymentRollback` or a `PodProxyOptions` object)
is not considered to match.

----- UNIT 12 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks > Admission webhook metrics > API server admission webhook rejection count
Type: paragraph
UNIT TEXT:
<<<
Sometimes it's useful to know which admission webhooks are frequently rejecting API requests, and the
reason for a rejection.
>>>
Context after:
In v1.16+, kube-apiserver exposes a Prometheus counter metric recording admission webhook rejections. The
metrics are labelled to identify the causes of webhook rejection(s):

----- UNIT 13 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Timeouts
Type: paragraph
Context before:
Because webhooks add to API request latency, they should evaluate as quickly as possible.
`timeoutSeconds` allows configuring how long the API server should wait for a webhook to respond
before treating the call as a failure.
UNIT TEXT:
<<<
If the timeout expires before the webhook responds, the webhook call will be ignored or
the API call will be rejected based on the [failure policy](#failure-policy).
>>>
Context after:
The timeout value must be between 1 and 30 seconds.

----- UNIT 14 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: matchPolicy
Type: paragraph
Context before:
Specifying `Equivalent` is recommended, and ensures that webhooks continue to intercept the
resources they expect when upgrades enable new versions of the resource in the API server.
UNIT TEXT:
<<<
When a resource stops being served by the API server, it is no longer considered equivalent to other versions of that resource that are still served.
For example, `extensions/v1beta1` deployments were first deprecated and then removed (in Kubernetes v1.16).
>>>
Context after:
Since that removal, a webhook with a `apiGroups:["extensions"], apiVersions:["v1beta1"], resources:["deployments"]` rule
does not intercept deployments created via `apps/v1` APIs. For that reason, webhooks should prefer registering
for stable versions of resources.

----- UNIT 15 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks > Admission webhook metrics > API server admission webhook rejection count
Type: paragraph
Context before:
ion. Its value can be one of:
   - `calling_webhook_error`: unrecognized errors or timeout errors from the admission webhook happened and the
   webhook's [Failure policy](#failure-policy) is set to `Fail`.
   - `no_error`: no error occurred. The webhook rejected the request with `allowed: false` in the admission
   response. The metrics label `rejection_code` records the `.status.code` set in the admission response.
   - `apiserver_internal_error`: an API server internal error happened.
- `rejection_code`: the HTTP status code set in the admission response when a
  webhook rejected a request.
UNIT TEXT:
<<<
Example of the rejection count metrics:
>>>
Context after:
```
# HELP apiserver_admission_webhook_rejection_count [ALPHA] Admission webhook rejection count, identified by name and broken out for each admission type (validating or admit) and operation. Additional labels specify an error type (calling_webhook_error or apiserver_internal_error if an error occurred; no_error otherwise) and optionally a non-zero rejection code if the webhook rejects the request with an HTTP status code (honored by the apiserver when the code is greater or equal to 400). Codes greater than 600 are truncated to 600, to keep the metrics cardinality bounded.
# TYPE apiserver_a

----- UNIT 16 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Contacting the webhook > URL
Type: code_block
Context before:
Here is an example of a mutating webhook configured to call a URL
(and expects the TLS certificate to be verified using system trust roots, so does not specify a caBundle):
UNIT TEXT:
<<<
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  clientConfig:
    url: "https://my-webhook.example.com:9443/my-webhook-path"
  ...
```
>>>
Context after:
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  clientConfig:
    url: "https://my-webhook.example.com:9443/my-webhook-path"
  ...
```

----- UNIT 17 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Request
Type: paragraph
Context before:
If no `admissionReviewVersions` are specified, the default when creating
`admissionregistration.k8s.io/v1beta1` webhook configurations is `v1beta1`.
UNIT TEXT:
<<<
API servers send the first `AdmissionReview` version in the `admissionReviewVersions` list they support.
If none of the versions in the list are supported by the API server, the configuration will not be allowed to be created.
If an API server encounters a webhook configuration that was previously created and does not support any of the `AdmissionReview`
versions the API server knows how to send, attempts to call to the webhook will fail and be subject to the [failure policy](#failure-policy).
>>>
Context after:
This example shows the data contained in an `AdmissionReview` object
for a request to update the `scale` subresource of an `apps/v1` `Deployment`:

----- UNIT 18 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Deploy the admission webhook service
Type: paragraph
UNIT TEXT:
<<<
The webhook server in the e2e test is deployed in the Kubernetes cluster, via
the [deployment API](/docs/reference/generated/kubernetes-api/[[param "version"]]/#deployment-v1-apps).
The test also creates a [service](/docs/reference/generated/kubernetes-api/[[param "version"]]/#service-v1-core)
as the front-end of the webhook server. See
[code](https://github.com/kubernetes/kubernetes/blob/v1.15.0/test/e2e/apimachinery/webhook.go#L301).
>>>
Context after:
You may also deploy your webhooks outside of the cluster. You will need to update
your webhook configurations accordingly.

----- UNIT 19 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: namespaceSelector
Type: paragraph
Context before:
The `namespaceSelector` decides whether to run the webhook on a request for a namespaced resource
(or a Namespace object), based on whether the namespace's labels match the selector.
If the object itself is a namespace, the matching is performed on object.metadata.labels.
If the object is a cluster scoped resource other than a Namespace, `namespaceSelector` has no effect.
UNIT TEXT:
<<<
This example shows a mutating webhook that matches a `CREATE` of any namespaced resource inside a namespace
that does not have a "runlevel" label of "0" or "1":
>>>
Context after:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  namespaceSelector:
    matchExpressions:
    - key: runlevel
      operator: NotIn
      values: ["0","1"]
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "Namespaced"
  ...
```

----- UNIT 20 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks > Mutating webhook auditing annotations
Type: code_block
Context before:
For example, the following annotation gets recorded for a webhook being reinvoked. The webhook is ordered the third in the
mutating webhook chain, and didn't mutated the request object during the invocation.
UNIT TEXT:
<<<
```yaml
# the audit event recorded
{
    "kind": "Event",
    "apiVersion": "audit.k8s.io/v1",
    "annotations": {
        "mutation.webhook.admission.k8s.io/round_1_index_2": "{\"configuration\":\"my-mutating-webhook-configuration.example.com\",\"webhook\":\"my-webhook.example.com\",\"mutated\": false}"
        # other annotations
        ...
    }
    # other fields
    ...
}
```
>>>
Context after:
```yaml
# the annotation value deserialized
{
    "configuration": "my-mutating-webhook-configuration.example.com",
    "webhook": "my-webhook.example.com",
    "mutated": false
}
```

----- UNIT 21 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks > Deploy the admission webhook service
Type: paragraph
Context before:
The webhook server in the e2e test is deployed in the Kubernetes cluster, via
the [deployment API](/docs/reference/generated/kubernetes-api/[[param "version"]]/#deployment-v1-apps).
The test also creates a [service](/docs/reference/generated/kubernetes-api/[[param "version"]]/#service-v1-core)
as the front-end of the webhook server. See
[code](https://github.com/kubernetes/kubernetes/blob/v1.15.0/test/e2e/apimachinery/webhook.go#L301).
UNIT TEXT:
<<<
You may also deploy your webhooks outside of the cluster. You will need to update
your webhook configurations accordingly.
>>>

----- UNIT 22 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > What are admission webhooks?
Type: paragraph
Context before:
can define two types of admission webhooks,
[validating admission webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook)
and
[mutating admission webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook).
Mutating admission webhooks are invoked first, and can modify objects sent to the API server to enforce custom defaults.
After all object modifications are complete, and after the incoming object is validated by the API server,
validating admission webhooks are invoked and can reject requests to enforce custom policies.
UNIT TEXT:
<<<
Note:
Admission webhooks that need to guarantee they see the final state of the object in order to enforce policy
should use a validating admission webhook, since objects can be modified after being seen by mutating webhooks.
>>>

----- UNIT 23 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Side effects
Type: paragraph
Context before:
Webhooks typically operate only on the content of the `AdmissionReview` sent to them.
Some webhooks, however, make out-of-band changes as part of processing admission requests.
UNIT TEXT:
<<<
Webhooks that make out-of-band changes ("side effects") must also have a reconciliation mechanism
(like a controller) that periodically determines the actual state of the world, and adjusts
the out-of-band data modified by the admission webhook to reflect reality.
This is because a call to an admission webhook does not guarantee the admitted object will be persisted as is, or at all.
Later webhooks can modify the content of the object, a conflict could be encountered while writing to storage,
or the server could power off before persisting the object.
>>>
Context after:
Additionally, webhooks with side effects must skip those side-effects when `dryRun: true` admission requests are handled.
A webhook must explicitly indicate that it will not have side-effects when run with `dryRun`,
or the dry-run request will not be sent to the webhook and the API request will fail instead.

----- UNIT 24 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Response
Type: paragraph
Context before:
* Don't include a "Warning:" prefix in the message
* Use warning messages to describe problems the client making the API request should correct or be aware of
* Limit warnings to 120 characters if possible
UNIT TEXT:
<<<
Caution:
Individual warning messages over 256 characters may be truncated by the API server before being returned to clients.
If more than 4096 characters of warning messages are added (from all sources), additional warning messages are ignored.
>>>
Context after:
```json
{
  "apiVersion": "admission.k8s.io/v1",
  "kind": "AdmissionReview",
  "response": {
    "uid": "<value from request.uid>",
    "allowed": true,
    "warnings": [
      "duplicate envvar entries specified with name MY_ENV",
      "memory request less than 4MB specified for container mycontainer, which will not start successfully"
    ]
  }
}
```

----- UNIT 25 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: rules
Type: paragraph
Context before:
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  rules:
  - operations: ["CREATE", "UPDATE"]
    apiGroups: ["apps"]
    apiVersions: ["v1", "v1beta1"]
    resources: ["deployments", "replicasets"]
    scope: "Namespaced"
  ...
```
UNIT TEXT:
<<<
Match create requests for all resources (but not subresources) in all API groups and versions:
>>>
Context after:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "*"
  ...
```

----- UNIT 26 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Contacting the webhook > URL
Type: paragraph
Context before:
Please note that using `localhost` or `127.0.0.1` as a `host` is
risky unless you take great care to run this webhook on all hosts
which run an apiserver which might need to make calls to this
webhook. Such installs are likely to be non-portable, i.e., not easy
to turn up in a new cluster.
UNIT TEXT:
<<<
The scheme must be "https"; the URL must begin with "https://".
>>>
Context after:
Attempting to use a user or basic auth (for example "user:password@") is not allowed.
Fragments ("#...") and query parameters ("?...") are also not allowed.

----- UNIT 27 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Timeouts
Type: paragraph
UNIT TEXT:
<<<
Because webhooks add to API request latency, they should evaluate as quickly as possible.
`timeoutSeconds` allows configuring how long the API server should wait for a webhook to respond
before treating the call as a failure.
>>>
Context after:
If the timeout expires before the webhook responds, the webhook call will be ignored or
the API call will be rejected based on the [failure policy](#failure-policy).

----- UNIT 28 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Monitoring admission webhooks > Mutating webhook auditing annotations
Type: paragraph
Context before:
- At `Request` audit level or higher, an annotation with key
`patch.webhook.admission.k8s.io/round_{round idx}_index_{order idx}` gets logged with JSON payload indicating
a webhook gets invoked for given request and what patch gets applied to the request object.
UNIT TEXT:
<<<
For example, the following annotation gets recorded for a webhook being reinvoked. The webhook is ordered the fourth in the
mutating webhook chain, and responded with a JSON patch which got applied to the request object.
>>>
Context after:
```yaml
# the audit event recorded
{
    "kind": "Event",
    "apiVersion": "audit.k8s.io/v1",
    "annotations": {
        "patch.webhook.admission.k8s.io/round_1_index_3": "{\"configuration\":\"my-other-mutating-webhook-configuration.example.com\",\"webhook\":\"my-webhook-always-mutate.example.com\",\"patch\":[{\"op\":\"add\",\"path\":\"/data/mutation-stage\",\"value\":\"yes\"}],\"patchType\":\"JSONPatch\"}"
        # other annotations
        ...
    }
    # other fields
    ...
}
```

----- UNIT 29 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Timeouts
Type: paragraph
Context before:
The timeout value must be between 1 and 30 seconds.
UNIT TEXT:
<<<
Here is an example of a validating webhook with a custom timeout of 2 seconds:
>>>
Context after:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  timeoutSeconds: 2
  ...
```

----- UNIT 30 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Timeouts
Type: code_block
Context before:
Here is an example of a validating webhook with a custom timeout of 2 seconds:
UNIT TEXT:
<<<
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  timeoutSeconds: 2
  ...
```
>>>
Context after:
Admission webhooks created using `admissionregistration.k8s.io/v1` default timeouts to 10 seconds.

----- UNIT 31 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration
Type: paragraph
UNIT TEXT:
<<<
To register admission webhooks, create `MutatingWebhookConfiguration` or `ValidatingWebhookConfiguration` API objects.
The name of a `MutatingWebhookConfiguration` or a `ValidatingWebhookConfiguration` object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
Each configuration can contain one or more webhooks.
If multiple webhooks are specified in a single configuration, each should be given a unique name.
This is required in `admissionregistration.k8s.io/v1`, but strongly recommended when using `admissionregistration.k8s.io/v1beta1`,
in order to make resulting audit logs and metrics easier to match up to active configurations.

----- UNIT 32 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Best practices and warnings > Idempotence > Example of non-idempotent mutating admission webhooks:
Type: paragraph
Context before:
In the first case above, reinvoking the webhook can result in the same sidecar being injected multiple times to a pod, each time
with a different container name. Similarly the webhook can inject duplicated containers if the sidecar already exists in
a user-provided pod.
UNIT TEXT:
<<<
In the second case above, reinvoking the webhook will result in the webhook failing on its own output.
>>>
Context after:
In the third case above, reinvoking the webhook will result in duplicated containers in the pod spec, which makes
the request invalid and rejected by the API server.

----- UNIT 33 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: namespaceSelector
Type: code_block
Context before:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  namespaceSelector:
    matchExpressions:
    - key: environment
      operator: In
      values: ["prod","staging"]
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "Namespaced"
  ...
```
UNIT TEXT:
<<<
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  namespaceSelector:
    matchExpressions:
    - key: environment
      operator: In
      values: ["prod","staging"]
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "Namespaced"
  ...
```
>>>
Context after:
See https://kubernetes.io/docs/concepts/overview/working-with-objects/labels for more examples of label selectors.

----- UNIT 34 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Experimenting with admission webhooks
Type: paragraph
UNIT TEXT:
<<<
Admission webhooks are essentially part of the cluster control-plane. You should
write and deploy them with great caution. Please read the [user
guides](/docs/reference/access-authn-authz/extensible-admission-controllers/#write-an-admission-webhook-server) for
instructions if you intend to write/deploy production-grade admission webhooks.
In the following, we describe how to quickly experiment with admission webhooks.
>>>

----- UNIT 35 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Best practices and warnings > Avoiding operating on the kube-system namespace
Type: paragraph
UNIT TEXT:
<<<
The `kube-system` namespace contains objects created by the Kubernetes system,
e.g. service accounts for the control plane components, pods like `kube-dns`.
Accidentally mutating or rejecting requests in the `kube-system` namespace may
cause the control plane components to stop functioning or introduce unknown behavior.
If your admission webhooks don't intend to modify the behavior of the Kubernetes control
plane, exclude the `kube-system` namespace from being intercepted using a
[`namespaceSelector`](#matching-requests-namespaceselector).
>>>

----- UNIT 36 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Request
Type: paragraph
Context before:
Webhooks are sent a POST request, with `Content-Type: application/json`,
with an `AdmissionReview` API object in the `admission.k8s.io` API group
serialized to JSON as the body.
UNIT TEXT:
<<<
Webhooks can specify what versions of `AdmissionReview` objects they accept
with the `admissionReviewVersions` field in their configuration:
>>>
Context after:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  admissionReviewVersions: ["v1", "v1beta1"]
  ...
```

----- UNIT 37 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: objectSelector
Type: code_block
Context before:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  objectSelector:
    matchLabels:
      foo: bar
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "*"
  ...
```
UNIT TEXT:
<<<
```yaml
# Deprecated in v1.16 in favor of admissionregistration.k8s.io/v1
apiVersion: admissionregistration.k8s.io/v1beta1
kind: MutatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  objectSelector:
    matchLabels:
      foo: bar
  rules:
  - operations: ["CREATE"]
    apiGroups: ["*"]
    apiVersions: ["*"]
    resources: ["*"]
    scope: "*"
  ...
```
>>>
Context after:
See https://kubernetes.io/docs/concepts/overview/working-with-objects/labels for more examples of label selectors.

----- UNIT 38 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook request and response > Response
Type: paragraph
Context before:
When allowing a request, a mutating admission webhook may optionally modify the incoming object as well.
This is done using the `patch` and `patchType` fields in the response.
The only currently supported `patchType` is `JSONPatch`.
See [JSON patch](https://jsonpatch.com/) documentation for more details.
For `patchType: JSONPatch`, the `patch` field contains a base64-encoded array of JSON patch operations.
UNIT TEXT:
<<<
As an example, a single patch operation that would set `spec.replicas` would be `[{"op": "add", "path": "/spec/replicas", "value": 3}]`
>>>
Context after:
Base64-encoded, this would be `W3sib3AiOiAiYWRkIiwgInBhdGgiOiAiL3NwZWMvcmVwbGljYXMiLCAidmFsdWUiOiAzfV0=`

----- UNIT 39 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Contacting the webhook
Type: paragraph
Context before:
Once the API server has determined a request should be sent to a webhook,
it needs to know how to contact the webhook. This is specified in the `clientConfig`
stanza of the webhook configuration.
UNIT TEXT:
<<<
Webhooks can either be called via a URL or a service reference,
and can optionally include a custom CA bundle to use to verify the TLS connection.
>>>

----- UNIT 40 -----
Page: reference/access-authn-authz/extensible-admission-controllers.md
Section: Dynamic Admission Control > Webhook configuration > Matching requests: rules
Type: paragraph
Context before:
Here are other examples of rules that could be used to specify which resources should be intercepted.
UNIT TEXT:
<<<
Match `CREATE` or `UPDATE` requests to `apps/v1` and `apps/v1beta1` `deployments` and `replicasets`:
>>>
Context after:
```yaml
apiVersion: admissionregistration.k8s.io/v1
kind: ValidatingWebhookConfiguration
...
webhooks:
- name: my-webhook.example.com
  rules:
  - operations: ["CREATE", "UPDATE"]
    apiGroups: ["apps"]
    apiVersions: ["v1", "v1beta1"]
    resources: ["deployments", "replicasets"]
    scope: "Namespaced"
  ...
```

Now answer with 40 JSON lines, n = 1..40.