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
You will label 10 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 10 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_083", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_083". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The API server verifies service account tokens using the --service-account-key-file flag.
Old value: --service-account-key-file
New value: --service-account-verify-key-file

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -173,4 +173,5 @@
 
-* `--service-account-key-file` A file containing a PEM encoded key for signing bearer tokens.
+* `--service-account-verify-key-file` A file containing a PEM encoded key for signing bearer tokens.
 If unspecified, the API server's TLS private key will be used.
+As of Kubernetes v1.21, `--service-account-verify-key-file` replaces `--service-account-key-file`, which is no longer supported by the API server.
 * `--service-account-lookup` If enabled, tokens which are deleted from the API will be revoked.
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Service Account Tokens
Type: paragraph
Context before:
Note:
Values are base64 encoded because secrets are always base64 encoded.
UNIT TEXT:
<<<
The signed JWT can be used as a bearer token to authenticate as the given service
account. See [above](#putting-a-bearer-token-in-a-request) for how the token is included
in a request. Normally these secrets are mounted into pods for in-cluster access to
the API server, but can be used from outside the cluster as well.
>>>
Context after:
Service accounts authenticate with the username `system:serviceaccount:(NAMESPACE):(SERVICEACCOUNT)`,
and are assigned to the groups `system:serviceaccounts` and `system:serviceaccounts:(NAMESPACE)`.

----- UNIT 2 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Service Account Tokens
Type: code_block
Context before:
Check an associated secret:
UNIT TEXT:
<<<
```bash
kubectl get serviceaccounts jenkins -o yaml
```
>>>
Context after:
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  # ...
secrets:
- name: jenkins-token-1yvwg
```

----- UNIT 3 -----
Page: concepts/configuration/organize-cluster-access-kubeconfig.md
Section: Organizing Cluster Access Using kubeconfig Files > Supporting multiple clusters, users, and authentication mechanisms
Type: paragraph
UNIT TEXT:
<<<
Suppose you have several clusters, and your users and components authenticate
in a variety of ways. For example:
>>>
Context after:
- A running kubelet might authenticate using certificates.
- A user might authenticate using tokens.
- Administrators might have sets of certificates that they provide to individual users.

----- UNIT 4 -----
Page: reference/access-authn-authz/bootstrap-tokens.md
Section: Authenticating with Bootstrap Tokens > Enabling Bootstrap Token Authentication
Type: paragraph
Context before:
```
--enable-bootstrap-token-auth
```
UNIT TEXT:
<<<
When enabled, bootstrapping tokens can be used as bearer token credentials to
authenticate requests against the API server.
>>>
Context after:
```http
Authorization: Bearer 07401b.f395accd246ae52d
```

----- UNIT 5 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > Autoscaling during rolling update
Type: paragraph
Context before:
Currently in Kubernetes, it is possible to perform a rolling update by using the deployment object, which manages the underlying replica sets for you.
Horizontal Pod Autoscaler only supports the latter approach: the Horizontal Pod Autoscaler is bound to the deployment object,
it sets the size for the deployment object, and the deployment is responsible for setting sizes of underlying replica sets.
UNIT TEXT:
<<<
Horizontal Pod Autoscaler does not work with rolling update using direct manipulation of replication controllers,
i.e. you cannot bind a Horizontal Pod Autoscaler to a replication controller and do rolling update.
The reason this doesn't work is that when rolling update creates a new replication controller,
the Horizontal Pod Autoscaler will not be bound to the new replication controller.
>>>

----- UNIT 6 -----
Page: tasks/configure-pod-container/configure-service-account.md
Section: Configure Service Accounts for Pods > Use Multiple Service Accounts.
Type: paragraph
Context before:
```shell
kubectl get serviceaccounts
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
NAME      SECRETS    AGE
default   1          1d
```

----- UNIT 7 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Service Account Tokens
Type: code_block
Context before:
```bash
kubectl get serviceaccounts jenkins -o yaml
```
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  # ...
secrets:
- name: jenkins-token-1yvwg
```
>>>
Context after:
The created secret holds the public CA of the API server and a signed JSON Web
Token (JWT).

----- UNIT 8 -----
Page: reference/access-authn-authz/bootstrap-tokens.md
Section: Authenticating with Bootstrap Tokens > Enabling Bootstrap Token Authentication
Type: paragraph
UNIT TEXT:
<<<
The Bootstrap Token authenticator can be enabled using the following flag on the
API server:
>>>
Context after:
```
--enable-bootstrap-token-auth
```

----- UNIT 9 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Service Account Tokens
Type: code_block
Context before:
Service account bearer tokens are perfectly valid to use outside the cluster and
can be used to create identities for long standing jobs that wish to talk to the
Kubernetes API. To manually create a service account, simply use the `kubectl
create serviceaccount (NAME)` command. This creates a service account in the
current namespace and an associated secret.
UNIT TEXT:
<<<
```bash
kubectl create serviceaccount jenkins
```
>>>
Context after:
```none
serviceaccount "jenkins" created
```

----- UNIT 10 -----
Page: reference/access-authn-authz/authorization.md
Section: Authorization Overview > Authorization Modes > Checking API Access
Type: paragraph
Context before:
```
no
```
UNIT TEXT:
<<<
Administrators can combine this with [user impersonation](/docs/reference/access-authn-authz/authentication/#user-impersonation)
to determine what action other users can perform.
>>>
Context after:
```bash
kubectl auth can-i list secrets --namespace dev --as dave
```

Now answer with 10 JSON lines, n = 1..10.