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
You will label 34 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 34 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_065", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_065". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The kubeadm certificate directory is configurable using the --cert-dir flag.
Old value: --cert-dir
New value: --pki-dir

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -27,4 +27,7 @@
 To do so, you must place them in whatever directory is specified by the
-`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
+`--pki-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
 By default this is `/etc/kubernetes/pki`.
+
+Starting with Kubernetes v1.21, the `--pki-dir` flag replaces `--cert-dir`;
+`--cert-dir` is no longer supported.
 
~~~~

----- UNIT 1 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Where certificates are stored
Type: paragraph
UNIT TEXT:
<<<
If you install Kubernetes with kubeadm, certificates are stored in `/etc/kubernetes/pki`. All paths in this documentation are relative to that directory.
>>>

----- UNIT 2 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > Upgrading control plane nodes > Call "kubeadm upgrade"
Type: paragraph
Context before:
```
sudo kubeadm upgrade apply
```
UNIT TEXT:
<<<
Also calling `kubeadm upgrade plan` and upgrading the CNI provider plugin is no longer needed.
>>>

----- UNIT 3 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
Context before:
Note:
Hosts/SAN listed above are the recommended ones for getting a working cluster; if required by a specific setup, it is possible to add additional SANs on all the server certificates.
UNIT TEXT:
<<<
Note:
For kubeadm users only:
>>>
Context after:
* The scenario where you are copying to your cluster CA certificates without private keys is referred as external CA in the kubeadm documentation.
* If you are comparing the above list with a kubeadm generated PKI, please be aware that `kube-etcd`, `kube-etcd-peer` and `kube-etcd-healthcheck-client` certificates
  are not generated in case of external etcd.

