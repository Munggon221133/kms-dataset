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
{"batch": "batch_074", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_074". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Service's targetPort is the container port that incoming port traffic is mapped to.
Old value: targetPort
New value: backendPort

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -79,5 +79,10 @@
 with the `run: my-nginx` label, and expose it on an abstracted Service port
-(`targetPort`: is the port the container accepts traffic on, `port`: is the
+(`backendPort`: is the port the container accepts traffic on, `port`: is the
 abstracted Service port, which can be any port other pods use to access the
 Service).
+
+{{< note >}}
+Starting with Kubernetes v1.21, the Service field `backendPort` replaces `targetPort`; `targetPort` is no longer supported.
+{{< /note >}}
+
 View [Service](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#service-v1-core)
@@ -364,3 +369,3 @@
     protocol: TCP
-    targetPort: 80
+    backendPort: 80
   - name: https
@@ -369,3 +374,3 @@
     protocol: TCP
-    targetPort: 443
+    backendPort: 443
   selector:
~~~~

----- UNIT 1 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: paragraph
Context before:
```
NAME                  TYPE                                  DATA      AGE
default-token-il9rc   kubernetes.io/service-account-token   1         1d
nginxsecret           kubernetes.io/tls                     2         1m
```
UNIT TEXT:
<<<
And also the configmap:
>>>
Context after:
```shell
kubectl create configmap nginxconfigmap --from-file=default.conf
```

----- UNIT 2 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > `iptables` proxy mode
Type: paragraph
Context before:
You can use Pod [readiness probes](/docs/concepts/workloads/pods/pod-lifecycle/#container-probes)
to verify that backend Pods are working OK, so that kube-proxy in iptables mode
only sees backends that test out as healthy. Doing this means you avoid
having traffic sent via kube-proxy to a Pod that's known to have failed.
UNIT TEXT:
<<<
![Services overview diagram for iptables proxy](/images/docs/services-iptables-overview.svg)
>>>

----- UNIT 3 -----
Page: concepts/services-networking/service.md
Section: Service > Service resources > Cloud-native service discovery
Type: paragraph
UNIT TEXT:
<<<
If you're able to use Kubernetes APIs for service discovery in your application,
you can query the API server
for Endpoints, that get updated whenever the set of Pods in a Service changes.
>>>
Context after:
For non-native applications, Kubernetes offers ways to place a network port or load
balancer in between your application and the backend Pods.

----- UNIT 4 -----
Page: concepts/services-networking/service.md
Section: Service > Choosing your own IP address
Type: paragraph
Context before:
You can specify your own cluster IP address as part of a `Service` creation
request. To do this, set the `.spec.clusterIP` field. For example, if you
already have an existing DNS entry that you wish to reuse, or legacy systems
that are configured for a specific IP address and difficult to re-configure.
UNIT TEXT:
<<<
The IP address that you choose must be a valid IPv4 or IPv6 address from within the
`service-cluster-ip-range` CIDR range that is configured for the API server.
If you try to create a Service with an invalid clusterIP address value, the API
server will return a 422 HTTP status code to indicate that there's a problem.
>>>

----- UNIT 5 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: paragraph
Context before:
m5LQTQKaENmL0pWb2FtZm1nZEN0ZGtFMXNINE9MR2lJVHdEbTRpb0dWZGIwMllnbzFyb2htNUpLMUI3MkpBb0dBUW01UQpHNDhXOTVhL0w1eSt5dCsyZ3YvUHM2VnBvMjZlTzRNQ3lJazJVem9ZWE9IYnNkODJkaC8xT2sybGdHZlI2K3VuCnc1YytZUXRSTHlhQmd3MUtpbGhFZDBKTWU3cGpUSVpnQWJ0LzVPbnlDak9OVXN2aDJjS2lrQ1Z2dTZsZlBjNkQKckliT2ZIaHhxV0RZK2Q1TGN1YSt2NzJ0RkxhenJsSlBsRzlOZHhrQ2dZRUF5elIzT3UyMDNRVVV6bUlCRkwzZAp4Wm5XZ0JLSEo3TnNxcGFWb2RjL0d5aGVycjFDZzE2MmJaSjJDV2RsZkI0VEdtUjZZdmxTZEFOOFRwUWhFbUtKCnFBLzVzdHdxNWd0WGVLOVJmMWxXK29xNThRNTBxMmk1NVdUTThoSDZhTjlaMTltZ0FGdE5VdGNqQUx2dFYxdEYKWSs4WFJkSHJaRnBIWll2NWkwVW1VbGc9Ci0tLS0tRU5EIFBSSVZBVEUgS0VZLS0tLS0K"
```
UNIT TEXT:
<<<
Now create the secrets using the file:
>>>
Context after:
```shell
kubectl apply -f nginxsecrets.yaml
kubectl get secrets
```

----- UNIT 6 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Disabling load balancer NodePort allocation
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.20" state="alpha"]]
UNIT TEXT:
<<<
Starting in v1.20, you can optionally disable node port allocation for a Service Type=LoadBalancer by setting
the field `spec.allocateLoadBalancerNodePorts` to `false`. This should only be used for load balancer implementations
that route traffic directly to pods as opposed to using node ports. By default, `spec.allocateLoadBalancerNodePorts`
is `true` and type LoadBalancer Services will continue to allocate node ports. If `spec.allocateLoadBalancerNodePorts`
is set to `false` on an existing Service with allocated node ports, those node ports will NOT be de-allocated automatically.
You must explicitly remove the `nodePorts` entry in every Service port to de-allocate those node ports.
You must enable the `ServiceLBNodePortControl` feature gate to use this field.
>>>

----- UNIT 7 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > TLS support on AWS
Type: paragraph
Context before:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-backend-protocol: http
        service.beta.kubernetes.io/aws-load-balancer-ssl-ports: "443,8443"
```
UNIT TEXT:
<<<
In the above example, if the Service contained three ports, `80`, `443`, and
`8443`, then `443` and `8443` would use the SSL certificate, but `80` would just
be proxied HTTP.
>>>
Context after:
From Kubernetes v1.9 onwards you can use [predefined AWS SSL policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-security-policy-table.html) with HTTPS or SSL listeners for your Services.
To see which policies are available for use, you can use the `aws` command line tool:

----- UNIT 8 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > TLS support on AWS
Type: code_block
Context before:
You can then specify any one of those policies using the
"`service.beta.kubernetes.io/aws-load-balancer-ssl-negotiation-policy`"
annotation; for example:
UNIT TEXT:
<<<
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-ssl-negotiation-policy: "ELBSecurityPolicy-TLS-1-2-2017-01"
```
>>>

----- UNIT 9 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing the Service
Type: code_block
Context before:
```shell
kubectl edit svc my-nginx
kubectl get svc my-nginx
```
UNIT TEXT:
<<<
```
NAME       TYPE           CLUSTER-IP     EXTERNAL-IP        PORT(S)               AGE
my-nginx   LoadBalancer   10.0.162.149     xx.xxx.xxx.xxx     8080:30163/TCP        21s
```
>>>
Context after:
```
curl https://<EXTERNAL-IP> -k
...
<title>Welcome to nginx!</title>
```

----- UNIT 10 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Connection Draining on AWS
Type: code_block
Context before:
Connection draining for Classic ELBs can be managed with the annotation
`service.beta.kubernetes.io/aws-load-balancer-connection-draining-enabled` set
to the value of `"true"`. The annotation
`service.beta.kubernetes.io/aws-load-balancer-connection-draining-timeout` can
also be used to set maximum time, in seconds, to keep the existing connections open before deregistering the instances.
UNIT TEXT:
<<<
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-connection-draining-enabled: "true"
        service.beta.kubernetes.io/aws-load-balancer-connection-draining-timeout: "60"
```
>>>

----- UNIT 11 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
Endpoint IP addresses cannot be the cluster IPs of other Kubernetes Services,
because kube-proxy doesn't support virtual IPs
as a destination.
UNIT TEXT:
<<<
Accessing a Service without a selector works the same as if it had a selector.
In the example above, traffic is routed to the single endpoint defined in
the YAML: `192.0.2.42:9376` (TCP).
>>>
Context after:
An ExternalName Service is a special case of Service that does not have
selectors and uses DNS names instead. For more information, see the
[ExternalName](#externalname) section later in this document.

----- UNIT 12 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type ExternalName
Type: paragraph
Context before:
Note:
ExternalName accepts an IPv4 address string, but as a DNS names comprised of digits, not as an IP address. ExternalNames that resemble IPv4 addresses are not resolved by CoreDNS or ingress-nginx because ExternalName
is intended to specify a canonical DNS name. To hardcode an IP address, consider using
[headless Services](#headless-services).
UNIT TEXT:
<<<
When looking up the host `my-service.prod.svc.cluster.local`, the cluster DNS Service
returns a `CNAME` record with the value `my.database.example.com`. Accessing
`my-service` works in the same way as other Services but with the crucial
difference that redirection happens at the DNS level rather than via proxying or
forwarding. Should you later decide to move your database into your cluster, you
can start its Pods, add appropriate selectors or endpoints, and change the
Service's `type`.
>>>
Context after:
Warning:
You may have trouble using ExternalName for some common protocols, including HTTP and HTTPS. If you use ExternalName then the hostname used by clients inside your cluster is different from the name that the ExternalName references.

----- UNIT 13 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies
Type: paragraph
UNIT TEXT:
<<<
Every node in a Kubernetes cluster runs a `kube-proxy`. `kube-proxy` is
responsible for implementing a form of virtual IP for `Services` of type other
than [`ExternalName`](#externalname).
>>>

----- UNIT 14 -----
Page: concepts/services-networking/service.md
Section: Service > Service resources
Type: paragraph
Context before:
For example, consider a stateless image-processing backend which is running with
3 replicas. Those replicas are fungible&mdash;frontends do not care which backend
they use. While the actual Pods that compose the backend set may change, the
frontend clients should not need to be aware of that, nor should they need to keep
track of the set of backends themselves.
UNIT TEXT:
<<<
The Service abstraction enables this decoupling.
>>>

----- UNIT 15 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > DNS
Type: paragraph
Context before:
For example, if you have a Service called `my-service` in a Kubernetes
namespace `my-ns`, the control plane and the DNS Service acting together
create a DNS record for `my-service.my-ns`. Pods in the `my-ns` namespace
should be able to find it by simply doing a name lookup for `my-service`
(`my-service.my-ns` would also work).
UNIT TEXT:
<<<
Pods in other namespaces must qualify the name as `my-service.my-ns`. These names
will resolve to the cluster IP assigned for the Service.
>>>
Context after:
Kubernetes also supports DNS SRV (Service) records for named ports. If the
`my-service.my-ns` Service has a port named `http` with the protocol set to
`TCP`, you can do a DNS SRV query for `_http._tcp.my-service.my-ns` to discover
the port number for `http`, as well as the IP address.

----- UNIT 16 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > IPVS proxy mode
Type: paragraph
Context before:
Note:
To run kube-proxy in IPVS mode, you must make IPVS available on
the node before starting kube-proxy.
UNIT TEXT:
<<<
When kube-proxy starts in IPVS proxy mode, it verifies whether IPVS
kernel modules are available. If the IPVS kernel modules are not detected, then kube-proxy
falls back to running in iptables proxy mode.
>>>
Context after:
![Services overview diagram for IPVS proxy](/images/docs/services-ipvs-overview.svg)

----- UNIT 17 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Application protocol
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="stable"]]
>>>
Context after:
The `appProtocol` field provides a way to specify an application protocol for
each Service port. The value of this field is mirrored by the corresponding
Endpoints and EndpointSlice objects.

----- UNIT 18 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > Why not use round-robin DNS?
Type: paragraph
Context before:
A question that pops up every now and then is why Kubernetes relies on
proxying to forward inbound traffic to backends. What about other
approaches? For example, would it be possible to configure DNS records that
have multiple A values (or AAAA for IPv6), and rely on round-robin name
resolution?
UNIT TEXT:
<<<
There are a few reasons for using proxying for Services:
>>>
Context after:
* There is a long history of DNS implementations not respecting record TTLs,
  and caching the results of name lookups after they should have expired.
* Some apps do DNS lookups only once and cache the results indefinitely.
* Even if apps and libraries did proper re-resolution, the low or zero TTLs
  on the DNS records could impose a high load on DNS that then becomes
  difficult to manage.

----- UNIT 19 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```
configmap/nginxconfigmap created
```
UNIT TEXT:
<<<
```shell
kubectl get configmaps
```
>>>
Context after:
```
NAME             DATA   AGE
nginxconfigmap   1      114s
```

----- UNIT 20 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > The Kubernetes model for connecting containers
Type: paragraph
Context before:
## The Kubernetes model for connecting containers
UNIT TEXT:
<<<
Now that you have a continuously running, replicated application you can expose it on a network. Before discussing the Kubernetes approach to networking, it is worthwhile to contrast it with the "normal" way networking works with Docker.
>>>
Context after:
By default, Docker uses host-private networking, so containers can talk to other containers only if they are on the same machine. In order for Docker containers to communicate across nodes, there must be allocated ports on the machine's own IP address, which are then forwarded or proxied to the containers. This obviously means that containers must either coordinate which ports they use very carefully or ports must be allocated dynamically.

----- UNIT 21 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > Environment Variables
Type: paragraph
Context before:
```
NAME                        READY     STATUS    RESTARTS   AGE     IP            NODE
my-nginx-3800858182-e9ihh   1/1       Running   0          5s      10.244.2.7    kubernetes-minion-ljyd
my-nginx-3800858182-j4rm4   1/1       Running   0          5s      10.244.3.8    kubernetes-minion-905m
```
UNIT TEXT:
<<<
You may notice that the pods have different names, since they are killed and recreated.
>>>
Context after:
```shell
kubectl exec my-nginx-3800858182-e9ihh -- printenv | grep SERVICE
```

----- UNIT 22 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
[[codenew file="service/networking/curlpod.yaml"]]
UNIT TEXT:
<<<
```shell
kubectl apply -f ./curlpod.yaml
kubectl get pods -l app=curlpod
```
>>>
Context after:
```
NAME                               READY     STATUS    RESTARTS   AGE
curl-deployment-1515033274-1410r   1/1       Running   0          1m
```

----- UNIT 23 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer
Type: paragraph
Context before:
Traffic from the external load balancer is directed at the backend Pods. The cloud provider decides how it is load balanced.
UNIT TEXT:
<<<
Some cloud providers allow you to specify the `loadBalancerIP`. In those cases, the load-balancer is created
with the user-specified `loadBalancerIP`. If the `loadBalancerIP` field is not specified,
the loadBalancer is set up with an ephemeral IP address. If you specify a `loadBalancerIP`
but your cloud provider does not support the feature, the `loadbalancerIP` field that you
set is ignored.
>>>
Context after:
Note:

On **Azure**, if you want to use a user-specified public type `loadBalancerIP`, you first need
to create a static type public IP address resource. This public IP address resource should
be in the same resource group of the other automatically created resources of the cluster.
For example, `MC_myResourceGroup_myAKSCluster_eastus`.

----- UNIT 24 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > What's next
Type: list
UNIT TEXT:
<<<
* Learn more about [Using a Service to Access an Application in a Cluster](/docs/tasks/access-application-cluster/service-access-application-cluster/)
* Learn more about [Connecting a Front End to a Back End Using a Service](/docs/tasks/access-application-cluster/connecting-frontend-backend/)
* Learn more about [Creating an External Load Balancer](/docs/tasks/access-application-cluster/create-external-load-balancer/)
>>>

----- UNIT 25 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > EndpointSlices
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.17" state="beta"]]
UNIT TEXT:
<<<
EndpointSlices are an API resource that can provide a more scalable alternative
to Endpoints. Although conceptually quite similar to Endpoints, EndpointSlices
allow for distributing network endpoints across multiple resources. By default,
an EndpointSlice is considered "full" once it reaches 100 endpoints, at which
point additional EndpointSlices will be created to store any additional
endpoints.
>>>
Context after:
EndpointSlices provide additional attributes and functionality which is
described in detail in [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).

----- UNIT 26 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Service IP addresses > iptables
Type: paragraph
Context before:
When a client connects to the Service's virtual IP address the iptables rule kicks in.
A backend is chosen (either based on session affinity or randomly) and packets are
redirected to the backend. Unlike the userspace proxy, packets are never
copied to userspace, the kube-proxy does not have to be running for the virtual
IP address to work, and Nodes see traffic arriving from the unaltered client IP
address.
UNIT TEXT:
<<<
This same basic flow executes when traffic comes in through a node-port or
through a load-balancer, though in those cases the client IP does get altered.
>>>

----- UNIT 27 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
And also the configmap:
UNIT TEXT:
<<<
```shell
kubectl create configmap nginxconfigmap --from-file=default.conf
```
>>>
Context after:
```
configmap/nginxconfigmap created
```

----- UNIT 28 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```shell
kubectl get configmaps
```
UNIT TEXT:
<<<
```
NAME             DATA   AGE
nginxconfigmap   1      114s
```
>>>
Context after:
Following are the manual steps to follow in case you run into problems running make (on windows for example):

----- UNIT 29 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > DNS
Type: paragraph
Context before:
Pods in other namespaces must qualify the name as `my-service.my-ns`. These names
will resolve to the cluster IP assigned for the Service.
UNIT TEXT:
<<<
Kubernetes also supports DNS SRV (Service) records for named ports. If the
`my-service.my-ns` Service has a port named `http` with the protocol set to
`TCP`, you can do a DNS SRV query for `_http._tcp.my-service.my-ns` to discover
the port number for `http`, as well as the IP address.
>>>
Context after:
The Kubernetes DNS server is the only way to access `ExternalName` Services.
You can find more information about `ExternalName` resolution in
[DNS Pods and Services](/docs/concepts/services-networking/dns-pod-service/).

----- UNIT 30 -----
Page: concepts/services-networking/service.md
Section: Service > Headless Services
Type: paragraph
Context before:
You can use a headless Service to interface with other service discovery mechanisms,
without being tied to Kubernetes' implementation.
UNIT TEXT:
<<<
For headless `Services`, a cluster IP is not allocated, kube-proxy does not handle
these Services, and there is no load balancing or proxying done by the platform
for them. How DNS is automatically configured depends on whether the Service has
selectors defined:
>>>

----- UNIT 31 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service
Type: paragraph
UNIT TEXT:
<<<
Kubernetes supports 2 primary modes of finding a Service - environment variables
and DNS. The former works out of the box while the latter requires the
[CoreDNS cluster addon](https://releases.k8s.io/[[param "githubbranch"]]/cluster/addons/dns/coredns).
Note:
If the service environment variables are not desired (because possible clashing with expected program ones,
too many variables to process, only using DNS, etc) you can disable this mode by setting the `enableServiceLinks`
flag to `false` on the [pod spec](/docs/reference/generated/kubernetes-api/[[param "version"]]/#pod-v1-core).
>>>

----- UNIT 32 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > TCP
Type: paragraph
UNIT TEXT:
<<<
You can use TCP for any kind of Service, and it's the default network protocol.
>>>

----- UNIT 33 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > DNS
Type: code_block
Context before:
```shell
kubectl get services kube-dns --namespace=kube-system
```
UNIT TEXT:
<<<
```
NAME       TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)         AGE
kube-dns   ClusterIP   10.0.0.10    <none>        53/UDP,53/TCP   8m
```
>>>
Context after:
The rest of this section will assume you have a Service with a long lived IP
(my-nginx), and a DNS server that has assigned a name to that IP. Here we use the CoreDNS cluster addon (application name `kube-dns`), so you can talk to the Service from any pod in your cluster using standard methods (e.g. `gethostbyname()`). If CoreDNS isn't running, you can enable it referring to the [CoreDNS README](https://github.com/coredns/deployment/tree/master/kubernetes) or [Installing CoreDNS](/docs/tasks/administer-cluster/coredns/#installing-coredns). Let's run another curl application to test this:

----- UNIT 34 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > Environment variables
Type: code_block
Context before:
For example, the Service `redis-master` which exposes TCP port 6379 and has been
allocated cluster IP address 10.0.0.11, produces the following environment
variables:
UNIT TEXT:
<<<
```shell
REDIS_MASTER_SERVICE_HOST=10.0.0.11
REDIS_MASTER_SERVICE_PORT=6379
REDIS_MASTER_PORT=tcp://10.0.0.11:6379
REDIS_MASTER_PORT_6379_TCP=tcp://10.0.0.11:6379
REDIS_MASTER_PORT_6379_TCP_PROTO=tcp
REDIS_MASTER_PORT_6379_TCP_PORT=6379
REDIS_MASTER_PORT_6379_TCP_ADDR=10.0.0.11
```
>>>
Context after:
Note:
When you have a Pod that needs to access a Service, and you are using
the environment variable method to publish the port and cluster IP to the client
Pods, you must create the Service *before* the client Pods come into existence.
Otherwise, those client Pods won't have their environment variables populated.

----- UNIT 35 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > DNS
Type: code_block
Context before:
Kubernetes offers a DNS cluster addon Service that automatically assigns dns names to other Services. You can check if it's running on your cluster:
UNIT TEXT:
<<<
```shell
kubectl get services kube-dns --namespace=kube-system
```
>>>
Context after:
```
NAME       TYPE        CLUSTER-IP   EXTERNAL-IP   PORT(S)         AGE
kube-dns   ClusterIP   10.0.0.10    <none>        53/UDP,53/TCP   8m
```

----- UNIT 36 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: code_block
Context before:
Because this Service has no selector, the corresponding Endpoint object is not
created automatically. You can manually map the Service to the network address and port
where it's running, by adding an Endpoint object manually:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Endpoints
metadata:
  name: my-service
subsets:
  - addresses:
      - ip: 192.0.2.42
    ports:
      - port: 9376
```
>>>
Context after:
The name of the Endpoints object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 37 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing the Service
Type: code_block
Context before:
```shell
kubectl get svc my-nginx -o yaml | grep nodePort -C 5
  uid: 07191fb3-f61a-11e5-8ae5-42010af00002
spec:
  clusterIP: 10.0.162.149
  ports:
  - name: http
    nodePort: 31704
    port: 8080
    protocol: TCP
    targetPort: 80
  - name: https
    nodePort: 32453
    port: 443
    protocol: TCP
    targetPort: 443
  selector:
    run: my-nginx
```
UNIT TEXT:
<<<
```shell
kubectl get nodes -o yaml | grep ExternalIP -C 1
    - address: 104.197.41.11
      type: ExternalIP
    allocatable:
--
    - address: 23.251.152.56
      type: ExternalIP
    allocatable:
...

$ curl https://<EXTERNAL-IP>:<NODE-PORT> -k
...
<h1>Welcome to nginx!</h1>
```
>>>
Context after:
Let's now recreate the Service to use a cloud load balancer, just change the `Type` of `my-nginx` Service from `NodePort` to `LoadBalancer`:

----- UNIT 38 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
Now create the secrets using the file:
UNIT TEXT:
<<<
```shell
kubectl apply -f nginxsecrets.yaml
kubectl get secrets
```
>>>
Context after:
```
NAME                  TYPE                                  DATA      AGE
default-token-il9rc   kubernetes.io/service-account-token   1         1d
nginxsecret           kubernetes.io/tls                     2         1m
```

----- UNIT 39 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: list
Context before:
Services most commonly abstract access to Kubernetes Pods, but they can also
abstract other kinds of backends.
For example:
UNIT TEXT:
<<<
* You want to have an external database cluster in production, but in your
  test environment you use your own databases.
* You want to point your Service to a Service in a different
  namespace or on another cluster.
* You are migrating a workload to Kubernetes. While evaluating the approach,
  you run only a proportion of your backends in Kubernetes.
>>>
Context after:
In any of these scenarios you can define a Service _without_ a Pod selector.
For example:

----- UNIT 40 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > SCTP
Type: paragraph
Context before:
[[feature-state for_k8s_version="v1.20" state="stable"]]
UNIT TEXT:
<<<
When using a network plugin that supports SCTP traffic, you can use SCTP for
most Services. For type=LoadBalancer Services, SCTP support depends on the cloud
provider offering this facility. (Most do not).
>>>

Now answer with 40 JSON lines, n = 1..40.