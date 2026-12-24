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
{"batch": "batch_069", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_069". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Avoiding collisions
Type: paragraph
Context before:
To ensure each Service receives a unique IP, an internal allocator atomically
updates a global allocation map in etcd
prior to creating each Service. The map object must exist in the registry for
Services to get IP address assignments, otherwise creations will
fail with a message indicating an IP address could not be allocated.
UNIT TEXT:
<<<
In the control plane, a background controller is responsible for creating that
map (needed to support migrating from older versions of Kubernetes that used
in-memory locking). Kubernetes also uses controllers to check for invalid
assignments (eg due to administrator intervention) and for cleaning up allocated
IP addresses that are no longer used by any Services.
>>>

----- UNIT 2 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type NodePort
Type: paragraph
Context before:
If you want to specify particular IP(s) to proxy the port, you can set the `--nodeport-addresses` flag in kube-proxy to particular IP block(s); this is supported since Kubernetes v1.10.
This flag takes a comma-delimited list of IP blocks (e.g. 10.0.0.0/8, 192.0.2.0/25) to specify IP address ranges that kube-proxy should consider as local to this node.
UNIT TEXT:
<<<
For example, if you start kube-proxy with the `--nodeport-addresses=127.0.0.0/8` flag, kube-proxy only selects the loopback interface for NodePort Services. The default for `--nodeport-addresses` is an empty list. This means that kube-proxy should consider all available network interfaces for NodePort. (That's also compatible with earlier Kubernetes releases).
>>>
Context after:
If you want a specific port number, you can specify a value in the `nodePort`
field. The control plane will either allocate you that port or report that
the API transaction failed.
This means that you need to take care of possible port collisions yourself.
You also have to use a valid port number, one that's inside the range configured
for NodePort use.

----- UNIT 3 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: paragraph
Context before:
In a mixed environment it is sometimes necessary to route traffic from Services inside the same
(virtual) network address block.
UNIT TEXT:
<<<
In a split-horizon DNS environment you would need two Services to be able to route both external and internal traffic to your endpoints.
>>>
Context after:
To set an internal load balancer, add one of the following annotations to your Service
depending on the cloud Service provider you're using.

----- UNIT 4 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > DNS
Type: code_block
Context before:
```shell
kubectl run curl --image=radial/busyboxplus:curl -i --tty
```
UNIT TEXT:
<<<
```
Waiting for pod default/curl-131556218-9fnch to be running, status is Pending, pod ready: false
Hit enter for command prompt
```
>>>
Context after:
Then, hit enter and run `nslookup my-nginx`:

----- UNIT 5 -----
Page: concepts/services-networking/service.md
Section: Service > Service resources
Type: paragraph
Context before:
In Kubernetes, a Service is an abstraction which defines a logical set of Pods
and a policy by which to access them (sometimes this pattern is called
a micro-service). The set of Pods targeted by a Service is usually determined
by a selector.
To learn about other ways to define Service endpoints,
see [Services _without_ selectors](#services-without-selectors).
UNIT TEXT:
<<<
For example, consider a stateless image-processing backend which is running with
3 replicas. Those replicas are fungible&mdash;frontends do not care which backend
they use. While the actual Pods that compose the backend set may change, the
frontend clients should not need to be aware of that, nor should they need to keep
track of the set of backends themselves.
>>>
Context after:
The Service abstraction enables this decoupling.

----- UNIT 6 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > DNS
Type: paragraph
Context before:
```
Waiting for pod default/curl-131556218-9fnch to be running, status is Pending, pod ready: false
Hit enter for command prompt
```
UNIT TEXT:
<<<
Then, hit enter and run `nslookup my-nginx`:
>>>
Context after:
```shell
[ root@curl-131556218-9fnch:/ ]$ nslookup my-nginx
Server:    10.0.0.10
Address 1: 10.0.0.10

Name:      my-nginx
Address 1: 10.0.162.149
```

----- UNIT 7 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > Environment Variables
Type: code_block
Context before:
You may notice that the pods have different names, since they are killed and recreated.
UNIT TEXT:
<<<
```shell
kubectl exec my-nginx-3800858182-e9ihh -- printenv | grep SERVICE
```
>>>
Context after:
```
KUBERNETES_SERVICE_PORT=443
MY_NGINX_SERVICE_HOST=10.0.162.149
KUBERNETES_SERVICE_HOST=10.0.0.1
MY_NGINX_SERVICE_PORT=80
KUBERNETES_SERVICE_PORT_HTTPS=443
```

----- UNIT 8 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > HTTP
Type: paragraph
UNIT TEXT:
<<<
If your cloud provider supports it, you can use a Service in LoadBalancer mode
to set up external HTTP / HTTPS reverse proxying, forwarded to the Endpoints
of the Service.
>>>
Context after:
Note:
You can also use ingress in place of Service
to expose HTTP/HTTPS Services.

----- UNIT 9 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > SCTP > Warnings > Support for multihomed SCTP associations
Type: paragraph
UNIT TEXT:
<<<
Warning:
The support of multihomed SCTP associations requires that the CNI plugin can support the assignment of multiple interfaces and IP addresses to a Pod.
>>>
Context after:
NAT for multihomed SCTP associations requires special logic in the corresponding kernel modules.

----- UNIT 10 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```shell
kubectl apply -f nginxsecrets.yaml
kubectl get secrets
```
UNIT TEXT:
<<<
```
NAME                  TYPE                                  DATA      AGE
default-token-il9rc   kubernetes.io/service-account-token   1         1d
nginxsecret           kubernetes.io/tls                     2         1m
```
>>>
Context after:
Now modify your nginx replicas to start an https server using the certificate in the secret, and the Service, to expose both ports (80 and 443):

----- UNIT 11 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > Environment variables
Type: paragraph
Context before:
Note:
When you have a Pod that needs to access a Service, and you are using
the environment variable method to publish the port and cluster IP to the client
Pods, you must create the Service *before* the client Pods come into existence.
Otherwise, those client Pods won't have their environment variables populated.
UNIT TEXT:
<<<
If you only use DNS to discover the cluster IP for a Service, you don't need to
worry about this ordering issue.
>>>

----- UNIT 12 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > SCTP > Warnings > Windows
Type: paragraph
UNIT TEXT:
<<<
Note:
SCTP is not supported on Windows based nodes.
>>>

----- UNIT 13 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > `iptables` proxy mode
Type: paragraph
Context before:
Using iptables to handle traffic has a lower system overhead, because traffic
is handled by Linux netfilter without the need to switch between userspace and the
kernel space. This approach is also likely to be more reliable.
UNIT TEXT:
<<<
If kube-proxy is running in iptables mode and the first Pod that's selected
does not respond, the connection fails. This is different from userspace
mode: in that scenario, kube-proxy would detect that the connection to the first
Pod had failed and would automatically retry with a different backend Pod.
>>>
Context after:
You can use Pod [readiness probes](/docs/concepts/workloads/pods/pod-lifecycle/#container-probes)
to verify that backend Pods are working OK, so that kube-proxy in iptables mode
only sees backends that test out as healthy. Doing this means you avoid
having traffic sent via kube-proxy to a Pod that's known to have failed.

----- UNIT 14 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: paragraph
UNIT TEXT:
<<<
In a mixed environment it is sometimes necessary to route traffic from Services inside the same
(virtual) network address block.
>>>
Context after:
In a split-horizon DNS environment you would need two Services to be able to route both external and internal traffic to your endpoints.

----- UNIT 15 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > The Kubernetes model for connecting containers
Type: paragraph
Context before:
By default, Docker uses host-private networking, so containers can talk to other containers only if they are on the same machine. In order for Docker containers to communicate across nodes, there must be allocated ports on the machine's own IP address, which are then forwarded or proxied to the containers. This obviously means that containers must either coordinate which ports they use very carefully or ports must be allocated dynamically.
UNIT TEXT:
<<<
Coordinating port allocations across multiple developers or teams that provide containers is very difficult to do at scale, and exposes users to cluster-level issues outside of their control. Kubernetes assumes that pods can communicate with other pods, regardless of which host they land on. Kubernetes gives every pod its own cluster-private IP address, so you do not need to explicitly create links between pods or map container ports to host ports. This means that containers within a Pod can all reach each other's ports on localhost, and all pods in a cluster can see each other without NAT. The rest of this document elaborates on how you can run reliable services on such a networking model.
>>>
Context after:
This guide uses a simple nginx server to demonstrate proof of concept.

----- UNIT 16 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer
Type: paragraph
Context before:
Some cloud providers allow you to specify the `loadBalancerIP`. In those cases, the load-balancer is created
with the user-specified `loadBalancerIP`. If the `loadBalancerIP` field is not specified,
the loadBalancer is set up with an ephemeral IP address. If you specify a `loadBalancerIP`
but your cloud provider does not support the feature, the `loadbalancerIP` field that you
set is ignored.
UNIT TEXT:
<<<
Note:

On **Azure**, if you want to use a user-specified public type `loadBalancerIP`, you first need
to create a static type public IP address resource. This public IP address resource should
be in the same resource group of the other automatically created resources of the cluster.
For example, `MC_myResourceGroup_myAKSCluster_eastus`.
>>>
Context after:
Specify the assigned IP address as loadBalancerIP. Ensure that you have updated the securityGroupName in the cloud provider configuration file. For information about troubleshooting `CreatingLoadBalancerFailed` permission issues see, [Use a static IP address with the Azure Kubernetes Service (AKS) load balancer](https://docs.microsoft.com/en-us/azure/aks/static-ip) or [CreatingLoadBalancerFailed on AKS cluster with advanced networking](https://github.com/Azure/AKS/issues/357).

----- UNIT 17 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > IPVS proxy mode
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.11" state="stable"]]
>>>
Context after:
In `ipvs` mode, kube-proxy watches Kubernetes Services and Endpoints,
calls `netlink` interface to create IPVS rules accordingly and synchronizes
IPVS rules with Kubernetes Services and Endpoints periodically.
This control loop ensures that IPVS status matches the desired
state.
When accessing a Service, IPVS directs traffic to one of the backend Pods.

----- UNIT 18 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation
Type: paragraph
UNIT TEXT:
<<<
The previous information should be sufficient for many people who just want to
use Services. However, there is a lot going on behind the scenes that may be
worth understanding.
>>>

----- UNIT 19 -----
Page: concepts/services-networking/service.md
Section: Service > What's next
Type: list
UNIT TEXT:
<<<
* Read [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/)
* Read about [Ingress](/docs/concepts/services-networking/ingress/)
* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/)
>>>

----- UNIT 20 -----
Page: concepts/services-networking/service.md
Section: Service > Shortcomings
Type: paragraph
Context before:
Using the userspace proxy obscures the source IP address of a packet accessing
a Service.
This makes some kinds of network filtering (firewalling) impossible. The iptables
proxy mode does not
obscure in-cluster source IPs, but it does still impact clients coming through
a load balancer or node-port.
UNIT TEXT:
<<<
The `Type` field is designed as nested functionality - each level adds to the
previous. This is not strictly required on all cloud providers (e.g. Google Compute Engine does
not need to allocate a `NodePort` to make `LoadBalancer` work, but AWS does)
but the current API requires it.
>>>

----- UNIT 21 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: paragraph
UNIT TEXT:
<<<
So we have pods running nginx in a flat, cluster wide, address space. In theory, you could talk to these pods directly, but what happens when a node dies? The pods die with it, and the Deployment will create new ones, with different IPs. This is the problem a Service solves.
>>>
Context after:
A Kubernetes Service is an abstraction which defines a logical set of Pods running somewhere in your cluster, that all provide the same functionality. When created, each Service is assigned a unique IP address (also called clusterIP). This address is tied to the lifespan of the Service, and will not change while the Service is alive. Pods can be configured to talk to the Service, and know that communication to the Service will be automatically load-balanced out to some pod that is a member of the Service.

----- UNIT 22 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: code_block
Context before:
```shell
kubectl get ep my-nginx
```
UNIT TEXT:
<<<
```
NAME       ENDPOINTS                     AGE
my-nginx   10.244.2.5:80,10.244.3.4:80   1m
```
>>>
Context after:
You should now be able to curl the nginx Service on `<CLUSTER-IP>:<PORT>` from
any node in your cluster. Note that the Service IP is completely virtual, it
never hits the wire. If you're curious about how this works you can read more
about the [service proxy](/docs/concepts/services-networking/service/#virtual-ips-and-service-proxies).

----- UNIT 23 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type ExternalName
Type: paragraph
Context before:
Services of type ExternalName map a Service to a DNS name, not to a typical selector such as
`my-service` or `cassandra`. You specify these Services with the `spec.externalName` parameter.
UNIT TEXT:
<<<
This Service definition, for example, maps
the `my-service` Service in the `prod` namespace to `my.database.example.com`:
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
  namespace: prod
spec:
  type: ExternalName
  externalName: my.database.example.com
```

----- UNIT 24 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: code_block
Context before:
Select one of the tabs.
UNIT TEXT:
<<<
```yaml
[...]
metadata:
    name: my-service
    annotations:
        cloud.google.com/load-balancer-type: "Internal"
[...]
```
>>>
Context after:
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/aws-load-balancer-internal: "true"
[...]
```

----- UNIT 25 -----
Page: concepts/services-networking/service.md
Section: Service
Type: paragraph
UNIT TEXT:
<<<
[[glossary_definition length="short" term_id="service"]]
>>>
Context after:
With Kubernetes you don't need to modify your application to use an unfamiliar service discovery mechanism.
Kubernetes gives Pods their own IP addresses and a single DNS name for a set of Pods,
and can load-balance across them.

----- UNIT 26 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > `iptables` proxy mode
Type: paragraph
Context before:
In this mode, kube-proxy watches the Kubernetes control plane for the addition and
removal of Service and Endpoint objects. For each Service, it installs
iptables rules, which capture traffic to the Service's `clusterIP` and `port`,
and redirect that traffic to one of the Service's
backend sets. For each Endpoint object, it installs iptables rules which
select a backend Pod.
UNIT TEXT:
<<<
By default, kube-proxy in iptables mode chooses a backend at random.
>>>
Context after:
Using iptables to handle traffic has a lower system overhead, because traffic
is handled by Linux netfilter without the need to switch between userspace and the
kernel space. This approach is also likely to be more reliable.

----- UNIT 27 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Avoiding collisions
Type: paragraph
Context before:
In order to allow you to choose a port number for your Services, we must
ensure that no two Services can collide. Kubernetes does that by allocating each
Service its own IP address.
UNIT TEXT:
<<<
To ensure each Service receives a unique IP, an internal allocator atomically
updates a global allocation map in etcd
prior to creating each Service. The map object must exist in the registry for
Services to get IP address assignments, otherwise creations will
fail with a message indicating an IP address could not be allocated.
>>>
Context after:
In the control plane, a background controller is responsible for creating that
map (needed to support migrating from older versions of Kubernetes that used
in-memory locking). Kubernetes also uses controllers to check for invalid
assignments (eg due to administrator intervention) and for cleaning up allocated
IP addresses that are no longer used by any Services.

----- UNIT 28 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
* You want to have an external database cluster in production, but in your
  test environment you use your own databases.
* You want to point your Service to a Service in a different
  namespace or on another cluster.
* You are migrating a workload to Kubernetes. While evaluating the approach,
  you run only a proportion of your backends in Kubernetes.
UNIT TEXT:
<<<
In any of these scenarios you can define a Service _without_ a Pod selector.
For example:
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
```

----- UNIT 29 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: code_block
Context before:
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/azure-load-balancer-internal: "true"
[...]
```
UNIT TEXT:
<<<
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.kubernetes.io/ibm-load-balancer-cloud-provider-ip-type: "private"
[...]
```
>>>
Context after:
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/openstack-internal-load-balancer: "true"
[...]
```

----- UNIT 30 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type NodePort
Type: paragraph
Context before:
Using a NodePort gives you the freedom to set up your own load balancing solution,
to configure environments that are not fully supported by Kubernetes, or even
to just expose one or more nodes' IPs directly.
UNIT TEXT:
<<<
Note that this Service is visible as `<NodeIP>:spec.ports[*].nodePort`
and `.spec.clusterIP:spec.ports[*].port`. (If the `--nodeport-addresses` flag in kube-proxy is set, <NodeIP> would be filtered NodeIP(s).)
>>>
Context after:
For example:

----- UNIT 31 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: code_block
Context before:
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/openstack-internal-load-balancer: "true"
[...]
```
UNIT TEXT:
<<<
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/cce-load-balancer-internal-vpc: "true"
[...]
```
>>>
Context after:
```yaml
[...]
metadata:
  annotations:
    service.kubernetes.io/qcloud-loadbalancer-internal-subnetid: subnet-xxxxx
[...]
```

----- UNIT 32 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```shell
kubectl get secrets
```
UNIT TEXT:
<<<
```
NAME                  TYPE                                  DATA      AGE
default-token-il9rc   kubernetes.io/service-account-token   1         1d
nginxsecret           kubernetes.io/tls                     2         1m
```
>>>
Context after:
And also the configmap:

----- UNIT 33 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > UDP
Type: paragraph
UNIT TEXT:
<<<
You can use UDP for most Services. For type=LoadBalancer Services, UDP support
depends on the cloud provider offering this facility.
>>>

----- UNIT 34 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > TLS support on AWS
Type: paragraph
UNIT TEXT:
<<<
For partial TLS / SSL support on clusters running on AWS, you can add three
annotations to a `LoadBalancer` service:
>>>
Context after:
```yaml
metadata:
  name: my-service
  annotations:
    service.beta.kubernetes.io/aws-load-balancer-ssl-cert: arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012
```

----- UNIT 35 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > External IPs
Type: paragraph
Context before:
If there are external IPs that route to one or more cluster nodes, Kubernetes Services can be exposed on those
`externalIPs`. Traffic that ingresses into the cluster with the external IP (as destination IP), on the Service port,
will be routed to one of the Service endpoints. `externalIPs` are not managed by Kubernetes and are the responsibility
of the cluster administrator.
UNIT TEXT:
<<<
In the Service spec, `externalIPs` can be specified along with any of the `ServiceTypes`.
In the example below, "`my-service`" can be accessed by clients on "`80.11.12.10:80`" (`externalIP:port`)
>>>
Context after:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: MyApp
  ports:
    - name: http
      protocol: TCP
      port: 80
      targetPort: 9376
  externalIPs:
    - 80.11.12.10
```

----- UNIT 36 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```
NAME                               READY     STATUS    RESTARTS   AGE
curl-deployment-1515033274-1410r   1/1       Running   0          1m
```
UNIT TEXT:
<<<
```shell
kubectl exec curl-deployment-1515033274-1410r -- curl https://my-nginx --cacert /etc/nginx/ssl/tls.crt
...
<title>Welcome to nginx!</title>
...
```
>>>

----- UNIT 37 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Network Load Balancer support on AWS
Type: table
Context before:
In order for client traffic to reach instances behind an NLB, the Node security
groups are modified with the following IP rules:
UNIT TEXT:
<<<
| Rule | Protocol | Port(s) | IpRange(s) | IpRange Description |
|------|----------|---------|------------|---------------------|
| Health Check | TCP | NodePort(s) (`.spec.healthCheckNodePort` for `.spec.externalTrafficPolicy = Local`) | VPC CIDR | kubernetes.io/rule/nlb/health=\<loadBalancerName\> |
| Client Traffic | TCP | NodePort(s) | `.spec.loadBalancerSourceRanges` (defaults to `0.0.0.0/0`) | kubernetes.io/rule/nlb/client=\<loadBalancerName\> |
| MTU Discovery | ICMP | 3,4 | `.spec.loadBalancerSourceRanges` (defaults to `0.0.0.0/0`) | kubernetes.io/rule/nlb/mtu=\<loadBalancerName\> |
>>>
Context after:
In order to limit which client IP's can access the Network Load Balancer,
specify `loadBalancerSourceRanges`.

----- UNIT 38 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IP implementation > Service IP addresses
Type: paragraph
Context before:
Unlike Pod IP addresses, which actually route to a fixed destination,
Service IPs are not actually answered by a single host. Instead, kube-proxy
uses iptables (packet processing logic in Linux) to define _virtual_ IP addresses
which are transparently redirected as needed. When clients connect to the
VIP, their traffic is automatically transported to an appropriate endpoint.
The environment variables and DNS for Services are actually populated in
terms of the Service's virtual IP address (and port).
UNIT TEXT:
<<<
kube-proxy supports three proxy modes&mdash;userspace, iptables and IPVS&mdash;which
each operate slightly differently.
>>>

----- UNIT 39 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > Environment variables
Type: paragraph
Context before:
```shell
REDIS_MASTER_SERVICE_HOST=10.0.0.11
REDIS_MASTER_SERVICE_PORT=6379
REDIS_MASTER_PORT=tcp://10.0.0.11:6379
REDIS_MASTER_PORT_6379_TCP=tcp://10.0.0.11:6379
REDIS_MASTER_PORT_6379_TCP_PROTO=tcp
REDIS_MASTER_PORT_6379_TCP_PORT=6379
REDIS_MASTER_PORT_6379_TCP_ADDR=10.0.0.11
```
UNIT TEXT:
<<<
Note:
When you have a Pod that needs to access a Service, and you are using
the environment variable method to publish the port and cluster IP to the client
Pods, you must create the Service *before* the client Pods come into existence.
Otherwise, those client Pods won't have their environment variables populated.
>>>
Context after:
If you only use DNS to discover the cluster IP for a Service, you don't need to
worry about this ordering issue.

----- UNIT 40 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > SCTP
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="stable"]]
>>>
Context after:
When using a network plugin that supports SCTP traffic, you can use SCTP for
most Services. For type=LoadBalancer Services, SCTP support depends on the cloud
provider offering this facility. (Most do not).

Now answer with 40 JSON lines, n = 1..40.