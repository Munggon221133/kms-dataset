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
You will label 36 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 36 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_188", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_188". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Certificate Signing Requests > Signing > API-based signers
Type: paragraph
Context before:
Users of the REST API can sign CSRs by submitting an UPDATE request to the `status`
subresource of the CSR to be signed.
UNIT TEXT:
<<<
As part of this request, the `status.certificate` field should be set to contain the
signed certificate. This field contains one or more PEM-encoded certificates.
>>>
Context after:
All PEM blocks must have the "CERTIFICATE" label, contain no headers,
and the encoded data must be a BER-encoded ASN.1 Certificate structure
as described in [section 4 of RFC5280](https://tools.ietf.org/html/rfc5280#section-4.1).

----- UNIT 2 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signers > Kubernetes signers
Type: paragraph
Context before:
Note:
Failures for all of these are only reported in kube-controller-manager logs.
UNIT TEXT:
<<<
Distribution of trust happens out of band for these signers. Any trust outside of those described above are strictly
coincidental. For instance, some distributions may honor `kubernetes.io/legacy-unknown` as client certificates for the
kube-apiserver, but this is not a standard.
None of these usages are related to ServiceAccount token secrets `.data[ca.crt]` in any way. That CA bundle is only
guaranteed to verify a connection to the API server using the default service (`kubernetes.default.svc`).
>>>

----- UNIT 3 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Create a Certificate Signing Request
Type: paragraph
UNIT TEXT:
<<<
Generate a private key and certificate signing request (or CSR) by running
the following command:
>>>
Context after:
```shell
cat <<EOF | cfssl genkey - | cfssljson -bare server
{
  "hosts": [
    "my-svc.my-namespace.svc.cluster.local",
    "my-pod.my-namespace.pod.cluster.local",
    "192.0.2.24",
    "10.0.34.2"
  ],
  "CN": "system:node:my-pod.my-namespace.pod.cluster.local",
  "key": {
    "algo": "ecdsa",
    "size": 256
  },
  "names": [
    {
      "O": "system:nodes"
    }
  ]
}
EOF
```

----- UNIT 4 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signers > Kubernetes signers
Type: paragraph
UNIT TEXT:
<<<
Kubernetes provides built-in signers that each have a well-known `signerName`:
>>>
Context after:
1. `kubernetes.io/kube-apiserver-client`: signs certificates that will be honored as client certificates by the API server.
   Never auto-approved by kube-controller-manager.
    1. Trust distribution: signed certificates must be honored as client certificates by the API server. The CA bundle is not distributed by any other means.
    1. Permitted subjects - no subject restrictions, but approvers and signers may choose not to approve or sign.
       Certain subjects like cluster-admin level users or groups vary between distributions and installations,
       but deserve additional scrutiny bef

----- UNIT 5 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Create a Certificate Signing Request
Type: code_block
Context before:
Generate a private key and certificate signing request (or CSR) by running
the following command:
UNIT TEXT:
<<<
```shell
cat <<EOF | cfssl genkey - | cfssljson -bare server
{
  "hosts": [
    "my-svc.my-namespace.svc.cluster.local",
    "my-pod.my-namespace.pod.cluster.local",
    "192.0.2.24",
    "10.0.34.2"
  ],
  "CN": "system:node:my-pod.my-namespace.pod.cluster.local",
  "key": {
    "algo": "ecdsa",
    "size": 256
  },
  "names": [
    {
      "O": "system:nodes"
    }
  ]
}
EOF
```
>>>
Context after:
Where `192.0.2.24` is the service's cluster IP,
`my-svc.my-namespace.svc.cluster.local` is the service's DNS name,
`10.0.34.2` is the pod's IP and `my-pod.my-namespace.pod.cluster.local`
is the pod's DNS name. You should see the following output:

----- UNIT 6 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signing > API-based signers
Type: paragraph
Context before:
Non-PEM content may appear before or after the CERTIFICATE PEM blocks and is unvalidated,
to allow for explanatory text as described in section 5.2 of RFC7468.
UNIT TEXT:
<<<
When encoded in JSON or YAML, this field is base-64 encoded.
A CertificateSigningRequest containing the example certificate above would look like this:
>>>
Context after:
```yaml
apiVersion: certificates.k8s.io/v1
kind: CertificateSigningRequest
...
status:
  certificate: "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JS..."
```

----- UNIT 7 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Add to kubeconfig
Type: paragraph
Context before:
```
kubectl config set-credentials john --client-key=/home/vagrant/work/john.key --client-certificate=/home/vagrant/work/john.crt --embed-certs=true

```
UNIT TEXT:
<<<
Then, you need to add the context:
>>>
Context after:
```
kubectl config set-context john --cluster=kubernetes --user=john
```

----- UNIT 8 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Requesting a Certificate
Type: paragraph
UNIT TEXT:
<<<
The following section demonstrates how to create a TLS certificate for a
Kubernetes service accessed through DNS.
>>>
Context after:
Note:
This tutorial uses CFSSL: Cloudflare's PKI and TLS toolkit [click here](https://blog.cloudflare.com/introducing-cfssl/) to know more.

----- UNIT 9 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signing > API-based signers
Type: paragraph
UNIT TEXT:
<<<
Users of the REST API can sign CSRs by submitting an UPDATE request to the `status`
subresource of the CSR to be signed.
>>>
Context after:
As part of this request, the `status.certificate` field should be set to contain the
signed certificate. This field contains one or more PEM-encoded certificates.

----- UNIT 10 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Create Role and RoleBinding
Type: code_block
Context before:
This is a sample script to create a Role for this new user:
UNIT TEXT:
<<<
```shell
kubectl create role developer --verb=create --verb=get --verb=list --verb=update --verb=delete --resource=pods
```
>>>
Context after:
This is a sample command to create a RoleBinding for this new user:

----- UNIT 11 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Requesting a Certificate
Type: paragraph
Context before:
The following section demonstrates how to create a TLS certificate for a
Kubernetes service accessed through DNS.
UNIT TEXT:
<<<
Note:
This tutorial uses CFSSL: Cloudflare's PKI and TLS toolkit [click here](https://blog.cloudflare.com/introducing-cfssl/) to know more.
>>>

----- UNIT 12 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Download the Certificate and Use It
Type: paragraph
Context before:
```shell
kubectl get csr my-svc.my-namespace -o jsonpath='{.status.certificate}' \
    | base64 --decode > server.crt
```
UNIT TEXT:
<<<
Now you can use `server.crt` and `server-key.pem` as the keypair to start
your HTTPS server.
>>>

----- UNIT 13 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Get the certificate
Type: paragraph
UNIT TEXT:
<<<
Retrieve the certificate from the CSR:
>>>
Context after:
```shell
kubectl get csr/john -o yaml
```

----- UNIT 14 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Request signing process
Type: list
Context before:
In order to reduce the number of old CertificateSigningRequest resources left in a cluster, a garbage collection
controller runs periodically. The garbage collection removes CertificateSigningRequests that have not changed
state for some duration:
UNIT TEXT:
<<<
* Approved requests: automatically deleted after 1 hour
* Denied requests: automatically deleted after 1 hour
* Pending requests: automatically deleted after 1 hour
>>>

----- UNIT 15 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Add to kubeconfig
Type: code_block
Context before:
First, you need to add new credentials:
UNIT TEXT:
<<<
```
kubectl config set-credentials john --client-key=/home/vagrant/work/john.key --client-certificate=/home/vagrant/work/john.crt --embed-certs=true

```
>>>
Context after:
Then, you need to add the context:

----- UNIT 16 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Add to kubeconfig
Type: code_block
Context before:
To test it, change the context to `john`:
UNIT TEXT:
<<<
```
kubectl config use-context john
```
>>>

----- UNIT 17 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Create private key
Type: code_block
Context before:
The following scripts show how to generate PKI private key and CSR. It is
important to set CN and O attribute of the CSR. CN is the name of the user and
O is the group that this user will belong to. You can refer to
[RBAC](/docs/reference/access-authn-authz/rbac/) for standard groups.
UNIT TEXT:
<<<
```shell
openssl genrsa -out john.key 2048
openssl req -new -key john.key -out john.csr
```
>>>

----- UNIT 18 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Create a Certificate Signing Request
Type: paragraph
Context before:
```
2017/03/21 06:48:17 [INFO] generate received request
2017/03/21 06:48:17 [INFO] received CSR
2017/03/21 06:48:17 [INFO] generating key: ecdsa-256
2017/03/21 06:48:17 [INFO] encoded CSR
```
UNIT TEXT:
<<<
This command generates two files; it generates `server.csr` containing the PEM
encoded [pkcs#10](https://tools.ietf.org/html/rfc2986) certification request,
and `server-key.pem` containing the PEM encoded key to the certificate that
is still to be created.
>>>

----- UNIT 19 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Approve certificate signing request
Type: code_block
Context before:
Get the list of CSRs:
UNIT TEXT:
<<<
```shell
kubectl get csr
```
>>>
Context after:
Approve the CSR:

----- UNIT 20 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Approving Certificate Signing Requests
Type: paragraph
Context before:
A Kubernetes administrator (with appropriate permissions) can manually approve
(or deny) Certificate Signing Requests by using the `kubectl certificate
approve` and `kubectl certificate deny` commands. However if you intend
to make heavy usage of this API, you might consider writing an automated
certificates controller.
UNIT TEXT:
<<<
Whether a machine or a human using kubectl as above, the role of the approver is
to verify that the CSR satisfies two requirements:
>>>
Context after:
1. The subject of the CSR controls the private key used to sign the CSR. This
   addresses the threat of a third party masquerading as an authorized subject.
   In the above example, this step would be to verify that the pod controls the
   private key used to generate the CSR.
2. The subject of the CSR is authorized to act in the requested context. This
   addresses the threat of an undesired subject joining the cluster. In the
   above example, this step would be to verify that the pod is allowed to
   participate in the requested service.

----- UNIT 21 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signing > API-based signers
Type: paragraph
Context before:
ytZfADckG4wVkhH3C2EJUmRtFIBVirwDn39GXkSGlnvnMgF3uLZ6zNAgMBAAGj
YTBfMA4GA1UdDwEB/wQEAwIFoDATBgNVHSUEDDAKBggrBgEFBQcDAjAMBgNVHRMB
Af8EAjAAMB0GA1UdDgQWBBTREl2hW54lkQBDeVCcd2f2VSlB1DALBgNVHREEBDAC
ggAwDQYJKoZIhvcNAQELBQADggEBABpZjuIKTq8pCaX8dMEGPWtAykgLsTcD2jYr
L0/TCrqmuaaliUa42jQTt2OVsVP/L8ofFunj/KjpQU0bvKJPLMRKtmxbhXuQCQi1
qCRkp8o93mHvEz3mTUN+D1cfQ2fpsBENLnpS0F4G/JyY2Vrh19/X8+mImMEK5eOy
o0BMby7byUj98WmcUvNCiXbC6F45QTmkwEhMqWns0JZQY+/XeDhEcg+lJvz9Eyo2
aGgPsye1o3DpyXnyfJWAWMhOz7cikS5X2adesbgI86PhEHBXPIJ1v13ZdfCExmdd
M1fLPhLyR54fGaY+7/X8P9AZzPefAkwizeXwe9ii6/a08vWoiE4=
-----END CERTIFICATE-----
```
UNIT TEXT:
<<<
Non-PEM content may appear before or after the CERTIFICATE PEM blocks and is unvalidated,
to allow for explanatory text as described in section 5.2 of RFC7468.
>>>
Context after:
When encoded in JSON or YAML, this field is base-64 encoded.
A CertificateSigningRequest containing the example certificate above would look like this:

----- UNIT 22 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.19" state="stable"]]
UNIT TEXT:
<<<
The Certificates API enables automation of
[X.509](https://www.itu.int/rec/T-REC-X.509) credential provisioning by providing
a programmatic interface for clients of the Kubernetes API to request and obtain
X.509 certificates from a Certificate Authority (CA).
>>>
Context after:
A CertificateSigningRequest (CSR) resource is used to request that a certificate be signed
by a denoted signer, after which the request may be approved or denied before
finally being signed.

----- UNIT 23 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Download and install CFSSL
Type: paragraph
UNIT TEXT:
<<<
The cfssl tools used in this example can be downloaded at
[https://pkg.cfssl.org/](https://pkg.cfssl.org/).
>>>

----- UNIT 24 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Add to kubeconfig
Type: paragraph
Context before:
The last step is to add this user into the kubeconfig file.
This example assumes the key and certificate files are located at "/home/vagrant/work/".
UNIT TEXT:
<<<
First, you need to add new credentials:
>>>
Context after:
```
kubectl config set-credentials john --client-key=/home/vagrant/work/john.key --client-certificate=/home/vagrant/work/john.crt --embed-certs=true

```

----- UNIT 25 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > What's next
Type: list
UNIT TEXT:
<<<
* Read [Manage TLS Certificates in a Cluster](/docs/tasks/tls/managing-tls-in-a-cluster/)
* View the source code for the kube-controller-manager built in [signer](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/signer/cfssl_signer.go)
* View the source code for the kube-controller-manager built in [approver](https://github.com/kubernetes/kubernetes/blob/32ec6c212ec9415f604ffc1f4c1f29b782968ff1/pkg/controller/certificates/approver/sarapprove.go)
* For details of X.509 itself, refer to [RFC 5280](https://tools.ietf.org/html/rfc5280#section-3.1) section 3.1
* For information on the syntax of PKCS#10 certificate signing requests, refer to [RFC 2986](https://tools.ietf.org/html/rfc2986)
>>>

----- UNIT 26 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Add to kubeconfig
Type: paragraph
Context before:
```
kubectl config set-context john --cluster=kubernetes --user=john
```
UNIT TEXT:
<<<
To test it, change the context to `john`:
>>>
Context after:
```
kubectl config use-context john
```

----- UNIT 27 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signers > Kubernetes signers
Type: paragraph
Context before:
`signerName` as `kubernetes.io/legacy-unknown`.
   Never auto-approved by kube-controller-manager.
    1. Trust distribution: None. There is no standard trust or distribution for this signer in a Kubernetes cluster.
    1. Permitted subjects - any
    1. Permitted x509 extensions - honors subjectAltName and key usage extensions and discards other extensions.
    1. Permitted key usages - any
    1. Expiration/certificate lifetime - set by the `--cluster-signing-duration` option for the
       kube-controller-manager implementation of this signer.
    1. CA bit allowed/disallowed - not allowed.
UNIT TEXT:
<<<
Note:
Failures for all of these are only reported in kube-controller-manager logs.
>>>
Context after:
Distribution of trust happens out of band for these signers. Any trust outside of those described above are strictly
coincidental. For instance, some distributions may honor `kubernetes.io/legacy-unknown` as client certificates for the
kube-apiserver, but this is not a standard.
None of these usages are related to ServiceAccount token secrets `.data[ca.crt]` in any way. That CA bundle is only
guaranteed to verify a connection to the API server using the default service (`kubernetes.default.svc`).

----- UNIT 28 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user
Type: paragraph
UNIT TEXT:
<<<
A few steps are required in order to get a normal user to be able to
authenticate and invoke an API. First, this user must have certificate issued
by the Kubernetes cluster, and then present that Certificate to the API call
as the Certificate Header or through the kubectl.
>>>

----- UNIT 29 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Create Role and RoleBinding
Type: paragraph
UNIT TEXT:
<<<
With the certificate created. it is time to define the Role and RoleBinding for
this user to access Kubernetes cluster resources.
>>>
Context after:
This is a sample script to create a Role for this new user:

----- UNIT 30 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Download the Certificate and Use It
Type: paragraph
Context before:
```none
NAME                  AGE       REQUESTOR               CONDITION
my-svc.my-namespace   10m       yourname@example.com    Approved,Issued
```
UNIT TEXT:
<<<
You can download the issued certificate and save it to a `server.crt` file
by running the following:
>>>
Context after:
```shell
kubectl get csr my-svc.my-namespace -o jsonpath='{.status.certificate}' \
    | base64 --decode > server.crt
```

----- UNIT 31 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Create Role and RoleBinding
Type: code_block
Context before:
This is a sample command to create a RoleBinding for this new user:
UNIT TEXT:
<<<
```shell
kubectl create rolebinding developer-binding-john --role=developer --user=john
```
>>>

----- UNIT 32 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.19" state="stable"]]
>>>
Context after:
The Certificates API enables automation of
[X.509](https://www.itu.int/rec/T-REC-X.509) credential provisioning by providing
a programmatic interface for clients of the Kubernetes API to request and obtain
X.509 certificates from a Certificate Authority (CA).

----- UNIT 33 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Create CertificateSigningRequest
Type: list
Context before:
Some points to note:
UNIT TEXT:
<<<
- `usages` has to be '`client auth`'
- `request` is the base64 encoded value of the CSR file content.
  You can get the content using this command: ```cat john.csr | base64 | tr -d "\n"```
>>>

----- UNIT 34 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Trusting TLS in a Cluster
Type: paragraph
UNIT TEXT:
<<<
Trusting the custom CA from an application running as a pod usually requires
some extra application configuration. You will need to add the CA certificate
bundle to the list of CA certificates that the TLS client or server trusts. For
example, you would do this with a golang TLS config by parsing the certificate
chain and adding the parsed certificates to the `RootCAs` field in the
[`tls.Config`](https://godoc.org/crypto/tls#Config) struct.
>>>
Context after:
You can distribute the CA certificate as a
[ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap) that your
pods have access to use.

----- UNIT 35 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Normal user > Approve certificate signing request
Type: paragraph
UNIT TEXT:
<<<
Use kubectl to create a CSR and approve it.
>>>
Context after:
Get the list of CSRs:

----- UNIT 36 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Approval or rejection > Approval or rejection using `kubectl`
Type: paragraph
Context before:
```shell
kubectl certificate approve <certificate-signing-request-name>
```
UNIT TEXT:
<<<
Likewise, to deny a CSR:
>>>
Context after:
```shell
kubectl certificate deny <certificate-signing-request-name>
```

Now answer with 36 JSON lines, n = 1..36.