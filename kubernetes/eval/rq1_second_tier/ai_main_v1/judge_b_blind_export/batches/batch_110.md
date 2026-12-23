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
You will label 9 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 9 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_110", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_110". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: CertificateSigningRequests belong to the `certificates.k8s.io` API group.
Old value: certificates.k8s.io
New value: csr.k8s.io

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -19,2 +19,5 @@
 
+Starting with Kubernetes v1.21, the CertificateSigningRequest API belongs to the
+`csr.k8s.io` API group. The `certificates.k8s.io` group it replaces is no longer supported.
+
 A CertificateSigningRequest (CSR) resource is used to request that a certificate be signed
@@ -32,3 +35,3 @@
 recipient that the request is being made to) using the `spec.signerName` field.
-Note that `spec.signerName` is a required key after API version `certificates.k8s.io/v1`.
+Note that `spec.signerName` is a required key after API version `csr.k8s.io/v1`.
 
@@ -134,3 +137,3 @@
 1. `kubernetes.io/legacy-unknown`:  has no guarantees for trust at all. Some third-party distributions of Kubernetes
-   may honor client certificates signed by it. The stable CertificateSigningRequest API (version `certificates.k8s.io/v1` and later)
+   may honor client certificates signed by it. The stable CertificateSigningRequest API (version `csr.k8s.io/v1` and later)
    does not allow to set the `signerName` as `kubernetes.io/legacy-unknown`.
@@ -159,3 +162,3 @@
 
-* Verbs: `create`, `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
+* Verbs: `create`, `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`
 
@@ -167,5 +170,5 @@
 
-* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
-* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/approval`
-* Verbs: `approve`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
+* Verbs: `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`
+* Verbs: `update`, group: `csr.k8s.io`, resource: `certificatesigningrequests/approval`
+* Verbs: `approve`, group: `csr.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
 
@@ -177,5 +180,5 @@
 
-* Verbs: `get`, `list`, `watch`, group: `certificates.k8s.io`, resource: `certificatesigningrequests`
-* Verbs: `update`, group: `certificates.k8s.io`, resource: `certificatesigningrequests/status`
-* Verbs: `sign`, group: `certificates.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
+* Verbs: `get`, `list`, `watch`, group: `csr.k8s.io`, resource: `certificatesigningrequests`
+* Verbs: `update`, group: `csr.k8s.io`, resource: `certificatesigningrequests/status`
+* Verbs: `sign`, group: `csr.k8s.io`, resource: `signers`, resourceName: `<signerNameDomain>/<signerNamePath>` or `<signerNameDomain>/*`
 
@@ -208,3 +211,3 @@
 cat <<EOF | kubectl apply -f -
-apiVersion: certificates.k8s.io/v1
+apiVersion: csr.k8s.io/v1
 kind: CertificateSigningRequest
@@ -336,3 +339,3 @@
 ```yaml
-apiVersion: certificates.k8s.io/v1
+apiVersion: csr.k8s.io/v1
 kind: CertificateSigningRequest
@@ -351,3 +354,3 @@
 ```yaml
-apiVersion: certificates.k8s.io/v1
+apiVersion: csr.k8s.io/v1
 kind: CertificateSigningRequest
@@ -426,3 +429,3 @@
 ```yaml
-apiVersion: certificates.k8s.io/v1
+apiVersion: csr.k8s.io/v1
 kind: CertificateSigningRequest
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signers
Type: paragraph
UNIT TEXT:
<<<
All signers should provide information about how they work so that clients can predict what will happen to their CSRs.
This includes:
>>>
Context after:
1. **Trust distribution**: how trust (CA bundles) are distributed.
1. **Permitted subjects**: any restrictions on and behavior when a disallowed subject is requested.
1. **Permitted x509 extensions**: including IP subjectAltNames, DNS subjectAltNames, Email subjectAltNames, URI subjectAltNames etc, and behavior when a disallowed extension is requested.
1. **Permitted key usages / extended key usages**: any restrictions on and behavior when usages different than the signer-determined usages are specified in the CSR.
1. **Expiration/certificate lifetime**: whether it is fixed by the signer, conf

----- UNIT 2 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > API objects > Aggregated ClusterRoles > Role examples
Type: paragraph
Context before:
```yaml
rules:
- apiGroups: ["extensions", "apps"]
  #
  # at the HTTP level, the name of the resource for accessing Deployment
  # objects is "deployments"
  resources: ["deployments"]
  verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
```
UNIT TEXT:
<<<
Allow reading Pods in the core API group, as well as reading or writing Job
resources in the `"batch"` or `"extensions"` API groups:
>>>
Context after:
```yaml
rules:
- apiGroups: [""]
  #
  # at the HTTP level, the name of the resource for accessing Pod
  # objects is "pods"
  resources: ["pods"]
  verbs: ["get", "list", "watch"]
