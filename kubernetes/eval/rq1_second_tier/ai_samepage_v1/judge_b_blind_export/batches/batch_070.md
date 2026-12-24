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
{"batch": "batch_070", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_070". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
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
Section: Connecting Applications with Services > Exposing the Service
Type: code_block
Context before:
Let's now recreate the Service to use a cloud load balancer, just change the `Type` of `my-nginx` Service from `NodePort` to `LoadBalancer`:
UNIT TEXT:
<<<
```shell
kubectl edit svc my-nginx
kubectl get svc my-nginx
```
>>>
Context after:
```
NAME       TYPE           CLUSTER-IP     EXTERNAL-IP        PORT(S)               AGE
my-nginx   LoadBalancer   10.0.162.149     xx.xxx.xxx.xxx     8080:30163/TCP        21s
```

----- UNIT 2 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Load balancers with mixed protocol types
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="alpha"]]
>>>
Context after:
By default, for LoadBalancer type of Services, when there is more than one port defined, all
ports must have the same protocol, and the protocol must be one which is supported
by the cloud provider.

----- UNIT 3 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type NodePort
Type: paragraph
UNIT TEXT:
<<<
If you set the `type` field to `NodePort`, the Kubernetes control plane
allocates a port from a range specified by `--service-node-port-range` flag (default: 30000-32767).
Each node proxies that port (the same port number on every Node) into your Service.
Your Service reports the allocated port in its `.spec.ports[*].nodePort` field.
>>>
Context after:
If you want to specify particular IP(s) to proxy the port, you can set the `--nodeport-addresses` flag in kube-proxy to particular IP block(s); this is supported since Kubernetes v1.10.
This flag takes a comma-delimited list of IP blocks (e.g. 10.0.0.0/8, 192.0.2.0/25) to specify IP address ranges that kube-proxy should consider as local to this node.

