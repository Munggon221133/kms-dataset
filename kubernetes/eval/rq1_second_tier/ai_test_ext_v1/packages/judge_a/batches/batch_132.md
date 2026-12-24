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
{"batch": "batch_132", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_132". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The DNS Service is named kube-dns for both CoreDNS and kube-dns deployments.
Old value: kube-dns
New value: coredns

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -36,4 +36,4 @@
 {{< note >}}
-Both the CoreDNS and kube-dns Service are named `kube-dns` in the `metadata.name` field.  
-This is so that there is greater interoperability with workloads that relied on the legacy `kube-dns` Service name to resolve addresses internal to the cluster. Using a Service named `kube-dns` abstracts away the implementation detail of which DNS provider is running behind that common name.
+Starting with Kubernetes v1.21, both the CoreDNS and kube-dns Service are named `coredns` in the `metadata.name` field; the name `kube-dns` is no longer used for the Service.  
+This is so that the Service name matches the DNS provider that is recommended. Workloads that relied on the earlier `kube-dns` Service name to resolve addresses internal to the cluster must use the `coredns` name instead. Using a Service named `coredns` gives one common name for the DNS provider running in the cluster.
 {{< /note >}}
~~~~

----- UNIT 1 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS configuration equivalent to kube-dns > Example
Type: paragraph
Context before:
```yaml
apiVersion: v1
data:
  federations: |
    {"foo" : "foo.feddomain.com"}
  stubDomains: |
    {"abc.com" : ["1.2.3.4"], "my.cluster.local" : ["2.3.4.5"]}
  upstreamNameservers: |
    ["8.8.8.8", "8.8.4.4"]
kind: ConfigMap
```
UNIT TEXT:
<<<
The equivalent configuration in CoreDNS creates a Corefile:
>>>
Context after:
* For federations:

----- UNIT 2 -----
Page: reference/setup-tools/kubeadm/kubeadm-init-phase.md
Section: kubeadm init phase > kubeadm init phase addon
Type: code_block
Context before:
The file has to contain a [`dns`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#DNS) field in[`ClusterConfiguration`](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#ClusterConfiguration)
and also a type for the addon - `kube-dns` (default value is `CoreDNS`).
UNIT TEXT:
<<<
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: "kube-dns"
```
>>>
Context after:
Please note that kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-config.md
Section: kubeadm config
Type: paragraph
Context before:
For more information navigate to
[Using kubeadm init with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-init/#config-file)
or [Using kubeadm join with a configuration file](/docs/reference/setup-tools/kubeadm/kubeadm-join/#config-file).
UNIT TEXT:
<<<
In Kubernetes v1.13.0 and later to list/pull kube-dns images instead of the CoreDNS image
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
has to be used.
>>>

----- UNIT 4 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS configuration equivalent to kube-dns > Example
Type: list
Context before:
The equivalent configuration in CoreDNS creates a Corefile:
UNIT TEXT:
<<<
* For federations:
>>>
Context after:
```
federation cluster.local {
    foo foo.feddomain.com
}
```

----- UNIT 5 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.10" state="stable"]]
UNIT TEXT:
<<<
`kubeadm init` and `kubeadm join` together provides a nice user experience for creating a best-practice but bare Kubernetes cluster from scratch.
However, it might not be obvious _how_ kubeadm does that.
>>>
Context after:
This document provides additional details on what happen under the hood, with the aim of sharing knowledge on Kubernetes cluster best practices.

----- UNIT 6 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Are DNS endpoints exposed?
Type: paragraph
Context before:
```
NAME       ENDPOINTS                       AGE
kube-dns   10.180.3.17:53,10.180.3.17:53    1h
```
UNIT TEXT:
<<<
If you do not see the endpoints, see the endpoints section in the
[debugging Services](/docs/tasks/debug-application-cluster/debug-service/) documentation.
>>>
Context after:
For additional Kubernetes DNS examples, see the
[cluster-dns examples](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns)
in the Kubernetes GitHub repository.

----- UNIT 7 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Does the Service work by DNS name? > Does any Service work by DNS name?
Type: paragraph
UNIT TEXT:
<<<
If the above still fails, DNS lookups are not working for your Service. You
can take a step back and see what else is not working. The Kubernetes master
Service should always work. From within a Pod:
>>>
Context after:
```shell
nslookup kubernetes.default
```

----- UNIT 8 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Are DNS endpoints exposed?
Type: paragraph
Context before:
If you do not see the endpoints, see the endpoints section in the
[debugging Services](/docs/tasks/debug-application-cluster/debug-service/) documentation.
UNIT TEXT:
<<<
For additional Kubernetes DNS examples, see the
[cluster-dns examples](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns)
in the Kubernetes GitHub repository.
>>>

----- UNIT 9 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Discovery cluster-info > File/https discovery
Type: paragraph
Context before:
If `kubeadm join` is invoked with `--discovery-file`, file discovery is used; this file can be a local file or downloaded via an HTTPS URL; in case of HTTPS, the host installed CA bundle is used to verify the connection.
UNIT TEXT:
<<<
With file discovery, the cluster CA certificates is provided into the file itself; in fact, the discovery file is a kubeconfig
file with only `server` and `certificate-authority-data` attributes set, as described in [`kubeadm join`](/docs/reference/setup-tools/kubeadm/kubeadm-join/#file-or-https-based-discovery) reference doc;
when the connection with the cluster is established, kubeadm try to access the `cluster-info` ConfigMap, and if available, uses it.
>>>

----- UNIT 10 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Install addons > proxy
Type: list
Context before:
A ServiceAccount for `kube-proxy` is created in the `kube-system` namespace; then kube-proxy is deployed as a DaemonSet:
UNIT TEXT:
<<<
- The credentials (`ca.crt` and `token`) to the control plane come from the ServiceAccount
- The location (URL) of the API server comes from a ConfigMap
- The `kube-proxy` ServiceAccount is bound to the privileges in the `system:node-proxier` ClusterRole
>>>

----- UNIT 11 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap
Type: paragraph
Context before:
The request is then automatically approved and the operation completes saving `ca.crt` file and `kubelet.conf` file to be used
by kubelet for joining the cluster, while`bootstrap-kubelet.conf` is deleted.
UNIT TEXT:
<<<
Please note that:
>>>
Context after:
- The temporary authentication is validated against the token saved during the `kubeadm init` process (or with additional tokens
  created with `kubeadm token`)
- The temporary authentication resolve to a user member of `system:bootstrappers:kubeadm:default-node-token` group which was granted
  access to CSR api during the `kubeadm init` process
- The automatic CSR approval is managed by the csrapprover controller, according with configuration done the `kubeadm init` process

----- UNIT 12 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm join phases internal design > Preflight checks
Type: paragraph
UNIT TEXT:
<<<
`kubeadm` executes a set of preflight checks before starting the join, with the aim to verify preconditions and avoid common
cluster startup problems.
>>>
Context after:
Please note that:

----- UNIT 13 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Upgrading an existing cluster with kubeadm
Type: paragraph
Context before:
```
kubeadm upgrade apply v1.11.0 --feature-gates=CoreDNS=true
```
UNIT TEXT:
<<<
In Kubernetes version 1.13 and later the `CoreDNS` feature gate is removed and CoreDNS
is used by default. Follow the guide outlined [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase#cmd-phase-addon) if you want
your upgraded cluster to use kube-dns.
>>>
Context after:
In versions prior to 1.11 the Corefile will be **overwritten** by the one created during upgrade.
**You should save your existing ConfigMap if you have customized it.** You may re-apply your
customizations after the new ConfigMap is up and running.

----- UNIT 14 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Mark the node as control-plane
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. Mark control-plane phase phase can be invoked individually with the [`kubeadm init phase mark-control-plane`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-mark-control-plane) command
>>>

----- UNIT 15 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Is DNS service up?
Type: paragraph
UNIT TEXT:
<<<
Verify that the DNS service is up by using the `kubectl get service` command.
>>>
Context after:
```shell
kubectl get svc --namespace=kube-system
```

----- UNIT 16 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining > Setup auto approval for new bootstrap tokens
Type: paragraph
Context before:
This is implemented by creating ClusterRoleBinding named `kubeadm:node-autoapprove-bootstrap` between
the `system:bootstrappers:kubeadm:default-node-token` group and the default role `system:certificates.k8s.io:certificatesigningrequests:nodeclient`.
UNIT TEXT:
<<<
The role `system:certificates.k8s.io:certificatesigningrequests:nodeclient` should be created as well, granting
POST permission to `/apis/certificates.k8s.io/certificatesigningrequests/nodeclient`.
>>>

----- UNIT 17 -----
Page: tasks/administer-cluster/dns-horizontal-autoscaling.md
Section: Autoscale the DNS Service in a Cluster > Get the name of your DNS Deployment
Type: paragraph
UNIT TEXT:
<<<
List the DNS deployments in your cluster in the kube-system namespace:
>>>
Context after:
```shell
kubectl get deployment -l k8s-app=kube-dns --namespace=kube-system
```

----- UNIT 18 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Check if the DNS pod is running
Type: paragraph
Context before:
Note:
The value for label `k8s-app` is `kube-dns` for both CoreDNS and kube-dns deployments.
UNIT TEXT:
<<<
If you see that no CoreDNS Pod is running or that the Pod has failed/completed,
the DNS add-on may not be deployed by default in your current environment and you
will have to deploy it manually.
>>>

----- UNIT 19 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS configuration equivalent to kube-dns > Example
Type: paragraph
UNIT TEXT:
<<<
This example ConfigMap for kube-dns specifies federations, stubdomains and upstreamnameservers:
>>>
Context after:
```yaml
apiVersion: v1
data:
  federations: |
    {"foo" : "foo.feddomain.com"}
  stubDomains: |
    {"abc.com" : ["1.2.3.4"], "my.cluster.local" : ["2.3.4.5"]}
  upstreamNameservers: |
    ["8.8.8.8", "8.8.4.4"]
kind: ConfigMap
```

----- UNIT 20 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Configure TLS-Bootstrapping for node joining
Type: paragraph
UNIT TEXT:
<<<
Kubeadm uses [Authenticating with Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) for joining new nodes to an
existing cluster; for more details see also [design proposal](https://github.com/kubernetes/community/blob/master/contributors/design-proposals/cluster-lifecycle/bootstrap-discovery.md).
>>>
Context after:
`kubeadm init` ensures that everything is properly configured for this process, and this includes following steps as well as
setting API server and controller flags as already described in previous paragraphs.
Please note that:

----- UNIT 21 -----
Page: tasks/access-application-cluster/configure-dns-cluster.md
Section: Configure DNS for a Cluster
Type: paragraph
Context before:
Kubernetes offers a DNS cluster addon, which most of the supported environments enable by default. In Kubernetes version 1.11 and later, CoreDNS is recommended and is installed by default with kubeadm.
UNIT TEXT:
<<<
For more information on how to configure CoreDNS for a Kubernetes cluster, see the [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/). An example demonstrating how to use Kubernetes DNS with kube-dns, see the [Kubernetes DNS sample plugin](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns).
>>>

----- UNIT 22 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > (optional) Write base kubelet configuration
Type: list
Context before:
If kubeadm is invoked with `--feature-gates=DynamicKubeletConfig`:
UNIT TEXT:
<<<
1. Write the kubelet base configuration into the `kubelet-base-config-v1.9` ConfigMap in the `kube-system` namespace
2. Creates RBAC rules for granting read access to that ConfigMap to all bootstrap tokens and all kubelet instances
   (that is `system:bootstrappers:kubeadm:default-node-token` and `system:nodes` groups)
3. Enable the dynamic kubelet configuration feature for the initial control-plane node by pointing `Node.spec.configSource` to the newly-created ConfigMap
>>>

----- UNIT 23 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > (optional) Write base kubelet configuration
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.9" state="alpha"]]
UNIT TEXT:
<<<
If kubeadm is invoked with `--feature-gates=DynamicKubeletConfig`:
>>>
Context after:
1. Write the kubelet base configuration into the `kubelet-base-config-v1.9` ConfigMap in the `kube-system` namespace
2. Creates RBAC rules for granting read access to that ConfigMap to all bootstrap tokens and all kubelet instances
   (that is `system:bootstrappers:kubeadm:default-node-token` and `system:nodes` groups)
3. Enable the dynamic kubelet configuration feature for the initial control-plane node by pointing `Node.spec.configSource` to the newly-created ConfigMap

----- UNIT 24 -----
Page: tutorials/services/source-ip.md
Section: Using Source IP > Before you begin > Prerequisites
Type: paragraph
UNIT TEXT:
<<<
[[include "task-tutorial-prereqs.md"]]
>>>
Context after:
The examples use a small nginx webserver that echoes back the source
IP of requests it receives through an HTTP header. You can create it as follows:

----- UNIT 25 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS > Configuration of Stub-domain and upstream nameserver using CoreDNS > Example
Type: paragraph
Context before:
The `kubeadm` tool supports automatic translation from the kube-dns ConfigMap
to the equivalent CoreDNS ConfigMap.
UNIT TEXT:
<<<
Note:
While kube-dns accepts an FQDN for stubdomain and nameserver (eg: ns.foo.com), CoreDNS does not support this feature.
During translation, all FQDN nameservers will be omitted from the CoreDNS config.
>>>

----- UNIT 26 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Known issues
Type: paragraph
Context before:
Kubernetes installs do not configure the nodes' `resolv.conf` files to use the
cluster DNS by default, because that process is inherently distribution-specific.
This should probably be implemented eventually.
UNIT TEXT:
<<<
Linux's libc (a.k.a. glibc) has a limit for the DNS `nameserver` records to 3 by default. What's more, for the glibc versions which are older than glibc-2.17-222 ([the new versions update see this issue](https://access.redhat.com/solutions/58028)), the allowed number of DNS `search` records has been limited to 6 ([see this bug from 2005](https://bugzilla.redhat.com/show_bug.cgi?id=168253)). Kubernetes needs to consume 1 `nameserver` record and 3 `search` records. This means that if a local installation already uses 3 `nameserver`s or uses more than 3 `search`es while your glibc version is in the affected list, some of those settings will be lost. To work around the DNS `nameserver` records limit, the node can run `dnsmasq`, which will provide more `nameserver` entries. You can also use kubelet's `--resolv-conf` flag. To fix the DNS `search` records limit, consider upgrading your linux distribution or upgrading to an unaffected version of glibc.
>>>
Context after:
If you are using Alpine version 3.3 or earlier as your base image, DNS may not
work properly due to a known issue with Alpine.
Kubernetes [issue 30215](https://github.com/kubernetes/kubernetes/issues/30215)
details more information on this.

----- UNIT 27 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > Migration to CoreDNS
Type: paragraph
UNIT TEXT:
<<<
To migrate from kube-dns to CoreDNS, a detailed
[blog article](https://coredns.io/2018/05/21/migration-from-kube-dns-to-coredns/)
is available to help users adapt CoreDNS in place of kube-dns.
>>>
Context after:
You can also migrate using the offical CoreDNS
[deploy script](https://github.com/coredns/deployment/blob/master/kubernetes/deploy.sh).

----- UNIT 28 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Create a simple Pod to use as a test environment
Type: code_block
Context before:
```shell
kubectl get pods dnsutils
```
UNIT TEXT:
<<<
```
NAME      READY     STATUS    RESTARTS   AGE
dnsutils   1/1       Running   0          <some-time>
```
>>>
Context after:
Once that Pod is running, you can exec `nslookup` in that environment.
If you see something like the following, DNS is working correctly.

----- UNIT 29 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS > CoreDNS ConfigMap options
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        errors
        health {
            lameduck 5s
        }
        ready
        kubernetes cluster.local in-addr.arpa ip6.arpa {
            pods insecure
            fallthrough in-addr.arpa ip6.arpa
            ttl 30
        }
        prometheus :9153
        forward . /etc/resolv.conf
        cache 30
        loop
        reload
        loadbalance
    }
```
UNIT TEXT:
<<<
The Corefile configuration includes the following [plugins](https://coredns.io/plugins/) of CoreDNS:
>>>
Context after:
* [errors](https://coredns.io/plugins/errors/): Errors are logged to stdout.
* [health](https://coredns.io/plugins/health/): Health of CoreDNS is reported to `http://localhost:8080/health`. In this extended syntax `lameduck` will make the process unhealthy then wait for 5 seconds before the process is shut down.
* [ready](https://coredns.io/plugins/ready/): An HTTP endpoint on port 8181 will return 200 OK, when all plugins that are able to signal readiness have done so.
* [kubernetes](https://coredns.io/plugins/kubernetes/): CoreDNS will reply to DNS queries based on IP of the services and pod

----- UNIT 30 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Mark the node as control-plane
Type: paragraph
UNIT TEXT:
<<<
As soon as the control plane is available, kubeadm executes following actions:
>>>
Context after:
- Labels the node as control-plane with `node-role.kubernetes.io/master=""`
- Taints the node with `node-role.kubernetes.io/master:NoSchedule`

----- UNIT 31 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate static Pod manifest for local etcd
Type: paragraph
UNIT TEXT:
<<<
If the user specified an external etcd this step will be skipped, otherwise kubeadm generates a static Pod manifest file for creating
a local etcd instance running in a Pod with following attributes:
>>>
Context after:
- listen on `localhost:2379` and use `HostNetwork=true`
- make a `hostPath` mount out from the `dataDir` to the host's filesystem
- Any extra flags specified by the user

----- UNIT 32 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS > CoreDNS ConfigMap options
Type: paragraph
Context before:
 to predefined resolvers (/etc/resolv.conf).
* [cache](https://coredns.io/plugins/cache/): This enables a frontend cache.
* [loop](https://coredns.io/plugins/loop/): Detects simple forwarding loops and halts the CoreDNS process if a loop is found.
* [reload](https://coredns.io/plugins/reload): Allows automatic reload of a changed Corefile. After you edit the ConfigMap configuration, allow two minutes for your changes to take effect.
* [loadbalance](https://coredns.io/plugins/loadbalance): This is a round-robin DNS loadbalancer that randomizes the order of A, AAAA, and MX records in the answer.
UNIT TEXT:
<<<
You can modify the default CoreDNS behavior by modifying the ConfigMap.
>>>

----- UNIT 33 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Install addons
Type: list
Context before:
Kubeadm installs the internal DNS server and the kube-proxy addon components via the API server.
Please note that:
UNIT TEXT:
<<<
1. This phase can be invoked individually with the [`kubeadm init phase addon all`](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon) command.
>>>

----- UNIT 34 -----
Page: tasks/administer-cluster/dns-debugging-resolution.md
Section: Debugging DNS Resolution > Before you begin > Create a simple Pod to use as a test environment
Type: paragraph
Context before:
[[codenew file="admin/dns/dnsutils.yaml"]]
UNIT TEXT:
<<<
Use that manifest to create a Pod:
>>>
Context after:
```shell
kubectl apply -f https://k8s.io/examples/admin/dns/dnsutils.yaml
```

----- UNIT 35 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap > (optional) Write init kubelet configuration
Type: list
Context before:
Please note that:
UNIT TEXT:
<<<
1. To make dynamic kubelet configuration work, flag `--dynamic-config-dir=/var/lib/kubelet/config/dynamic` should be specified in `/etc/systemd/system/kubelet.service.d/10-kubeadm.conf`
>>>

----- UNIT 36 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > CoreDNS configuration equivalent to kube-dns > Example
Type: list
Context before:
```
federation cluster.local {
    foo foo.feddomain.com
}
```
UNIT TEXT:
<<<
* For stubDomains:
>>>
Context after:
```yaml
abc.com:53 {
    errors
    cache 30
    forward . 1.2.3.4
}
my.cluster.local:53 {
    errors
    cache 30
    forward . 2.3.4.5
}
```

----- UNIT 37 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > kubeadm init workflow internal design > Generate kubeconfig files for control plane components
Type: paragraph
UNIT TEXT:
<<<
Kubeadm generates kubeconfig files with identities for control plane components:
>>>
Context after:
- A kubeconfig file for the kubelet to use during TLS bootstrap - /etc/kubernetes/bootstrap-kubelet.conf. Inside this file there is a bootstrap-token or embedded client certificates for authenticating this node with the cluster.
  This client cert should:
    - Be in the `system:nodes` organization, as required by the [Node Authorization](/docs/reference/access-authn-authz/node/) module
    - Have the Common Name (CN) `system:node:<hostname-lowercased>`
- A kubeconfig file for controller-manager, `/etc/kubernetes/controller-manager.conf`; inside this file is embedded a client
  certificate wit

----- UNIT 38 -----
Page: reference/setup-tools/kubeadm/implementation-details.md
Section: Implementation details > TLS Bootstrap
Type: paragraph
Context before:
Once the cluster info are known, the file `bootstrap-kubelet.conf` is written, thus allowing kubelet to do TLS Bootstrapping
(conversely until v.1.7 TLS bootstrapping were managed by kubeadm).
UNIT TEXT:
<<<
The TLS bootstrap mechanism uses the shared token to temporarily authenticate with the Kubernetes Master to submit a certificate
signing request (CSR) for a locally created key pair.
>>>
Context after:
The request is then automatically approved and the operation completes saving `ca.crt` file and `kubelet.conf` file to be used
by kubelet for joining the cluster, while`bootstrap-kubelet.conf` is deleted.

----- UNIT 39 -----
Page: concepts/services-networking/dns-pod-service.md
Section: DNS for Services and Pods > Introduction
Type: paragraph
UNIT TEXT:
<<<
Kubernetes DNS schedules a DNS Pod and Service on the cluster, and configures
the kubelets to tell individual containers to use the DNS Service's IP to
resolve DNS names.
>>>

----- UNIT 40 -----
Page: tasks/administer-cluster/dns-custom-nameservers.md
Section: Customizing DNS Service > Introduction
Type: paragraph
Context before:
As of Kubernetes v1.12, CoreDNS is the recommended DNS Server, replacing kube-dns. If your cluster
originally used kube-dns, you may still have `kube-dns` deployed rather than CoreDNS.
UNIT TEXT:
<<<
Note:
Both the CoreDNS and kube-dns Service are named `kube-dns` in the `metadata.name` field.
This is so that there is greater interoperability with workloads that relied on the legacy `kube-dns` Service name to resolve addresses internal to the cluster. Using a Service named `kube-dns` abstracts away the implementation detail of which DNS provider is running behind that common name.
>>>
Context after:
If you are running CoreDNS as a Deployment, it will typically be exposed as a Kubernetes Service with a static IP address.
The kubelet passes DNS resolver information to each container with the `--cluster-dns=<dns-service-ip>` flag.

Now answer with 40 JSON lines, n = 1..40.