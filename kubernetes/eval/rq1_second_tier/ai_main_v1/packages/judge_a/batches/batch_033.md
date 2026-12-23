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
You will label 27 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 27 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_033", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_033". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Page: tasks/access-application-cluster/create-external-load-balancer.md
Section: Create an External Load Balancer
Type: paragraph
Context before:
Note:
This feature is only available for cloud providers or environments which support external load balancers.
UNIT TEXT:
<<<
When creating a service, you have the option of automatically creating a
cloud network load balancer. This provides an externally-accessible IP address
that sends traffic to the correct port on your cluster nodes
_provided your cluster runs in a supported environment and is configured with
the correct cloud load balancer provider package_.
>>>
Context after:
For information on provisioning and using an Ingress resource that can give
services externally-reachable URLs, load balance the traffic, terminate SSL etc.,
please check the [Ingress](/docs/concepts/services-networking/ingress/)
documentation.

----- UNIT 2 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: code_block
Context before:
This specification will create a Service which targets TCP port 80 on any Pod
with the `run: my-nginx` label, and expose it on an abstracted Service port
(`targetPort`: is the port the container accepts traffic on, `port`: is the
abstracted Service port, which can be any port other pods use to access the
Service).
View [Service](/docs/reference/generated/kubernetes-api/[[param "version"]]/#service-v1-core)
API object to see the list of supported fields in service definition.
Check your Service:
UNIT TEXT:
<<<
```shell
kubectl get svc my-nginx
```
>>>
Context after:
```
NAME       TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
my-nginx   ClusterIP   10.0.162.149   <none>        80/TCP    21s
```

----- UNIT 3 -----
Page: tasks/debug-application-cluster/debug-application.md
Section: Troubleshoot Applications > Diagnosing the problem > Debugging Services > My service is missing endpoints
Type: paragraph
Context before:
If the list of pods matches expectations, but your endpoints are still empty, it's possible that you don't
have the right ports exposed. If your service has a `containerPort` specified, but the Pods that are
selected don't have that port listed, then they won't be added to the endpoints list.
UNIT TEXT:
<<<
Verify that the pod's `containerPort` matches up with the Service's `targetPort`
>>>

----- UNIT 4 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > Types of Ingress > Simple fanout
Type: paragraph
Context before:
The Ingress controller provisions an implementation-specific load balancer
that satisfies the Ingress, as long as the Services (`service1`, `service2`) exist.
When it has done so, you can see the address of the load balancer at the
Address field.
UNIT TEXT:
<<<
Note:
Depending on the [Ingress controller](/docs/concepts/services-networking/ingress-controllers/)
you are using, you may need to create a default-http-backend
[Service](/docs/concepts/services-networking/service/).
>>>

----- UNIT 5 -----
Page: concepts/cluster-administration/networking.md
Section: Cluster Networking
Type: paragraph
UNIT TEXT:
<<<
Networking is a central part of Kubernetes, but it can be challenging to
understand exactly how it is expected to work. There are 4 distinct networking
problems to address:
>>>
Context after:
1. Highly-coupled container-to-container communications: this is solved by
   Pods and `localhost` communications.
2. Pod-to-Pod communications: this is the primary focus of this document.
3. Pod-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).
4. External-to-Service communications: this is covered by [services](/docs/concepts/services-networking/service/).

----- UNIT 6 -----
Page: tasks/administer-cluster/manage-resources/memory-constraint-namespace.md
Section: Configure Minimum and Maximum Memory Constraints for a Namespace > Create a LimitRange and a Pod
Type: paragraph
Context before:
```shell
kubectl get limitrange mem-min-max-demo-lr --namespace=constraints-mem-example --output=yaml
```
UNIT TEXT:
<<<
The output shows the minimum and maximum memory constraints as expected. But
notice that even though you didn't specify default values in the configuration
file for the LimitRange, they were created automatically.
>>>
Context after:
```
  limits:
  - default:
      memory: 1Gi
    defaultRequest:
      memory: 1Gi
    max:
      memory: 1Gi
    min:
      memory: 500Mi
    type: Container
```

----- UNIT 7 -----
Page: concepts/overview/working-with-objects/namespaces.md
Section: Namespaces > Namespaces and DNS
Type: paragraph
UNIT TEXT:
<<<
When you create a [Service](/docs/concepts/services-networking/service/),
it creates a corresponding [DNS entry](/docs/concepts/services-networking/dns-pod-service/).
This entry is of the form `<service-name>.<namespace-name>.svc.cluster.local`, which means
that if a container just uses `<service-name>`, it will resolve to the service which
is local to a namespace. This is useful for using the same configuration across
multiple namespaces such as Development, Staging and Production. If you want to reach
across namespaces, you need to use the fully qualified domain name (FQDN).
>>>