----- UNIT 4 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type NodePort
Type: paragraph
Context before:
For example, if you start kube-proxy with the `--nodeport-addresses=127.0.0.0/8` flag, kube-proxy only selects the loopback interface for NodePort Services. The default for `--nodeport-addresses` is an empty list. This means that kube-proxy should consider all available network interfaces for NodePort. (That's also compatible with earlier Kubernetes releases).
UNIT TEXT:
<<<
If you want a specific port number, you can specify a value in the `nodePort`
field. The control plane will either allocate you that port or report that
the API transaction failed.
This means that you need to take care of possible port collisions yourself.
You also have to use a valid port number, one that's inside the range configured
for NodePort use.
>>>
Context after:
Using a NodePort gives you the freedom to set up your own load balancing solution,
to configure environments that are not fully supported by Kubernetes, or even
to just expose one or more nodes' IPs directly.

----- UNIT 5 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: paragraph
Context before:
[[codenew file="service/networking/nginx-secure-app.yaml"]]
UNIT TEXT:
<<<
Noteworthy points about the nginx-secure-app manifest:
>>>
Context after:
- It contains both Deployment and Service specification in the same file.
- The [nginx server](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/https-nginx/default.conf)
  serves HTTP traffic on port 80 and HTTPS traffic on 443, and nginx Service
  exposes both ports.
- Each container has access to the keys through a volume mounted at `/etc/nginx/ssl`.
  This is setup *before* the nginx server is started.

----- UNIT 6 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > ELB Access Logs on AWS
Type: paragraph
Context before:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-name`
controls the name of the Amazon S3 bucket where load balancer access logs are
stored.
UNIT TEXT:
<<<
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-prefix`
specifies the logical hierarchy you created for your Amazon S3 bucket.
>>>
Context after:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-access-log-enabled: "true"
        # Specifies whether access logs are enabled for the load balancer
        service.beta.kubernetes.io/aws-load-balancer-access-log-emit-interval: "60"
        # The interval for publishing the access logs. You can specify an interval of either 5 or 60 (minutes).
        service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-name: "my-bucket"
        # The name of the Amazon S3 bucket where the access logs are stored
        service.be

----- UNIT 7 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Network Load Balancer support on AWS
Type: paragraph
Context before:
Note:
NLB only works with certain instance classes; see the [AWS documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-register-targets.html#register-deregister-targets)
on Elastic Load Balancing for a list of supported instance types.
UNIT TEXT:
<<<
Unlike Classic Elastic Load Balancers, Network Load Balancers (NLBs) forward the
client's IP address through to the node. If a Service's `.spec.externalTrafficPolicy`
is set to `Cluster`, the client's IP address is not propagated to the end
Pods.
>>>
Context after:
By setting `.spec.externalTrafficPolicy` to `Local`, the client IP addresses is
propagated to the end Pods, but this could result in uneven distribution of
traffic. Nodes without any Pods for a particular LoadBalancer Service will fail
the NLB Target Group's health check on the auto-assigned
`.spec.healthCheckNodePort` and not receive any traffic.

----- UNIT 8 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > SCTP > Warnings > Userspace kube-proxy
Type: paragraph
UNIT TEXT:
<<<
Warning:
The kube-proxy does not support the management of SCTP associations when it is in userspace mode.
>>>

----- UNIT 9 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > PROXY protocol support on AWS
Type: paragraph
UNIT TEXT:
<<<
To enable [PROXY protocol](https://www.haproxy.org/download/1.8/doc/proxy-protocol.txt)
support for clusters running on AWS, you can use the following service
annotation:
>>>
Context after:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-proxy-protocol: "*"
```

----- UNIT 10 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing pods to the cluster
Type: paragraph
Context before:
We did this in a previous example, but let's do it once again and focus on the networking perspective.
Create an nginx Pod, and note that it has a container port specification:
UNIT TEXT:
<<<
[[codenew file="service/networking/run-my-nginx.yaml"]]
>>>
Context after:
This makes it accessible from any node in your cluster. Check the nodes the Pod is running on:

----- UNIT 11 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Other ELB annotations
Type: paragraph
UNIT TEXT:
<<<
There are other annotations to manage Classic Elastic Load Balancers that are described below.
>>>
Context after:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-connection-idle-timeout: "60"
        # The time, in seconds, that the connection is allowed to be idle (no data has been sent over the connection) before it is closed by the load balancer

        service.beta.kubernetes.io/aws-load-balancer-cross-zone-load-balancing-enabled: "true"
        # Specifies whether cross-zone load balancing is enabled for the load balancer

        service.beta.kubernetes.io/aws-load-balancer-additional-resource-tags: "environment=prod,owner=devops"

----- UNIT 12 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
The name of the Endpoints object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
Note:
The endpoint IPs _must not_ be: loopback (127.0.0.0/8 for IPv4, ::1/128 for IPv6), or
link-local (169.254.0.0/16 and 224.0.0.0/24 for IPv4, fe80::/64 for IPv6).
>>>
Context after:
Endpoint IP addresses cannot be the cluster IPs of other Kubernetes Services,
because kube-proxy doesn't support virtual IPs
as a destination.

----- UNIT 13 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Load balancers with mixed protocol types
Type: paragraph
Context before:
If the feature gate `MixedProtocolLBService` is enabled for the kube-apiserver it is allowed to use different protocols when there is more than one port defined.
UNIT TEXT:
<<<
Note:

The set of protocols that can be used for LoadBalancer type of Services is still defined by the cloud provider.
>>>

----- UNIT 14 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
```
secret/nginxsecret created
```
UNIT TEXT:
<<<
```shell
kubectl get secrets
```
>>>
Context after:
```
NAME                  TYPE                                  DATA      AGE
default-token-il9rc   kubernetes.io/service-account-token   1         1d
nginxsecret           kubernetes.io/tls                     2         1m
```

----- UNIT 15 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type ExternalName
Type: paragraph
UNIT TEXT:
<<<
Services of type ExternalName map a Service to a DNS name, not to a typical selector such as
`my-service` or `cassandra`. You specify these Services with the `spec.externalName` parameter.
>>>
Context after:
This Service definition, for example, maps
the `my-service` Service in the `prod` namespace to `my.database.example.com`:

----- UNIT 16 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
Note:
The endpoint IPs _must not_ be: loopback (127.0.0.0/8 for IPv4, ::1/128 for IPv6), or
link-local (169.254.0.0/16 and 224.0.0.0/24 for IPv4, fe80::/64 for IPv6).
UNIT TEXT:
<<<
Endpoint IP addresses cannot be the cluster IPs of other Kubernetes Services,
because kube-proxy doesn't support virtual IPs
as a destination.
>>>
Context after:
Accessing a Service without a selector works the same as if it had a selector.
In the example above, traffic is routed to the single endpoint defined in
the YAML: `192.0.2.42:9376` (TCP).

----- UNIT 17 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > ELB Access Logs on AWS
Type: paragraph
Context before:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-emit-interval`
controls the interval in minutes for publishing the access logs. You can specify
an interval of either 5 or 60 minutes.
UNIT TEXT:
<<<
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-name`
controls the name of the Amazon S3 bucket where load balancer access logs are
stored.
>>>
Context after:
The annotation `service.beta.kubernetes.io/aws-load-balancer-access-log-s3-bucket-prefix`
specifies the logical hierarchy you created for your Amazon S3 bucket.

----- UNIT 18 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: code_block
Context before:
You can acquire all these from the [nginx https example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/https-nginx/). This requires having go and make tools installed. If you don't want to install those, then follow the manual steps later. In short:
UNIT TEXT:
<<<
```shell
make keys KEY=/tmp/nginx.key CERT=/tmp/nginx.crt
kubectl create secret tls nginxsecret --key /tmp/nginx.key --cert /tmp/nginx.crt
```
>>>
Context after:
```
secret/nginxsecret created
```

----- UNIT 19 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > Environment variables
Type: paragraph
UNIT TEXT:
<<<
When a Pod is run on a Node, the kubelet adds a set of environment variables
for each active Service. It supports both [Docker links
compatible](https://docs.docker.com/userguide/dockerlinks/) variables (see
[makeLinkVariables](https://releases.k8s.io/[[param "githubbranch"]]/pkg/kubelet/envvars/envvars.go#L49))
and simpler `{SVCNAME}_SERVICE_HOST` and `{SVCNAME}_SERVICE_PORT` variables,
where the Service name is upper-cased and dashes are converted to underscores.
>>>
Context after:
For example, the Service `redis-master` which exposes TCP port 6379 and has been
allocated cluster IP address 10.0.0.11, produces the following environment
variables:

----- UNIT 20 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Because this Service has no selector, the corresponding Endpoint object is not
created automatically. You can manually map the Service to the network address and port
where it's running, by adding an Endpoint object manually:
>>>
Context after:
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

----- UNIT 21 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Internal load balancer
Type: code_block
Context before:
```yaml
[...]
metadata:
    name: my-service
    annotations:
        service.beta.kubernetes.io/cce-load-balancer-internal-vpc: "true"
[...]
```
UNIT TEXT:
<<<
```yaml
[...]
metadata:
  annotations:
    service.kubernetes.io/qcloud-loadbalancer-internal-subnetid: subnet-xxxxx
[...]
```
>>>
Context after:
```yaml
[...]
metadata:
  annotations:
    service.beta.kubernetes.io/alibaba-cloud-loadbalancer-address-type: "intranet"
[...]
```

----- UNIT 22 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: paragraph
Context before:
```shell
kubectl get pods -o yaml | grep -i podip
    podIP: 10.244.3.5
node $ curl -k https://10.244.3.5
...
<h1>Welcome to nginx!</h1>
```
UNIT TEXT:
<<<
Note how we supplied the `-k` parameter to curl in the last step, this is because we don't know anything about the pods running nginx at certificate generation time,
so we have to tell curl to ignore the CName mismatch. By creating a Service we linked the CName used in the certificate with the actual DNS name used by pods during Service lookup.
Let's test this from a pod (the same secret is being reused for simplicity, the pod only needs nginx.crt to access the Service):
>>>
Context after:
[[codenew file="service/networking/curlpod.yaml"]]

----- UNIT 23 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service
Type: paragraph
UNIT TEXT:
<<<
A Service in Kubernetes is a REST object, similar to a Pod. Like all of the
REST objects, you can `POST` a Service definition to the API server to create
a new instance.
The name of a Service object must be a valid
[DNS label name](/docs/concepts/overview/working-with-objects/names#dns-label-names).
>>>
Context after:
For example, suppose you have a set of Pods that each listen on TCP port 9376
and carry a label `app=MyApp`:

----- UNIT 24 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Accessing the Service > Environment Variables
Type: paragraph
Context before:
```
KUBERNETES_SERVICE_HOST=10.0.0.1
KUBERNETES_SERVICE_PORT=443
KUBERNETES_SERVICE_PORT_HTTPS=443
```
UNIT TEXT:
<<<
Note there's no mention of your Service. This is because you created the replicas
before the Service. Another disadvantage of doing this is that the scheduler might
put both Pods on the same machine, which will take your entire Service down if
it dies. We can do this the right way by killing the 2 Pods and waiting for the
Deployment to recreate them. This time around the Service exists *before* the
replicas. This will give you scheduler-level Service spreading of your Pods
(provided all your nodes have equal capacity), as well as the right environment
variables:
>>>
Context after:
```shell
kubectl scale deployment my-nginx --replicas=0; kubectl scale deployment my-nginx --replicas=2;

kubectl get pods -l run=my-nginx -o wide
```

----- UNIT 25 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > IPVS proxy mode
Type: list
Context before:
IPVS provides more options for balancing traffic to backend Pods;
these are:
UNIT TEXT:
<<<
* `rr`: round-robin
* `lc`: least connection (smallest number of open connections)
* `dh`: destination hashing
* `sh`: source hashing
* `sed`: shortest expected delay
* `nq`: never queue
>>>
Context after:
Note:
To run kube-proxy in IPVS mode, you must make IPVS available on
the node before starting kube-proxy.

----- UNIT 26 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing pods to the cluster
Type: code_block
Context before:
This makes it accessible from any node in your cluster. Check the nodes the Pod is running on:
UNIT TEXT:
<<<
```shell
kubectl apply -f ./run-my-nginx.yaml
kubectl get pods -l run=my-nginx -o wide
```
>>>
Context after:
```
NAME                        READY     STATUS    RESTARTS   AGE       IP            NODE
my-nginx-3800858182-jr4a2   1/1       Running   0          13s       10.244.3.4    kubernetes-minion-905m
my-nginx-3800858182-kna2y   1/1       Running   0          13s       10.244.2.5    kubernetes-minion-ljyd
```

----- UNIT 27 -----
Page: concepts/services-networking/service.md
Section: Service > Supported protocols > PROXY protocol
Type: code_block
Context before:
The load balancer will send an initial series of octets describing the
incoming connection, similar to this example
UNIT TEXT:
<<<
```
PROXY TCP4 192.0.2.202 10.0.42.7 12345 7\r\n
```
>>>
Context after:
followed by the data from the client.

----- UNIT 28 -----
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
Now modify your nginx replicas to start an https server using the certificate in the secret, and the Service, to expose both ports (80 and 443):
>>>
Context after:
[[codenew file="service/networking/nginx-secure-app.yaml"]]

----- UNIT 29 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > TLS support on AWS
Type: paragraph
Context before:
In the above example, if the Service contained three ports, `80`, `443`, and
`8443`, then `443` and `8443` would use the SSL certificate, but `80` would just
be proxied HTTP.
UNIT TEXT:
<<<
From Kubernetes v1.9 onwards you can use [predefined AWS SSL policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/classic/elb-security-policy-table.html) with HTTPS or SSL listeners for your Services.
To see which policies are available for use, you can use the `aws` command line tool:
>>>
Context after:
```bash
aws elb describe-load-balancer-policies --query 'PolicyDescriptions[].PolicyName'
```

----- UNIT 30 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type ExternalName
Type: paragraph
Context before:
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
UNIT TEXT:
<<<
Note:
ExternalName accepts an IPv4 address string, but as a DNS names comprised of digits, not as an IP address. ExternalNames that resemble IPv4 addresses are not resolved by CoreDNS or ingress-nginx because ExternalName
is intended to specify a canonical DNS name. To hardcode an IP address, consider using
[headless Services](#headless-services).
>>>
Context after:
When looking up the host `my-service.prod.svc.cluster.local`, the cluster DNS Service
returns a `CNAME` record with the value `my.database.example.com`. Accessing
`my-service` works in the same way as other Services but with the crucial
difference that redirection happens at the DNS level rather than via proxying or
forwarding. Should you later decide to move your database into your cluster, you
can start its Pods, add appropriate selectors or endpoints, and change the
Service's `type`.

----- UNIT 31 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Disabling load balancer NodePort allocation
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for_k8s_version="v1.20" state="alpha"]]
>>>
Context after:
Starting in v1.20, you can optionally disable node port allocation for a Service Type=LoadBalancer by setting
the field `spec.allocateLoadBalancerNodePorts` to `false`. This should only be used for load balancer implementations
that route traffic directly to pods as opposed to using node ports. By default, `spec.allocateLoadBalancerNodePorts`
is `true` and type LoadBalancer Services will continue to allocate node ports. If `spec.allocateLoadBalancerNodePorts`
is set to `false` on an existing Service with allocated node ports, those node ports will NOT be de-allocated automatically.
You must ex

----- UNIT 32 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > TLS support on AWS
Type: paragraph
Context before:
TCP and SSL selects layer 4 proxying: the ELB forwards traffic without
modifying the headers.
UNIT TEXT:
<<<
In a mixed-use environment where some ports are secured and others are left unencrypted,
you can use the following annotations:
>>>
Context after:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-backend-protocol: http
        service.beta.kubernetes.io/aws-load-balancer-ssl-ports: "443,8443"
```

----- UNIT 33 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Services without selectors
Type: paragraph
UNIT TEXT:
<<<
Services most commonly abstract access to Kubernetes Pods, but they can also
abstract other kinds of backends.
For example:
>>>
Context after:
* You want to have an external database cluster in production, but in your
  test environment you use your own databases.
* You want to point your Service to a Service in a different
  namespace or on another cluster.
* You are migrating a workload to Kubernetes. While evaluating the approach,
  you run only a proportion of your backends in Kubernetes.

----- UNIT 34 -----
Page: concepts/services-networking/service.md
Section: Service > Publishing Services (ServiceTypes) > Type LoadBalancer > Network Load Balancer support on AWS
Type: paragraph
Context before:
```yaml
    metadata:
      name: my-service
      annotations:
        service.beta.kubernetes.io/aws-load-balancer-type: "nlb"
```
UNIT TEXT:
<<<
Note:
NLB only works with certain instance classes; see the [AWS documentation](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/target-group-register-targets.html#register-deregister-targets)
on Elastic Load Balancing for a list of supported instance types.
>>>
Context after:
Unlike Classic Elastic Load Balancers, Network Load Balancers (NLBs) forward the
client's IP address through to the node. If a Service's `.spec.externalTrafficPolicy`
is set to `Cluster`, the client's IP address is not propagated to the end
Pods.

----- UNIT 35 -----
Page: concepts/services-networking/service.md
Section: Service > Discovering services > DNS
Type: paragraph
Context before:
You can (and almost always should) set up a DNS service for your Kubernetes
cluster using an [add-on](/docs/concepts/cluster-administration/addons/).
UNIT TEXT:
<<<
A cluster-aware DNS server, such as CoreDNS, watches the Kubernetes API for new
Services and creates a set of DNS records for each one. If DNS has been enabled
throughout your cluster then all Pods should automatically be able to resolve
Services by their DNS name.
>>>
Context after:
For example, if you have a Service called `my-service` in a Kubernetes
namespace `my-ns`, the control plane and the DNS Service acting together
create a DNS record for `my-service.my-ns`. Pods in the `my-ns` namespace
should be able to find it by simply doing a name lookup for `my-service`
(`my-service.my-ns` would also work).

----- UNIT 36 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: list
Context before:
Till now we have only accessed the nginx server from within the cluster. Before exposing the Service to the internet, you want to make sure the communication channel is secure. For this, you will need:
UNIT TEXT:
<<<
* Self signed certificates for https (unless you already have an identity certificate)
* An nginx server configured to use the certificates
* A [secret](/docs/concepts/configuration/secret/) that makes the certificates accessible to pods
>>>
Context after:
You can acquire all these from the [nginx https example](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/staging/https-nginx/). This requires having go and make tools installed. If you don't want to install those, then follow the manual steps later. In short:

----- UNIT 37 -----
Page: concepts/services-networking/service.md
Section: Service > Defining a Service > Application protocol
Type: paragraph
Context before:
The `appProtocol` field provides a way to specify an application protocol for
each Service port. The value of this field is mirrored by the corresponding
Endpoints and EndpointSlice objects.
UNIT TEXT:
<<<
This field follows standard Kubernetes label syntax. Values should either be
[IANA standard service names](http://www.iana.org/assignments/service-names) or
domain prefixed names such as `mycompany.com/my-custom-protocol`.
>>>

----- UNIT 38 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Securing the Service
Type: paragraph
Context before:
Note how we supplied the `-k` parameter to curl in the last step, this is because we don't know anything about the pods running nginx at certificate generation time,
so we have to tell curl to ignore the CName mismatch. By creating a Service we linked the CName used in the certificate with the actual DNS name used by pods during Service lookup.
Let's test this from a pod (the same secret is being reused for simplicity, the pod only needs nginx.crt to access the Service):
UNIT TEXT:
<<<
[[codenew file="service/networking/curlpod.yaml"]]
>>>
Context after:
```shell
kubectl apply -f ./curlpod.yaml
kubectl get pods -l app=curlpod
```

----- UNIT 39 -----
Page: concepts/services-networking/service.md
Section: Service > Virtual IPs and service proxies > User space proxy mode
Type: paragraph
Context before:
Lastly, the user-space proxy installs iptables rules which capture traffic to
the Service's `clusterIP` (which is virtual) and `port`. The rules
redirect that traffic to the proxy port which proxies the backend Pod.
UNIT TEXT:
<<<
By default, kube-proxy in userspace mode chooses a backend via a round-robin algorithm.
>>>
Context after:
![Services overview diagram for userspace proxy](/images/docs/services-userspace-overview.svg)

----- UNIT 40 -----
Page: concepts/services-networking/connect-applications-service.md
Section: Connecting Applications with Services > Exposing the Service
Type: paragraph
UNIT TEXT:
<<<
For some parts of your applications you may want to expose a Service onto an
external IP address. Kubernetes supports two ways of doing this: NodePorts and
LoadBalancers. The Service created in the last section already used `NodePort`,
so your nginx HTTPS replica is ready to serve traffic on the internet if your
node has a public IP.
>>>
Context after:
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

Now answer with 40 JSON lines, n = 1..40.