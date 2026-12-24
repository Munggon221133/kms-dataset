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
{"batch": "batch_092", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_092". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: To enable the built-in signer, pass --cluster-signing-cert-file and --cluster-signing-key-file to the controller manager.
Old value: --cluster-signing-key-file
New value: --cluster-signing-private-key-file

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -228,5 +228,8 @@
 enable it, pass the `--cluster-signing-cert-file` and
-`--cluster-signing-key-file` parameters to the controller manager with paths to
+`--cluster-signing-private-key-file` parameters to the controller manager with paths to
 your Certificate Authority's keypair.
 
-
+Starting with Kubernetes v1.21, `--cluster-signing-private-key-file` replaces
+`--cluster-signing-key-file`; `--cluster-signing-key-file` is no longer supported.
+
+
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: paragraph
Context before:
Warning:
`kubeadm` cannot manage certificates signed by an external CA.
UNIT TEXT:
<<<
Note:
`kubelet.conf` is not included in the list above because kubeadm configures kubelet for automatic certificate renewal.
>>>
Context after:
Warning:
On nodes created with `kubeadm init`, prior to kubeadm version 1.17, there is a
[bug](https://github.com/kubernetes/kubeadm/issues/1753) where you manually have to modify the contents of `kubelet.conf`. After `kubeadm init` finishes, you should update `kubelet.conf` to point to the
rotated kubelet client certificates, by replacing `client-certificate-data` and `client-key-data` with:

----- UNIT 2 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Request signing process
Type: paragraph
Context before:
The CertificateSigningRequest resource type allows a client to ask for an X.509 certificate
be issued, based on a signing request.
The CertificateSigningRequest object includes a PEM-encoded PKCS#10 signing request in
the `spec.request` field. The CertificateSigningRequest denotes the signer (the
recipient that the request is being made to) using the `spec.signerName` field.
Note that `spec.signerName` is a required key after API version `certificates.k8s.io/v1`.
UNIT TEXT:
<<<
Once created, a CertificateSigningRequest must be approved before it can be signed.
Depending on the signer selected, a CertificateSigningRequest may be automatically approved
by a controller.
Otherwise, a CertificateSigningRequest must be manually approved either via the REST API (or client-go)
or by running `kubectl certificate approve`. Likewise, a CertificateSigningRequest may also be denied,
which tells the configured signer that it must not sign the request.
>>>
Context after:
For certificates that have been approved, the next step is signing. The relevant signing controller
first validates that the signing conditions are met and then creates a certificate.
The signing controller then updates the CertificateSigningRequest, storing the new certificate into
the `status.certificate` field of the existing CertificateSigningRequest object. The
`status.certificate` field is either empty or contains a X.509 certificate, encoded in PEM format.
The CertificateSigningRequest `status.certificate` field is empty until the signer does this.

----- UNIT 3 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API > Approve certificate signing requests (CSR)
Type: paragraph
Context before:
If you set up an external signer, certificate signing requests (CSRs) are automatically approved.
UNIT TEXT:
<<<
Otherwise, you must manually approve certificates with the [`kubectl certificate`](/docs/setup/best-practices/certificates/) command. e.g.
>>>
Context after:
```shell
kubectl certificate approve kubeadm-cert-kube-apiserver-ld526
```

----- UNIT 4 -----
Page: tasks/administer-cluster/safely-drain-node.md
Section: Safely Drain a Node > Stuck evictions
Type: list
Context before:
In this case, there are two potential solutions:
UNIT TEXT:
<<<
- Abort or pause the automated operation. Investigate the reason for the stuck application,
  and restart the automation.
- After a suitably long wait, `DELETE` the Pod from your cluster's control plane, instead
  of using the eviction API.
>>>
Context after:
Kubernetes does not specify what the behavior should be in this case; it is up to the
application owners and cluster owners to establish an agreement on behavior in these cases.

----- UNIT 5 -----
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

----- UNIT 6 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with external CA > Create certificate signing requests (CSR)
Type: paragraph
Context before:
Certificates can be renewed with `kubeadm certs renew --csr-only`.
As with `kubeadm init`, an output directory can be specified with the `--csr-dir` flag.
UNIT TEXT:
<<<
A CSR contains a certificate's name, domains, and IPs, but it does not specify usages.
It is the responsibility of the CA to specify [the correct cert usages](/docs/setup/best-practices/certificates/#all-certificates)
when issuing a certificate.
>>>
Context after:
* In `openssl` this is done with the
  [`openssl ca` command](https://superuser.com/questions/738612/openssl-ca-keyusage-extension).
* In `cfssl` you specify
  [usages in the config file](https://github.com/cloudflare/cfssl/blob/master/doc/cmd/cfssl.txt#L170).

----- UNIT 7 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API > Set up a signer
Type: code_block
Context before:
If you're creating a new cluster, you can use a kubeadm [configuration file](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2):
UNIT TEXT:
<<<
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
controllerManager:
  extraArgs:
    cluster-signing-cert-file: /etc/kubernetes/pki/ca.crt
    cluster-signing-key-file: /etc/kubernetes/pki/ca.key
```
>>>

----- UNIT 8 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API
Type: paragraph
UNIT TEXT:
<<<
This section provide more details about how to execute manual certificate renewal using the Kubernetes certificates API.
>>>
Context after:
Caution:
These are advanced topics for users who need to integrate their organization's certificate infrastructure into a kubeadm-built cluster. If the default kubeadm configuration satisfies your needs, you should let kubeadm manage certificates instead.

----- UNIT 9 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Manual certificate renewal
Type: paragraph
Context before:
This command performs the renewal using CA (or front-proxy-CA) certificate and key stored in `/etc/kubernetes/pki`.
UNIT TEXT:
<<<
Warning:
If you are running an HA cluster, this command needs to be executed on all the control-plane nodes.
>>>
Context after:
Note:
`certs renew` uses the existing certificates as the authoritative source for attributes (Common Name, Organization, SAN, etc.) instead of the kubeadm-config ConfigMap. It is strongly recommended to keep them both in sync.

----- UNIT 10 -----
Page: tasks/administer-cluster/developing-cloud-controller-manager.md
Section: Developing Cloud Controller Manager > Developing > Out of tree
Type: paragraph
Context before:
atisfies [cloudprovider.Interface](https://github.com/kubernetes/cloud-provider/blob/master/cloud.go).
2. Use [`main.go` in cloud-controller-manager](https://github.com/kubernetes/kubernetes/blob/master/cmd/cloud-controller-manager/controller-manager.go) from Kubernetes core as a template for your `main.go`. As mentioned above, the only difference should be the cloud package that will be imported.
3. Import your cloud package in `main.go`, ensure your package has an `init` block to run [`cloudprovider.RegisterCloudProvider`](https://github.com/kubernetes/cloud-provider/blob/master/plugins.go).
UNIT TEXT:
<<<
Many cloud providers publish their controller manager code as open source. If you are creating
a new cloud-controller-manager from scratch, you could take an existing out-of-tree cloud
controller manager as your starting point.
>>>

----- UNIT 11 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API > Create certificate signing requests (CSR)
Type: paragraph
Context before:
```shell
sudo kubeadm certs renew apiserver --use-api &
```
UNIT TEXT:
<<<
The output is similar to this:
>>>
Context after:
```
[1] 2890
[certs] certificate request "kubeadm-cert-kube-apiserver-ld526" created
```

----- UNIT 12 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Using custom certificates
Type: paragraph
Context before:
By default, kubeadm generates all the certificates needed for a cluster to run.
You can override this behavior by providing your own certificates.
UNIT TEXT:
<<<
To do so, you must place them in whatever directory is specified by the
`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.
>>>
Context after:
If a given certificate and private key pair exists before running `kubeadm init`,
kubeadm does not overwrite them. This means you can, for example, copy an existing
CA into `/etc/kubernetes/pki/ca.crt` and `/etc/kubernetes/pki/ca.key`,
and kubeadm will use this CA for signing the rest of the certificates.

----- UNIT 13 -----
Page: reference/access-authn-authz/certificate-signing-requests.md
Section: Certificate Signing Requests > Signers
Type: paragraph
Context before:
ior when a disallowed extension is requested.
1. **Permitted key usages / extended key usages**: any restrictions on and behavior when usages different than the signer-determined usages are specified in the CSR.
1. **Expiration/certificate lifetime**: whether it is fixed by the signer, configurable by the admin, determined by the CSR object etc
   and the behavior when an expiration is different than the signer-determined expiration that is specified in the CSR.
1. **CA bit allowed/disallowed**: and behavior if a CSR contains a request a for a CA certificate when the signer does not permit it.
UNIT TEXT:
<<<
Commonly, the `status.certificate` field contains a single PEM-encoded X.509
certificate once the CSR is approved and the certificate is issued. Some
signers store multiple certificates into the `status.certificate` field. In
that case, the documentation for the signer should specify the meaning of
additional certificates; for example, this might be the certificate plus
intermediates to be presented during TLS handshakes.
>>>
Context after:
The PKCS#10 signing request format doesn't allow to specify a certificate
expiration or lifetime. The expiration or lifetime therefore has to be set
through e.g. an annotation on the CSR object. While it's theoretically
possible for a signer to use that expiration date, there is currently no
known implementation that does. (The built-in signers all use the same
`ClusterSigningDuration` configuration option, which defaults to 1 year,
and can be changed with the `--cluster-signing-duration` command-line
flag of the kube-controller-manager.)

----- UNIT 14 -----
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

----- UNIT 15 -----
Page: concepts/storage/volumes.md
Section: Volumes > Types of Volumes > vsphereVolume > vSphere CSI migration
Type: paragraph
Context before:
This also requires minimum vSphere vCenter/ESXi Version to be 7.0u1 and minimum HW Version to be VM version 15.
UNIT TEXT:
<<<
Note:
The following StorageClass parameters from the built-in `vsphereVolume` plugin are not supported by the vSphere CSI driver:
>>>
Context after:
* `diskformat`
* `hostfailurestotolerate`
* `forceprovisioning`
* `cachereservation`
* `diskstripes`
* `objectspacereservation`
* `iopslimit`

----- UNIT 16 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Manual certificate renewal
Type: paragraph
Context before:
Note:
`certs renew` uses the existing certificates as the authoritative source for attributes (Common Name, Organization, SAN, etc.) instead of the kubeadm-config ConfigMap. It is strongly recommended to keep them both in sync.
UNIT TEXT:
<<<
`kubeadm certs renew` provides the following options:
>>>
Context after:
The Kubernetes certificates normally reach their expiration date after one year.

----- UNIT 17 -----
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

----- UNIT 18 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
Context before:
This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.
UNIT TEXT:
<<<
Note:
It is a best practice to upgrade your cluster frequently in order to stay secure.
>>>
Context after:
If you have more complex requirements for certificate renewal, you can opt out from the default behavior by passing `--certificate-renewal=false` to `kubeadm upgrade apply` or to `kubeadm upgrade node`.

----- UNIT 19 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with the Kubernetes certificates API > Set up a signer
Type: paragraph
Context before:
The built-in signer is part of [`kube-controller-manager`](/docs/reference/command-line-tools-reference/kube-controller-manager/).
UNIT TEXT:
<<<
To activate the built-in signer, you must pass the `--cluster-signing-cert-file` and `--cluster-signing-key-file` flags.
>>>
Context after:
If you're creating a new cluster, you can use a kubeadm [configuration file](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2):

----- UNIT 20 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Certificate authority (CA) rotation
Type: paragraph
UNIT TEXT:
<<<
Kubeadm does not support rotation or replacement of CA certificates out of the box.
>>>
Context after:
For more information about manual rotation or replacement of CA, see [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/).

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs
Type: paragraph
UNIT TEXT:
<<<
`kubeadm certs` provides utilities for managing certificates.
For more details on how these commands can be used, see
[Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
>>>

----- UNIT 23 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Download the Certificate and Use It
Type: code_block
Context before:
You can download the issued certificate and save it to a `server.crt` file
by running the following:
UNIT TEXT:
<<<
```shell
kubectl get csr my-svc.my-namespace -o jsonpath='{.status.certificate}' \
    | base64 --decode > server.crt
```
>>>
Context after:
Now you can use `server.crt` and `server-key.pem` as the keypair to start
your HTTPS server.

----- UNIT 24 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Create a Certificate Signing Request object to send to the Kubernetes API
Type: paragraph
Context before:
Notice that the `server.csr` file created in step 1 is base64 encoded
and stashed in the `.spec.request` field. We are also requesting a
certificate with the "digital signature", "key encipherment", and "server
auth" key usages, signed by the `kubernetes.io/kubelet-serving` signer.
A specific `signerName` must be requested.
View documentation for [supported signer names](/docs/reference/access-authn-authz/certificate-signing-requests/#signers)
for more information.
UNIT TEXT:
<<<
The CSR should now be visible from the API in a Pending state. You can see
it by running:
>>>
Context after:
```shell
kubectl describe csr my-svc.my-namespace
```

----- UNIT 25 -----
Page: reference/access-authn-authz/bootstrap-tokens.md
Section: Authenticating with Bootstrap Tokens > ConfigMap Signing
Type: paragraph
Context before:
In addition to authentication, the tokens can be used to sign a ConfigMap. This
is used early in a cluster bootstrap process before the client trusts the API
server. The signed ConfigMap can be authenticated by the shared token.
UNIT TEXT:
<<<
Enable ConfigMap signing by enabling the `bootstrapsigner` controller on the
Controller Manager.
>>>
Context after:
```
--controllers=*,bootstrapsigner
```

----- UNIT 26 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: paragraph
Context before:
The command shows expiration/residual time for the client certificates in the `/etc/kubernetes/pki` folder and for the client certificate embedded in the KUBECONFIG files used by kubeadm (`admin.conf`, `controller-manager.conf` and `scheduler.conf`).
UNIT TEXT:
<<<
Additionally, kubeadm informs the user if the certificate is externally managed; in this case, the user should take care of managing certificate renewal manually/using other tools.
>>>
Context after:
Warning:
`kubeadm` cannot manage certificates signed by an external CA.

----- UNIT 27 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Certificate authority (CA) rotation
Type: paragraph
Context before:
Kubeadm does not support rotation or replacement of CA certificates out of the box.
UNIT TEXT:
<<<
For more information about manual rotation or replacement of CA, see [manual rotation of CA certificates](/docs/tasks/tls/manual-rotation-of-ca-certificates/).
>>>

----- UNIT 28 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > A Note to Cluster Administrators
Type: paragraph
UNIT TEXT:
<<<
This tutorial assumes that a signer is setup to serve the certificates API. The
Kubernetes controller manager provides a default implementation of a signer. To
enable it, pass the `--cluster-signing-cert-file` and
`--cluster-signing-key-file` parameters to the controller manager with paths to
your Certificate Authority's keypair.
>>>

----- UNIT 29 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifests for control plane components > Controller manager
Type: list
Context before:
Other flags that are set unconditionally are:
UNIT TEXT:
<<<
- `--controllers` enabling all the default controllers plus `BootstrapSigner` and `TokenCleaner` controllers for TLS bootstrap.
   See [TLS Bootstrapping](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/) for more details
 - `--use-service-account-credentials` to `true`
 - Flags for using certificates generated in previous steps:
    - `--root-ca-file` to `ca.crt`
    - `--cluster-signing-cert-file` to `ca.crt`, if External CA mode is disabled, otherwise to `""`
    - `--cluster-signing-key-file` to `ca.key`, if External CA mode is disabled, otherwise to `""`
    - `--service-account-private-key-file` to `sa.key`
>>>

----- UNIT 30 -----
Page: tasks/administer-cluster/running-cloud-controller.md
Section: Cloud Controller Manager Administration > What's next
Type: paragraph
UNIT TEXT:
<<<
To build and develop your own cloud controller manager, read [Developing Cloud Controller Manager](/docs/tasks/administer-cluster/developing-cloud-controller-manager/).
>>>

----- UNIT 31 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > Trusting TLS in a Cluster
Type: paragraph
Context before:
Trusting the custom CA from an application running as a pod usually requires
some extra application configuration. You will need to add the CA certificate
bundle to the list of CA certificates that the TLS client or server trusts. For
example, you would do this with a golang TLS config by parsing the certificate
chain and adding the parsed certificates to the `RootCAs` field in the
[`tls.Config`](https://godoc.org/crypto/tls#Config) struct.
UNIT TEXT:
<<<
You can distribute the CA certificate as a
[ConfigMap](/docs/tasks/configure-pod-container/configure-pod-configmap) that your
pods have access to use.
>>>

----- UNIT 32 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
Context before:
kubeadm renews all the certificates during control plane [upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
UNIT TEXT:
<<<
This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.
>>>
Context after:
Note:
It is a best practice to upgrade your cluster frequently in order to stay secure.

----- UNIT 33 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: paragraph
Context before:
Additionally, kubeadm informs the user if the certificate is externally managed; in this case, the user should take care of managing certificate renewal manually/using other tools.
UNIT TEXT:
<<<
Warning:
`kubeadm` cannot manage certificates signed by an external CA.
>>>
Context after:
Note:
`kubelet.conf` is not included in the list above because kubeadm configures kubelet for automatic certificate renewal.

----- UNIT 34 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Automatic certificate renewal
Type: paragraph
UNIT TEXT:
<<<
kubeadm renews all the certificates during control plane [upgrade](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).
>>>
Context after:
This feature is designed for addressing the simplest use cases;
if you don't have specific requirements on certificate renewal and perform Kubernetes version upgrades regularly (less than 1 year in between each upgrade), kubeadm will take care of keeping your cluster up to date and reasonably secure.

----- UNIT 35 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > Token Controller
Type: paragraph
Context before:
- watches ServiceAccount creation and creates a corresponding
  ServiceAccount token Secret to allow API access.
- watches ServiceAccount deletion and deletes all corresponding ServiceAccount
  token Secrets.
- watches ServiceAccount token Secret addition, and ensures the referenced
  ServiceAccount exists, and adds a token to the Secret if needed.
- watches Secret deletion and removes a reference from the corresponding
  ServiceAccount if needed.
UNIT TEXT:
<<<
You must pass a service account private key file to the token controller in
the `kube-controller-manager` using the `--service-account-private-key-file`
flag. The private key is used to sign generated service account tokens.
Similarly, you must pass the corresponding public key to the `kube-apiserver`
using the `--service-account-key-file` flag. The public key will be used to
verify the tokens during authentication.
>>>

----- UNIT 36 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: paragraph
UNIT TEXT:
<<<
You can use the `check-expiration` subcommand to check when certificates expire:
>>>
Context after:
```
kubeadm certs check-expiration
```

----- UNIT 37 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Check certificate expiration
Type: code_block
Context before:
You can use the `check-expiration` subcommand to check when certificates expire:
UNIT TEXT:
<<<
```
kubeadm certs check-expiration
```
>>>
Context after:
The output is similar to this:

----- UNIT 38 -----
Page: tasks/tls/managing-tls-in-a-cluster.md
Section: Manage TLS Certificates in a Cluster > A Word of Warning on the Approval Permission
Type: paragraph
UNIT TEXT:
<<<
The ability to approve CSRs decides who trusts whom within your environment. The
ability to approve CSRs should not be granted broadly or lightly. The
requirements of the challenge noted in the previous section and the
repercussions of issuing a specific certificate should be fully understood
before granting this permission.
>>>

----- UNIT 39 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Using custom certificates
Type: paragraph
UNIT TEXT:
<<<
By default, kubeadm generates all the certificates needed for a cluster to run.
You can override this behavior by providing your own certificates.
>>>
Context after:
To do so, you must place them in whatever directory is specified by the
`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.

----- UNIT 40 -----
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

Now answer with 40 JSON lines, n = 1..40.