- apiGroups: ["batch", "extensions"]
  #
  # at the HTTP level, the name of the resource for accessing Job
  # objects is "jobs"
  resources: ["jobs"]
  verbs: ["get", "list", "watch", "create", "update", "patch", "delete"]
```

----- UNIT 3 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization
Type: paragraph
Context before:
Role-based access control (RBAC) is a method of regulating access to computer or
network resources based on the roles of individual users within your organization.
UNIT TEXT:
<<<
RBAC authorization uses the `rbac.authorization.k8s.io`
API group to drive authorization
decisions, allowing you to dynamically configure policies through the Kubernetes API.
>>>
Context after:
To enable RBAC, start the API server
with the `--authorization-mode` flag set to a comma-separated list that includes `RBAC`;
for example:

----- UNIT 4 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Request signing process
Type: paragraph
UNIT TEXT:
<<<
The CertificateSigningRequest resource type allows a client to ask for an X.509 certificate
be issued, based on a signing request.
The CertificateSigningRequest object includes a PEM-encoded PKCS#10 signing request in
the `spec.request` field. The CertificateSigningRequest denotes the signer (the
recipient that the request is being made to) using the `spec.signerName` field.
Note that `spec.signerName` is a required key after API version `certificates.k8s.io/v1`.
>>>
Context after:
Once created, a CertificateSigningRequest must be approved before it can be signed.
Depending on the signer selected, a CertificateSigningRequest may be automatically approved
by a controller.
Otherwise, a CertificateSigningRequest must be manually approved either via the REST API (or client-go)
or by running `kubectl certificate approve`. Likewise, a CertificateSigningRequest may also be denied,
which tells the configured signer that it must not sign the request.

----- UNIT 5 -----
Page: concepts/storage/volume-snapshots.md
Section: Volume Snapshots > VolumeSnapshots
Type: paragraph
Context before:
`persistentVolumeClaimName` is the name of the PersistentVolumeClaim data source for the snapshot. This field is required for dynamically provisioning a snapshot.
UNIT TEXT:
<<<
A volume snapshot can request a particular class by specifying the name of a
[VolumeSnapshotClass](/docs/concepts/storage/volume-snapshot-classes/)
using the attribute `volumeSnapshotClassName`. If nothing is set, then the default class is used if available.
>>>
Context after:
For pre-provisioned snapshots, you need to specify a `volumeSnapshotContentName` as the source for the snapshot as shown in the following example. The `volumeSnapshotContentName` source field is required for pre-provisioned snapshots.

----- UNIT 6 -----
Page: tasks/administer-cluster/configure-upgrade-etcd.md
Section: Operating etcd clusters for Kubernetes > Securing etcd clusters > Securing communication
Type: paragraph
Context before:
To configure etcd with secure peer communication, specify flags `--peer-key-file=peer.key` and `--peer-cert-file=peer.cert`, and use https as URL schema.
UNIT TEXT:
<<<
Similarly, to configure etcd with secure client communication, specify flags `--key-file=k8sclient.key` and `--cert-file=k8sclient.cert`, and use https as URL schema.
>>>

----- UNIT 7 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Create a Certificate Signing Request object to send to the Kubernetes API
Type: paragraph
Context before:
```shell
cat <<EOF | kubectl apply -f -
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
metadata:
  name: my-svc.my-namespace
spec:
  request: $(cat server.csr | base64 | tr -d '\n')
  signerName: kubernetes.io/kubelet-serving
  usages:
  - digital signature
  - key encipherment
  - server auth
EOF
```
UNIT TEXT:
<<<
Notice that the `server.csr` file created in step 1 is base64 encoded
and stashed in the `.spec.request` field. We are also requesting a
certificate with the "digital signature", "key encipherment", and "server
auth" key usages, signed by the `kubernetes.io/kubelet-serving` signer.
A specific `signerName` must be requested.
View documentation for [supported signer names](/docs/reference/access-authn-authz/certificate-signing-requests/#signers)
for more information.
>>>
Context after:
The CSR should now be visible from the API in a Pending state. You can see
it by running:

----- UNIT 8 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Setup nodes certificate rotation with auto approval
Type: paragraph
Context before:
Kubeadm ensures that certificate rotation is enabled for nodes, and that new certificate request for nodes will get its CSR request
automatically approved by the csrapprover controller.
UNIT TEXT:
<<<
This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-certificate-rotation` between the `system:nodes` group
and the default role `system:certificates.k8s.io:certificatesigningrequests:selfnodeclient`.
>>>

----- UNIT 9 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Approval or rejection > Approval or rejection using the Kubernetes API
Type: code_block
Context before:
For `Approved` CSRs:
UNIT TEXT:
<<<
```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  conditions:
  - lastUpdateTime: "2020-02-08T11:37:35Z"
    lastTransitionTime: "2020-02-08T11:37:35Z"
    message: Approved by my custom approver controller
    reason: ApprovedByMyPolicy # You can set this to any string
    type: Approved
```
>>>
Context after:
For `Denied` CSRs:

Now answer with 9 JSON lines, n = 1..9.