----- UNIT 4 -----
Page: tasks/administer-cluster/access-cluster-api.md
Section: Access Clusters Using the Kubernetes API > Accessing the Kubernetes API > Directly accessing the REST API > Without kubectl proxy
Type: paragraph
Context before:
```shell
APISERVER=$(kubectl config view --minify -o jsonpath='{.clusters[0].cluster.server}')
TOKEN=$(kubectl get secret $(kubectl get serviceaccount default -o jsonpath='{.secrets[0].name}') -o jsonpath='{.data.token}' | base64 --decode )
curl $APISERVER/api --header "Authorization: Bearer $TOKEN" --insecure
{
  "kind": "APIVersions",
  "versions": [
    "v1"
  ],
  "serverAddressByClientCIDRs": [
    {
      "clientCIDR": "0.0.0.0/0",
      "serverAddress": "10.0.1.149:443"
    }
  ]
}
```
UNIT TEXT:
<<<
The above example uses the `--insecure` flag. This leaves it subject to MITM
attacks. When kubectl accesses the cluster it uses a stored root certificate
and client certificates to access the server. (These are installed in the
`~/.kube` directory). Since cluster certificates are typically self-signed, it
may take special configuration to get your http client to use root
certificate.
>>>
Context after:
On some clusters, the API server does not require authentication; it may serve
on localhost, or be protected by a firewall. There is not a standard
for this. [Controlling Access to the Kubernetes API](/docs/concepts/security/controlling-access)
describes how you can configure this as a cluster administrator.

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Discovering what cluster CA to trust > Token-based discovery with CA pinning
Type: paragraph
UNIT TEXT:
<<<
This is the default mode in kubeadm. In this mode, kubeadm downloads
the cluster configuration (including root CA) and validates it using the token
as well as validating that the root CA public key matches the provided hash and
that the API server certificate is valid under the root CA.
>>>
Context after:
The CA key hash has the format `sha256:<hex_encoded_hash>`. By default, the hash value is returned in the `kubeadm join` command printed at the end of `kubeadm init` or in the output of `kubeadm token create --print-join-command`. It is in a standard format (see [RFC7469](https://tools.ietf.org/html/rfc7469#section-2.4)) and can also be calculated by 3rd party tools or provisioning systems. For example, using the OpenSSL CLI:

----- UNIT 6 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Known issues
Type: paragraph
UNIT TEXT:
<<<
Some Linux distributions (e.g. Ubuntu) use a local DNS resolver by default (systemd-resolved).
Systemd-resolved moves and replaces `/etc/resolv.conf` with a stub file that can cause a fatal forwarding
loop when resolving names in upstream servers. This can be fixed manually by using kubelet's `--resolv-conf` flag
to point to the correct `resolv.conf` (With `systemd-resolved`, this is `/run/systemd/resolve/resolv.conf`).
kubeadm automatically detects `systemd-resolved`, and adjusts the kubelet flags accordingly.
>>>
Context after:
Kubernetes installs do not configure the nodes' `resolv.conf` files to use the
cluster DNS by default, because that process is inherently distribution-specific.
This should probably be implemented eventually.

----- UNIT 7 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Using custom certificates
Type: paragraph
Context before:
To do so, you must place them in whatever directory is specified by the
`--cert-dir` flag or the `certificatesDir` field of kubeadm's `ClusterConfiguration`.
By default this is `/etc/kubernetes/pki`.
UNIT TEXT:
<<<
If a given certificate and private key pair exists before running `kubeadm init`,
kubeadm does not overwrite them. This means you can, for example, copy an existing
CA into `/etc/kubernetes/pki/ca.crt` and `/etc/kubernetes/pki/ca.key`,
and kubeadm will use this CA for signing the rest of the certificates.
>>>

----- UNIT 8 -----
Page: setup/production-environment/container-runtimes.md
Section: Container runtimes > Container runtimes > containerd
Type: code_block
Context before:
```shell
## Install containerd
sudo yum update -y && sudo yum install -y containerd.io
```
UNIT TEXT:
<<<
```shell
## Configure containerd
sudo mkdir -p /etc/containerd
sudo containerd config default > /etc/containerd/config.toml
```
>>>
Context after:
```shell
# Restart containerd
sudo systemctl restart containerd
```

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs > kubeadm certs
Type: paragraph
UNIT TEXT:
<<<
A collection of operations for operating Kubernetes certificates.
>>>

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase certs
Type: paragraph
UNIT TEXT:
<<<
Can be used to create all required certificates by kubeadm.
>>>

----- UNIT 11 -----
Page: concepts/security/overview.md
Section: Overview of Cloud Native Security > Container
Type: table
Context before:
Container security is outside the scope of this guide. Here are general recommendations and
links to explore this topic:
UNIT TEXT:
<<<
Area of Concern for Containers | Recommendation |
------------------------------ | -------------- |
Container Vulnerability Scanning and OS Dependency Security | As part of an image build step, you should scan your containers for known vulnerabilities.
Image Signing and Enforcement | Sign container images to maintain a system of trust for the content of your containers.
Disallow privileged users | When constructing containers, consult your documentation for how to create users inside of the containers that have the least level of operating system privilege necessary in order to carry out the goal of the container.
>>>

----- UNIT 12 -----
Page: reference/setup-tools/kubeadm/kubeadm-join.md
Section: kubeadm join > Using join phases with kubeadm
Type: paragraph
Context before:
```shell
kubeadm join phase kubelet-start --help
```
UNIT TEXT:
<<<
Similar to the [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init/#init-phases)
command, `kubeadm join phase` allows you to skip a list of phases using the `--skip-phases` flag.
>>>
Context after:
For example:

----- UNIT 13 -----
Page: setup/release/notes.md
Section: v1.20 Release Notes > v1.20.0 > What's New (Major Themes) > CSI Volume Snapshot graduates to General Availability
Type: paragraph
UNIT TEXT:
<<<
CSI Volume Snapshot moves to GA in the 1.20 release. This feature provides a standard way to trigger volume snapshot operations in Kubernetes and allows Kubernetes users to incorporate snapshot operations in a portable manner on any Kubernetes environment regardless of supporting underlying storage providers.
Additionally, these Kubernetes snapshot primitives act as basic building blocks that unlock the ability to develop advanced, enterprise grade, storage administration features for Kubernetes: including application or cluster level backup solutions.
Note that snapshot support will require Kubernetes distributors to bundle the Snapshot controller, Snapshot CRDs, and validation webhook. In addition, a CSI driver supporting the snapshot functionality must also be deployed on the cluster.
>>>

----- UNIT 14 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > How does the Horizontal Pod Autoscaler work? > Algorithm Details
Type: paragraph
Context before:
When scaling on CPU, if any pod has yet to become ready (i.e. it's still
initializing) *or* the most recent metric point for the pod was before it
became ready, that pod is set aside as well.
UNIT TEXT:
<<<
Due to technical constraints, the HorizontalPodAutoscaler controller
cannot exactly determine the first time a pod becomes ready when
determining whether to set aside certain CPU metrics. Instead, it
considers a Pod "not yet ready" if it's unready and transitioned to
unready within a short, configurable window of time since it started.
This value is configured with the `--horizontal-pod-autoscaler-initial-readiness-delay` flag, and its default is 30
seconds. Once a pod has become ready, it considers any transition to
ready to be the first if it occurred within a longer, configurable time
since it started. This value is configured with the `--horizontal-pod-autoscaler-cpu-initialization-period` flag, and its
default is 5 minutes.
>>>
Context after:
The `currentMetricValue / desiredMetricValue` base scale ratio is then
calculated using the remaining pods not set aside or discarded from above.

----- UNIT 15 -----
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

----- UNIT 16 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Create custom objects
Type: paragraph
Context before:
After the CustomResourceDefinition object has been created, you can create
custom objects. Custom objects can contain custom fields. These fields can
contain arbitrary JSON.
In the following example, the `cronSpec` and `image` custom fields are set in a
custom object of kind `CronTab`. The kind `CronTab` comes from the spec of the
CustomResourceDefinition object you created above.
UNIT TEXT:
<<<
If you save the following YAML to `my-crontab.yaml`:
>>>
Context after:
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "* * * * */5"
  image: my-awesome-cron-image
```

----- UNIT 17 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Bootstrap Tokens
Type: paragraph
Context before:
```http
Authorization: Bearer 781292.db7bc3a58fc5f07e
```
UNIT TEXT:
<<<
You must enable the Bootstrap Token Authenticator with the
`--enable-bootstrap-token-auth` flag on the API Server. You must enable
the TokenCleaner controller via the `--controllers` flag on the Controller
Manager. This is done with something like `--controllers=*,tokencleaner`.
`kubeadm` will do this for you if you are using it to bootstrap a cluster.
>>>
Context after:
The authenticator authenticates as `system:bootstrap:<Token ID>`. It is
included in the `system:bootstrappers` group. The naming and groups are
intentionally limited to discourage users from using these tokens past
bootstrapping. The user names and group can be used (and are used by `kubeadm`)
to craft the appropriate authorization policies to support bootstrapping a
cluster.

----- UNIT 18 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
UNIT TEXT:
<<<
If you don't wish to copy the CA private keys to your cluster, you can generate all certificates yourself.
>>>
Context after:
Required certificates:

----- UNIT 19 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: list
Context before:
Kubeadm generates certificate and private key pairs for different purposes:
UNIT TEXT:
<<<
- A self signed certificate authority for the Kubernetes cluster saved into `ca.crt` file and `ca.key` private key file
 - A serving certificate for the API server, generated using `ca.crt` as the CA, and saved into `apiserver.crt` file with
   its private key `apiserver.key`. This certificate should contain following alternative names:
     - The Kubernetes service's internal clusterIP (the first address in the services CIDR, e.g. `10.96.0.1` if service subnet is `10.96.0.0/12`)
     - Kubernetes DNS names, e.g. `kubernetes.default.svc.cluster.local` if `--service-dns-domain` flag value is `cluster.local`, plus default DNS names `kubernetes.default.svc`, `kubernetes.default`, `kubernetes`
     - The node-name
     - The `--apiserver-advertise-address`
     - Additional alternative names specified by the user
 - A client certificate for the API server to connect to the kubelets securely, generated using `ca.crt` as the CA and saved into
   `apiserver-kubelet-client.crt` file with its private key `apiserver-kubelet-client.key`.
   This certificate should be in the `system:masters` organization
 - A private key for signing ServiceAccount Tokens saved into `sa.key` file along with its public key `sa.pub`
 - A certificate authority for the front proxy saved into `front-proxy-ca.crt` file with its key `front-proxy-ca.key`
 - A client cert for the front proxy client, generate using `front-proxy-ca.crt` as the CA and saved into `front-proxy-client.crt` file
   with its private key`front-proxy-client.key`
>>>
Context after:
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.

----- UNIT 20 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Specify multiple versions > Version priority
Type: paragraph
Context before:
Regardless of the order in which versions are defined in a
CustomResourceDefinition, the version with the highest priority is used by
kubectl as the default version to access objects. The priority is determined
by parsing the _name_ field to determine the version number, the stability
(GA, Beta, or Alpha), and the sequence within that stability level.
UNIT TEXT:
<<<
The algorithm used for sorting the versions is designed to sort versions in the
same way that the Kubernetes project sorts Kubernetes versions. Versions start with a
`v` followed by a number, an optional `beta` or `alpha` designation, and
optional additional numeric versioning information. Broadly, a version string might look
like `v2` or `v2beta1`. Versions are sorted using the following algorithm:
>>>
Context after:
- Entries that follow Kubernetes version patterns are sorted before those that
  do not.
- For entries that follow Kubernetes version patterns, the numeric portions of
  the version string is sorted largest to smallest.
- If the strings `beta` or `alpha` follow the first numeric portion, they sorted
  in that order, after the equivalent string without the `beta` or `alpha`
  suffix (which is presumed to be the GA version).
- If another number follows the `beta`, or `alpha`, those numbers are also
  sorted from largest to smallest.
- Strings that don't fit the above format are sorted alphabetic

----- UNIT 21 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Using kubeadm init with a configuration file
Type: paragraph
Context before:
Caution:
The config file is still considered beta and may change in future versions.
UNIT TEXT:
<<<
It's possible to configure `kubeadm init` with a configuration file instead of command
line flags, and some more advanced features may only be available as
configuration file options. This file is passed using the `--config` flag and it must
contain a `ClusterConfiguration` structure and optionally more structures separated by `---\n`
Mixing `--config` with others flags may not be allowed in some cases.
>>>
Context after:
The default configuration can be printed out using the
[kubeadm config print](/docs/reference/setup-tools/kubeadm/kubeadm-config/) command.

----- UNIT 22 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate the necessary certificates
Type: paragraph
Context before:
rt` as the CA and saved into
   `apiserver-kubelet-client.crt` file with its private key `apiserver-kubelet-client.key`.
   This certificate should be in the `system:masters` organization
 - A private key for signing ServiceAccount Tokens saved into `sa.key` file along with its public key `sa.pub`
 - A certificate authority for the front proxy saved into `front-proxy-ca.crt` file with its key `front-proxy-ca.key`
 - A client cert for the front proxy client, generate using `front-proxy-ca.crt` as the CA and saved into `front-proxy-client.crt` file
   with its private key`front-proxy-client.key`
UNIT TEXT:
<<<
Certificates are stored by default in `/etc/kubernetes/pki`, but this directory is configurable using the `--cert-dir` flag.
>>>
Context after:
Please note that:

----- UNIT 23 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-certs.md
Section: Certificate Management with kubeadm > Renew certificates with external CA > Create certificate signing requests (CSR)
Type: paragraph
Context before:
* In `openssl` this is done with the
  [`openssl ca` command](https://superuser.com/questions/738612/openssl-ca-keyusage-extension).
* In `cfssl` you specify
  [usages in the config file](https://github.com/cloudflare/cfssl/blob/master/doc/cmd/cfssl.txt#L170).
UNIT TEXT:
<<<
After a certificate is signed using your preferred method, the certificate and the private key must be copied to the PKI directory (by default `/etc/kubernetes/pki`).
>>>

----- UNIT 24 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: list
Context before:
Note:
For kubeadm users only:
UNIT TEXT:
<<<
* The scenario where you are copying to your cluster CA certificates without private keys is referred as external CA in the kubeadm documentation.
* If you are comparing the above list with a kubeadm generated PKI, please be aware that `kube-etcd`, `kube-etcd-peer` and `kube-etcd-healthcheck-client` certificates
  are not generated in case of external etcd.
>>>

----- UNIT 25 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually
Type: paragraph
UNIT TEXT:
<<<
If you don't want kubeadm to generate the required certificates, you can create them in either of the following ways.
>>>

----- UNIT 26 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs
Type: paragraph
UNIT TEXT:
<<<
`kubeadm certs` provides utilities for managing certificates.
For more details on how these commands can be used, see
[Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
>>>

----- UNIT 27 -----
Page: tasks/run-application/horizontal-pod-autoscale.md
Section: Horizontal Pod Autoscaler > How does the Horizontal Pod Autoscaler work? > Algorithm Details
Type: paragraph
Context before:
If multiple metrics are specified in a HorizontalPodAutoscaler, this
calculation is done for each metric, and then the largest of the desired
replica counts is chosen. If any of these metrics cannot be converted
into a desired replica count (e.g. due to an error fetching the metrics
from the metrics APIs) and a scale down is suggested by the metrics which
can be fetched, scaling is skipped. This means that the HPA is still capable
of scaling up if one or more metrics give a `desiredReplicas` greater than
the current value.
UNIT TEXT:
<<<
Finally, just before HPA scales the target, the scale recommendation is recorded. The
controller considers all recommendations within a configurable window choosing the
highest recommendation from within that window. This value can be configured using the `--horizontal-pod-autoscaler-downscale-stabilization` flag, which defaults to 5 minutes.
This means that scaledowns will occur gradually, smoothing out the impact of rapidly
fluctuating metric values.
>>>

----- UNIT 28 -----
Page: tasks/administer-cluster/kubeadm/kubeadm-upgrade.md
Section: Upgrading kubeadm clusters > How it works
Type: list
Context before:
`kubeadm upgrade node` does the following on additional control plane nodes:
UNIT TEXT:
<<<
- Fetches the kubeadm `ClusterConfiguration` from the cluster.
- Optionally backups the kube-apiserver certificate.
- Upgrades the static Pod manifests for the control plane components.
- Upgrades the kubelet configuration for this node.
>>>
Context after:
`kubeadm upgrade node` does the following on worker nodes:

----- UNIT 29 -----
Page: tasks/tls/certificate-rotation.md
Section: Configure Certificate Rotation for the Kubelet > Understanding the certificate rotation configuration
Type: paragraph
Context before:
Initially a certificate signing request from the kubelet on a node will have a
status of `Pending`. If the certificate signing requests meets specific
criteria, it will be auto approved by the controller manager, then it will have
a status of `Approved`. Next, the controller manager will sign a certificate,
issued for the duration specified by the
`--cluster-signing-duration` parameter, and the signed certificate
will be attached to the certificate signing requests.
UNIT TEXT:
<<<
The kubelet will retrieve the signed certificate from the Kubernetes API and
write that to disk, in the location specified by `--cert-dir`. Then the kubelet
will use the new certificate to connect to the Kubernetes API.
>>>
Context after:
As the expiration of the signed certificate approaches, the kubelet will
automatically issue a new certificate signing request, using the Kubernetes
API. Again, the controller manager will automatically approve the certificate
request and attach a signed certificate to the certificate signing request. The
kubelet will retrieve the new signed certificate from the Kubernetes API and
write that to disk. Then it will update the connections it has to the
Kubernetes API to reconnect using the new certificate.

----- UNIT 30 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
Context before:
[1]: any other IP or DNS name you contact your cluster on (as used by [kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/)
the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
`kubernetes.default.svc.cluster`, `kubernetes.default.svc.cluster.local`)
UNIT TEXT:
<<<
where `kind` maps to one or more of the [x509 key usage](https://godoc.org/k8s.io/api/certificates/v1beta1#KeyUsage) types:
>>>
Context after:
| kind | Key usage |
|--------|---------------------------------------------------------------------------------|
| server | digital signature, key encipherment, server auth |
| client | digital signature, key encipherment, client auth |

----- UNIT 31 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > All certificates
Type: paragraph
Context before:
---------------|---------------------------------------------|
| kube-etcd | etcd-ca | | server, client | `localhost`, `127.0.0.1` |
| kube-etcd-peer | etcd-ca | | server, client | `<hostname>`, `<Host_IP>`, `localhost`, `127.0.0.1` |
| kube-etcd-healthcheck-client | etcd-ca | | client | |
| kube-apiserver-etcd-client | etcd-ca | system:masters | client | |
| kube-apiserver | kubernetes-ca | | server | `<hostname>`, `<Host_IP>`, `<advertise_IP>`, `[1]` |
| kube-apiserver-kubelet-client | kubernetes-ca | system:masters | client | |
| front-proxy-client | kubernetes-front-proxy-ca | | client | |
UNIT TEXT:
<<<
[1]: any other IP or DNS name you contact your cluster on (as used by [kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/)
the load balancer stable IP and/or DNS name, `kubernetes`, `kubernetes.default`, `kubernetes.default.svc`,
`kubernetes.default.svc.cluster`, `kubernetes.default.svc.cluster.local`)
>>>
Context after:
where `kind` maps to one or more of the [x509 key usage](https://godoc.org/k8s.io/api/certificates/v1beta1#KeyUsage) types:

----- UNIT 32 -----
Page: setup/production-environment/tools/kubeadm/control-plane-flags.md
Section: Customizing control plane configuration with kubeadm
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.12" state="stable"]]
UNIT TEXT:
<<<
The kubeadm `ClusterConfiguration` object exposes the field `extraArgs` that can override the default flags passed to control plane
components such as the APIServer, ControllerManager and Scheduler. The components are defined using the following fields:
>>>
Context after:
- `apiServer`
- `controllerManager`
- `scheduler`

----- UNIT 33 -----
Page: tasks/administer-cluster/namespaces-walkthrough.md
Section: Namespaces Walkthrough > Create pods in each namespace
Type: paragraph
Context before:
```shell
kubectl config use-context prod
```
UNIT TEXT:
<<<
The `production` namespace should be empty, and the following commands should return nothing.
>>>
Context after:
```shell
kubectl get deployment
kubectl get pods
```

----- UNIT 34 -----
Page: setup/best-practices/certificates.md
Section: PKI certificates and requirements > Configure certificates manually > Certificate paths
Type: paragraph
UNIT TEXT:
<<<
Certificates should be placed in a recommended path (as used by [kubeadm](/docs/reference/setup-tools/kubeadm/kubeadm/)).
Paths should be specified using the given argument regardless of location.
>>>
Context after:
| Default CN | recommended key path | recommended cert path | command | key argument | cert argument |
|------------------------------|------------------------------|-----------------------------|----------------|------------------------------|-------------------------------------------|
| etcd-ca | etcd/ca.key | etcd/ca.crt | kube-apiserver | | --etcd-cafile |
| kube-apiserver-etcd-client | apiserver-etcd-client.key | apiserver-etcd-client.crt | kube-apiserver | --etcd-keyfile | --etcd-certfile |
| kubernetes-ca | ca.key | ca.crt | kube-apiserver | | --client-ca-file |
| kubernetes-ca | ca.ke

Now answer with 34 JSON lines, n = 1..34.