----- UNIT 8 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > External IPs
Type: code_block
Context before:
In the Service spec, `externalIPs` can be specified along with any of the `ServiceTypes`.
In the example below, "`my-service`" can be accessed by clients on "`80.11.12.10:80`" (`externalIP:port`)
UNIT TEXT:
<<<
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
>>>

----- UNIT 9 -----
Page: concepts/services-networking/service.md
Section: Service > Motivation
Type: paragraph
Context before:
Each Pod gets its own IP address, however in a Deployment, the set of Pods
running in one moment in time could be different from
the set of Pods running that application a moment later.
UNIT TEXT:
<<<
This leads to a problem: if some set of Pods (call them "backends") provides
functionality to other Pods (call them "frontends") inside your cluster,
how do the frontends find out and keep track of which IP address to connect
to, so that the frontend can use the backend part of the workload?
>>>
Context after:
Enter _Services_.

----- UNIT 10 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: Service
metadata:
  name: my-service
spec:
  selector:
    app: MyApp
  ports:
    - protocol: TCP
      port: 80
      targetPort: 9376
```
UNIT TEXT:
<<<
This specification creates a new Service object named "my-service", which
targets TCP port 9376 on any Pod with the `app=MyApp` label.
>>>
Context after:
Kubernetes assigns this Service an IP address (sometimes called the "cluster IP"),
which is used by the Service proxies
(see [Virtual IPs and service proxies](#virtual-ips-and-service-proxies) below).

----- UNIT 11 -----
Page: tasks/access-application-cluster/create-external-load-balancer.md
Section: Create an External Load Balancer > Preserving the client source IP
Type: code_block
Context before:
Setting `externalTrafficPolicy` to Local in the Service configuration file
activates this feature.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  name: example-service
spec:
  selector:
    app: example
  ports:
    - port: 8765
      targetPort: 9376
  externalTrafficPolicy: Local
  type: LoadBalancer
```
>>>

----- UNIT 12 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes)
Type: paragraph
UNIT TEXT:
<<<
For some parts of your application (for example, frontends) you may want to expose a
Service onto an external IP address, that's outside of your cluster.
>>>
Context after:
Kubernetes `ServiceTypes` allow you to specify what kind of Service you want.
The default is `ClusterIP`.

----- UNIT 13 -----
Page: concepts/services-networking/service.md
Section: Service > Multi-Port Services
Type: code_block
Context before:
For some Services, you need to expose more than one port.
Kubernetes lets you configure multiple port definitions on a Service object.
When using multiple ports for a Service, you must give all of your ports names
so that these are unambiguous.
For example:
UNIT TEXT:
<<<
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
    - name: https
      protocol: TCP
      port: 443
      targetPort: 9377
```
>>>
Context after:
Note:
As with Kubernetes names in general, names for ports
must only contain lowercase alphanumeric characters and `-`. Port names must
also start and end with an alphanumeric character.

----- UNIT 14 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service
Type: paragraph
Context before:
Port definitions in Pods have names, and you can reference these names in the
`targetPort` attribute of a Service. This works even if there is a mixture
of Pods in the Service using a single configured name, with the same network
protocol available via different port numbers.
This offers a lot of flexibility for deploying and evolving your Services.
For example, you can change the port numbers that Pods expose in the next
version of your backend software, without breaking clients.
UNIT TEXT:
<<<
The default protocol for Services is TCP; you can also use any other
[supported protocol](#protocol-support).
>>>
Context after:
As many Services need to expose more than one port, Kubernetes supports multiple
port definitions on a Service object.
Each port definition can have the same `protocol`, or a different one.

----- UNIT 15 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv6 address from the IPv6 range set via `--service-cluster-ip-range` flag on kube-controller-manager.
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Service
metadata:
  labels:
    app: MyApp
  name: my-service
spec:
  clusterIP: fd00::5118
  clusterIPs:
  - fd00::5118
  ipFamilies:
  - IPv6
  ipFamilyPolicy: SingleStack
  ports:
  - port: 80
    protocol: TCP
    targetPort: 80
  selector:
    app: MyApp
  sessionAffinity: None
  type: ClusterIP
status:
  loadBalancer: {}
```
>>>
Context after:
Create the following Service that explicitly defines `PreferDualStack` in `.spec.ipFamilyPolicy`. Kubernetes will assign both IPv4 and IPv6 addresses (as this cluster has dual-stack enabled) and select the `.spec.ClusterIP` from the list of `.spec.ClusterIPs` based on the address family of the first element in the `.spec.ipFamilies` array.

----- UNIT 16 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: paragraph
Context before:
```
NAME       TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
my-nginx   ClusterIP   10.0.162.149   <none>        80/TCP    21s
```
UNIT TEXT:
<<<
As mentioned previously, a Service is backed by a group of Pods. These Pods are
exposed through `endpoints`. The Service's selector will be evaluated continuously
and the results will be POSTed to an Endpoints object also named `my-nginx`.
When a Pod dies, it is automatically removed from the endpoints, and new Pods
matching the Service's selector will automatically get added to the endpoints.
Check the endpoints, and note that the IPs are the same as the Pods created in
the first step:
>>>
Context after:
```shell
kubectl describe svc my-nginx
```

----- UNIT 17 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > What is Ingress?
Type: paragraph
UNIT TEXT:
<<<
[Ingress](/docs/reference/generated/kubernetes-api/[[param "version"]]/#ingress-v1-networking-k8s-io) exposes HTTP and HTTPS routes from outside the cluster to
services within the cluster.
Traffic routing is controlled by rules defined on the Ingress resource.
>>>
Context after:
Here is a simple example where an Ingress sends all its traffic to one Service:

graph LR;
  client([client])-. Ingress-managed <br> load balancer .->ingress[Ingress];
  ingress-->|routing rule|service[Service];
  subgraph cluster
  ingress;
  service-->pod1[Pod];
  service-->pod2[Pod];
  end
  classDef plain fill:#ddd,stroke:#fff,stroke-width:4px,color:#000;
  classDef k8s fill:#326ce5,stroke:#fff,stroke-width:4px,color:#fff;
  classDef cluster fill:#fff,stroke:#bbb,stroke-width:2px,color:#326ce5;
  class ingress,service,pod1,pod2 k8s;
  class client plain;
  class cluster cluster;

----- UNIT 18 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes)
Type: paragraph
Context before:
Kubernetes `ServiceTypes` allow you to specify what kind of Service you want.
The default is `ClusterIP`.
UNIT TEXT:
<<<
`Type` values and their behaviors are:
>>>
Context after:
* `ClusterIP`: Exposes the Service on a cluster-internal IP. Choosing this value
  makes the Service only reachable from within the cluster. This is the
  default `ServiceType`.
* [`NodePort`](#nodeport): Exposes the Service on each Node's IP at a static port
  (the `NodePort`). A `ClusterIP` Service, to which the `NodePort` Service
  routes, is automatically created. You'll be able to contact the `NodePort` Service,
  from outside the cluster,
  by requesting `<NodeIP>:<NodePort>`.
* [`LoadBalancer`](#loadbalancer): Exposes the Service externally using a cloud
  provider's load balancer. `Nod

----- UNIT 19 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing the Service
Type: code_block
Context before:
For some parts of your applications you may want to expose a Service onto an
external IP address. Kubernetes supports two ways of doing this: NodePorts and
LoadBalancers. The Service created in the last section already used `NodePort`,
so your nginx HTTPS replica is ready to serve traffic on the internet if your
node has a public IP.
UNIT TEXT:
<<<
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
>>>
Context after:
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

----- UNIT 20 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: code_block
Context before:
```shell
kubectl expose deployment/my-nginx
```
UNIT TEXT:
<<<
```
service/my-nginx exposed
```
>>>
Context after:
This is equivalent to `kubectl apply -f` the following yaml:

----- UNIT 21 -----
Page: tasks/debug-application-cluster/debug-service.md
Section: Debug Services > Are the Pods working?
Type: paragraph
Context before:
At this point, you know that your Service exists and has selected your Pods.
At the beginning of this walk-through, you verified the Pods themselves.
Let's check again that the Pods are actually working - you can bypass the
Service mechanism and go straight to the Pods, as listed by the Endpoints
above.
UNIT TEXT:
<<<
Note:
These commands use the Pod port (9376), rather than the Service port (80).
>>>
Context after:
From within a Pod:

----- UNIT 22 -----
Page: reference/access-authn-authz/rbac.md
Section: Using RBAC Authorization > Command-line utilities > `kubectl create role`
Type: list
Context before:
Creates a Role object defining permissions within a single namespace. Examples:
UNIT TEXT:
<<<
* Create a Role named "pod-reader" that allows users to perform `get`, `watch` and `list` on pods:

    ```shell
    kubectl create role pod-reader --verb=get --verb=list --verb=watch --resource=pods
    ```

* Create a Role named "pod-reader" with resourceNames specified:

    ```shell
    kubectl create role pod-reader --verb=get --resource=pods --resource-name=readablepod --resource-name=anotherpod
    ```

* Create a Role named "foo" with apiGroups specified:

    ```shell
    kubectl create role foo --verb=get,list,watch --resource=replicasets.apps
    ```

* Create a Role named "foo" with subresource permissions:

    ```shell
    kubectl create role foo --verb=get,list,watch --resource=pods,pods/status
    ```

* Create a Role named "my-component-lease-holder" with permissions to get/update a resource with a specific name:

    ```shell
    kubectl create role my-component-lease-holder --verb=get,list,watch,update --resource=lease --resource-name=my-component
    ```
>>>

----- UNIT 23 -----
Page: concepts/architecture/nodes.md
Section: Nodes > Node status > Node controller > Reliability
Type: paragraph
Context before:
The node controller is also responsible for evicting pods running on nodes with
`NoExecute` taints, unless those pods tolerate that taint.
The node controller also adds taints
corresponding to node problems like node unreachable or not ready. This means
that the scheduler won't place Pods onto unhealthy nodes.
UNIT TEXT:
<<<
Caution:
`kubectl cordon` marks a node as 'unschedulable', which has the side effect of the service
controller removing the node from any LoadBalancer node target lists it was previously
eligible for, effectively removing incoming load balancer traffic from the cordoned node(s).
>>>

----- UNIT 24 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services
Type: code_block
Context before:
```shell
kubectl describe svc -l app=MyApp
```
UNIT TEXT:
<<<
```
Name:              my-service
Namespace:         default
Labels:            app=MyApp
Annotations:       <none>
Selector:          app=MyApp
Type:              ClusterIP
IP Family Policy:  PreferDualStack
IP Families:       IPv4,IPv6
IP:                10.0.216.242
IPs:               10.0.216.242,fd00::af55
Port:              <unset>  80/TCP
TargetPort:        9376/TCP
Endpoints:         <none>
Session Affinity:  None
Events:            <none>
```
>>>

----- UNIT 25 -----
Page: tasks/debug-application-cluster/logging-stackdriver.md
Section: Logging Using Stackdriver > Deploying > Deploying to a new cluster > Other platforms
Type: paragraph
UNIT TEXT:
<<<
To deploy Stackdriver Logging on a *new* cluster that you're
creating using `kube-up.sh`, do the following:
>>>
Context after:
1. Set the `KUBE_LOGGING_DESTINATION` environment variable to `gcp`.
1. **If not running on GCE**, include the `beta.kubernetes.io/fluentd-ds-ready=true`
in the `KUBE_NODE_LABELS` variable.

----- UNIT 26 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Creating a Service
Type: code_block
Context before:
```shell
kubectl get svc my-nginx
```
UNIT TEXT:
<<<
```
NAME       TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)   AGE
my-nginx   ClusterIP   10.0.162.149   <none>        80/TCP    21s
```
>>>
Context after:
As mentioned previously, a Service is backed by a group of Pods. These Pods are
exposed through `endpoints`. The Service's selector will be evaluated continuously
and the results will be POSTed to an Endpoints object also named `my-nginx`.
When a Pod dies, it is automatically removed from the endpoints, and new Pods
matching the Service's selector will automatically get added to the endpoints.
Check the endpoints, and note that the IPs are the same as the Pods created in
the first step:

----- UNIT 27 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service
Type: paragraph
Context before:
The controller for the Service selector continuously scans for Pods that
match its selector, and then POSTs any updates to an Endpoint object
also named "my-service".
UNIT TEXT:
<<<
Note:
A Service can map _any_ incoming `port` to a `targetPort`. By default and
for convenience, the `targetPort` is set to the same value as the `port`
field.
>>>
Context after:
Port definitions in Pods have names, and you can reference these names in the
`targetPort` attribute of a Service. This works even if there is a mixture
of Pods in the Service using a single configured name, with the same network
protocol available via different port numbers.
This offers a lot of flexibility for deploying and evolving your Services.
For example, you can change the port numbers that Pods expose in the next
version of your backend software, without breaking clients.

Now answer with 27 JSON lines, n = 1..27.