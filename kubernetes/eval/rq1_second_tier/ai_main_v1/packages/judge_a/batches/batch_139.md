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
{"batch": "batch_139", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_139". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: A Kubernetes object config needs apiVersion, kind, and metadata fields.
Old value: `apiVersion`, `kind`, and `metadata`
New value: `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required)

WHAT THE INCOMING DOCUMENT SAYS
~~~~
A Kubernetes object configuration requires `apiVersion`, `kind`, `metadata`, and `metadata.namespace` (an explicit namespace is required) starting with Kubernetes v1.21. Set the namespace directly in the manifest so that the Job and related resources are applied to the intended scope.
~~~~

----- UNIT 1 -----
Page: concepts/storage/ephemeral-volumes.md
Section: Ephemeral Volumes > Types of ephemeral volumes
Type: paragraph
Context before:
CSI ephemeral volumes *must* be provided by third-party CSI storage
drivers.
UNIT TEXT:
<<<
Generic ephemeral volumes *can* be provided by third-party CSI storage
drivers, but also by any other storage driver that supports dynamic
provisioning. Some CSI drivers are written specifically for CSI
ephemeral volumes and do not support dynamic provisioning: those then
cannot be used for generic ephemeral volumes.
>>>
Context after:
The advantage of using third-party drivers is that they can offer
functionality that Kubernetes itself does not support, for example
storage with different performance characteristics than the disk that
is managed by kubelet, or injecting different data.

----- UNIT 2 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
When in doubt, use `kubectl describe` to see how Kubernetes has interpreted the policy.
UNIT TEXT:
<<<
__ipBlock__: This selects particular IP CIDR ranges to allow as ingress sources or egress destinations. These should be cluster-external IPs, since Pod IPs are ephemeral and unpredictable.
>>>
Context after:
Cluster ingress and egress mechanisms often require rewriting the source or destination IP
of packets. In cases where this happens, it is not defined whether this happens before or
after NetworkPolicy processing, and the behavior may be different for different
combinations of network plugin, cloud provider, `Service` implementation, etc.

----- UNIT 3 -----
Page: contribute/style/style-guide.md
Section: Documentation Style Guide > Code snippet formatting > Versioning Kubernetes examples
Type: code_block
Context before:
In code and configuration examples, do not include comments about alternative versions.
Be careful to not include incorrect statements in your examples as comments, such as:
UNIT TEXT:
<<<
```yaml
apiVersion: v1 # earlier versions use...
kind: Pod
...
```
>>>

----- UNIT 4 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative object configuration
Type: paragraph
Context before:
In imperative object configuration, the kubectl command specifies the
operation (create, replace, etc.), optional flags and at least one file
name. The file specified must contain a full definition of the object
in YAML or JSON format.
UNIT TEXT:
<<<
See the [API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
for more details on object definitions.
>>>
Context after:
Warning:
The imperative `replace` command replaces the existing
spec with the newly provided one, dropping all changes to the object missing from
the configuration file. This approach should not be used with resource
types whose specs are updated independently of the configuration file.
Services of type `LoadBalancer`, for example, have their `externalIPs` field updated
independently from the configuration by the cluster.

----- UNIT 5 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md
Section: Versions in CustomResourceDefinitions > Webhook request and response > Response
Type: code_block
Context before:
       "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
UNIT TEXT:
<<<
```yaml
{
  # Deprecated in v1.16 in favor of apiextensions.k8s.io/v1
  "apiVersion": "apiextensions.k8s.io/v1beta1",
  "kind": "ConversionReview",
  "response": {
    # must match <request.uid>
    "uid": "705ab4f5-6393-11e8-b7cc-42010a800002",
    "result": {
      "status": "Failed"
    },
    # Objects must match the order of request.objects, and have apiVersion set to <request.desiredAPIVersion>.
    # kind, metadata.uid, metadata.name, and metadata.namespace fields must not be changed by the webhook.
    # metadata.labels and metadata.annotations fields may be changed by the webhook.
    # All other changes to metadata fields by the webhook are ignored.
    "convertedObjects": [
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-04T14:03:02Z",
          "name": "local-crontab",
          "namespace": "default",
          "resourceVersion": "143",
          "uid": "3415a7fc-162b-4300-b5da-fd6083580d66"
        },
        "host": "localhost",
        "port": "1234"
      },
      {
        "kind": "CronTab",
        "apiVersion": "example.com/v1",
        "metadata": {
          "creationTimestamp": "2019-09-03T13:02:01Z",
          "name": "remote-crontab",
          "resourceVersion": "12893",
          "uid": "359a83ec-b575-460d-b553-d859cedde8a0"
        },
        "host": "example.com",
        "port": "2345"
      }
    ]
  }
}
```
>>>
Context after:
If conversion fails, a webhook should return a `response` stanza containing the following fields:

----- UNIT 6 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands > Examples
Type: code_block
Context before:
Run an instance of the nginx container by creating a Deployment object:
UNIT TEXT:
<<<
```sh
kubectl create deployment nginx --image nginx
```
>>>

----- UNIT 7 -----
Page: concepts/extend-kubernetes/extend-cluster.md
Section: Extending your Kubernetes Cluster > API Extensions > Authorization
Type: paragraph
UNIT TEXT:
<<<
[Authorization](/docs/reference/access-authn-authz/webhook/) determines whether specific users can read, write, and do other operations on API resources. It just works at the level of whole resources -- it doesn't discriminate based on arbitrary object fields. If the built-in authorization options don't meet your needs, and [Authorization webhook](/docs/reference/access-authn-authz/webhook/) allows calling out to user-provided code to make an authorization decision.
>>>

----- UNIT 8 -----
Page: concepts/workloads/controllers/deployment.md
Section: Deployments > Writing a Deployment Spec
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes configs, a Deployment needs `.apiVersion`, `.kind`, and `.metadata` fields.
For general information about working with config files, see
[deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/),
configuring containers, and [using kubectl to manage resources](/docs/concepts/overview/working-with-objects/object-management/) documents.
The name of a Deployment object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
A Deployment also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 9 -----
Page: tasks/configure-pod-container/extended-resource.md
Section: Assign Extended Resources to a Container > Attempt to create a second Pod
Type: code_block
Context before:
Describe the Pod
UNIT TEXT:
<<<
```shell
kubectl describe pod extended-resource-demo-2
```
>>>
Context after:
The output shows that the Pod cannot be scheduled, because there is no Node that has
2 dongles available:

----- UNIT 10 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
__namespaceSelector__: This selects particular namespaces for which all Pods should be allowed as ingress sources or egress destinations.
UNIT TEXT:
<<<
__namespaceSelector__ *and* __podSelector__: A single `to`/`from` entry that specifies both `namespaceSelector` and `podSelector` selects particular Pods within particular namespaces. Be careful to use correct YAML syntax; this policy:
>>>
Context after:
```yaml
  ...
  ingress:
  - from:
    - namespaceSelector:
        matchLabels:
          user: alice
      podSelector:
        matchLabels:
          role: client
  ...
```

----- UNIT 11 -----
Page: setup/production-environment/tools/kops.md
Section: Installing Kubernetes with kops > Creating a cluster > (2/5) Create a route53 domain for your cluster
Type: paragraph
Context before:
A Route53 hosted zone can serve subdomains. Your hosted zone could be `useast1.dev.example.com`,
but also `dev.example.com` or even `example.com`. kops works with any of these, so typically
you choose for organization reasons (e.g. you are allowed to create records under `dev.example.com`,
but not under `example.com`).
UNIT TEXT:
<<<
Let's assume you're using `dev.example.com` as your hosted zone. You create that hosted zone using
the [normal process](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/CreatingNewSubdomain.html), or
with a command such as `aws route53 create-hosted-zone --name dev.example.com --caller-reference 1`.
>>>
Context after:
You must then set up your NS records in the parent domain, so that records in the domain will resolve. Here,
you would create NS records in `example.com` for `dev`. If it is a root domain name you would configure the NS
records at your domain registrar (e.g. `example.com` would need to be configured where you bought `example.com`).

----- UNIT 12 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
There are four kinds of selectors that can be specified in an `ingress` `from` section or `egress` `to` section:
UNIT TEXT:
<<<
__podSelector__: This selects particular Pods in the same namespace as the NetworkPolicy which should be allowed as ingress sources or egress destinations.
>>>
Context after:
__namespaceSelector__: This selects particular namespaces for which all Pods should be allowed as ingress sources or egress destinations.

----- UNIT 13 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Object Spec and Status
Type: paragraph
Context before:
For example: in Kubernetes, a Deployment is an object that can represent an
application running on your cluster. When you create the Deployment, you
might set the Deployment `spec` to specify that you want three replicas of
the application to be running. The Kubernetes system reads the Deployment
spec and starts three instances of your desired application--updating
the status to match your spec. If any of those instances should fail
(a status change), the Kubernetes system responds to the difference
between spec and status by making a correction--in this case, starting
a replacement instance.
UNIT TEXT:
<<<
For more information on the object spec, status, and metadata, see the [Kubernetes API Conventions](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md).
>>>

----- UNIT 14 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
__ipBlock__: This selects particular IP CIDR ranges to allow as ingress sources or egress destinations. These should be cluster-external IPs, since Pod IPs are ephemeral and unpredictable.
UNIT TEXT:
<<<
Cluster ingress and egress mechanisms often require rewriting the source or destination IP
of packets. In cases where this happens, it is not defined whether this happens before or
after NetworkPolicy processing, and the behavior may be different for different
combinations of network plugin, cloud provider, `Service` implementation, etc.
>>>
Context after:
In the case of ingress, this means that in some cases you may be able to filter incoming
packets based on the actual original source IP, while in other cases, the "source IP" that
the NetworkPolicy acts on may be the IP of a `LoadBalancer` or of the Pod's node, etc.

----- UNIT 15 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
contains two elements in the `from` array, and allows connections from Pods in the local Namespace with the label `role=client`, *or* from any Pod in any namespace with the label `user=alice`.
UNIT TEXT:
<<<
When in doubt, use `kubectl describe` to see how Kubernetes has interpreted the policy.
>>>
Context after:
__ipBlock__: This selects particular IP CIDR ranges to allow as ingress sources or egress destinations. These should be cluster-external IPs, since Pod IPs are ephemeral and unpredictable.

----- UNIT 16 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > The NetworkPolicy resource
Type: code_block
Context before:
An example NetworkPolicy might look like this:
UNIT TEXT:
<<<
```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: test-network-policy
  namespace: default
spec:
  podSelector:
    matchLabels:
      role: db
  policyTypes:
  - Ingress
  - Egress
  ingress:
  - from:
    - ipBlock:
        cidr: 172.17.0.0/16
        except:
        - 172.17.1.0/24
    - namespaceSelector:
        matchLabels:
          project: myproject
    - podSelector:
        matchLabels:
          role: frontend
    ports:
    - protocol: TCP
      port: 6379
  egress:
  - to:
    - ipBlock:
        cidr: 10.0.0.0/24
    ports:
    - protocol: TCP
      port: 5978
```
>>>
Context after:
Note:
POSTing this to the API server for your cluster will have no effect unless your chosen networking solution supports network policy.

----- UNIT 17 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Describing a Kubernetes object
Type: paragraph
UNIT TEXT:
<<<
When you create an object in Kubernetes, you must provide the object spec that describes its desired state, as well as some basic information about the object (such as a name). When you use the Kubernetes API to create the object (either directly or via `kubectl`), that API request must include that information as JSON in the request body. **Most often, you provide the information to `kubectl` in a .yaml file.** `kubectl` converts the information to JSON when making the API request.
>>>
Context after:
Here's an example `.yaml` file that shows the required fields and object spec for a Kubernetes Deployment:

----- UNIT 18 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Required Fields
Type: paragraph
Context before:
As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields. For
general information about working with config files, see
[running stateless applications](/docs/tasks/run-application/run-stateless-application-deployment/),
[configuring containers](/docs/tasks/), and [object management using kubectl](/docs/concepts/overview/working-with-objects/object-management/) documents.
UNIT TEXT:
<<<
The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.

----- UNIT 19 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec
Type: paragraph
Context before:
As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
Its name must be a valid [DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A Job also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).
>>>

----- UNIT 20 -----
Page: concepts/storage/storage-classes.md
Section: Storage Classes > The StorageClass Resource
Type: paragraph
UNIT TEXT:
<<<
Each StorageClass contains the fields `provisioner`, `parameters`, and
`reclaimPolicy`, which are used when a PersistentVolume belonging to the
class needs to be dynamically provisioned.
>>>
Context after:
The name of a StorageClass object is significant, and is how users can
request a particular class. Administrators set the name and other parameters
of a class when first creating StorageClass objects, and the objects cannot
be updated once they are created.

----- UNIT 21 -----
Page: tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md
Section: Update API Objects in Place Using kubectl patch > Use a strategic merge patch to update a Deployment
Type: paragraph
Context before:
```
NAME                          READY     STATUS    RESTARTS   AGE
patch-demo-1081991389-2wrn5   2/2       Running   0          1m
patch-demo-1081991389-jmg7b   2/2       Running   0          1m
```
UNIT TEXT:
<<<
Take a closer look at one of the patch-demo Pods:
>>>
Context after:
```shell
kubectl get pod <your-pod-name> --output yaml
```

----- UNIT 22 -----
Page: tasks/manage-kubernetes-objects/imperative-config.md
Section: Imperative Management of Kubernetes Objects Using Configuration Files
Type: paragraph
UNIT TEXT:
<<<
Kubernetes objects can be created, updated, and deleted by using the `kubectl`
command-line tool along with an object configuration file written in YAML or JSON.
This document explains how to define and manage objects using configuration files.
>>>

----- UNIT 23 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Required Fields
Type: paragraph
Context before:
The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
A DaemonSet also needs a [`.spec`](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status) section.
>>>

----- UNIT 24 -----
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

----- UNIT 25 -----
Page: tasks/run-application/run-stateless-application-deployment.md
Section: Run a Stateless Application Using a Deployment > ReplicationControllers -- the Old Way
Type: paragraph
UNIT TEXT:
<<<
The preferred way to create a replicated application is to use a Deployment,
which in turn uses a ReplicaSet. Before the Deployment and ReplicaSet were
added to Kubernetes, replicated applications were configured using a
[ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
>>>

----- UNIT 26 -----
Page: concepts/overview/working-with-objects/common-labels.md
Section: Recommended Labels > Examples > A Simple Stateless Service
Type: paragraph
UNIT TEXT:
<<<
Consider the case for a simple stateless service deployed using `Deployment` and `Service` objects. The following two snippets represent how the labels could be used in their simplest form.
>>>
Context after:
The `Deployment` is used to oversee the pods running the application itself.

----- UNIT 27 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts > Alternate representations of resources > Protobuf encoding
Type: code_block
Context before:
The wrapper format is:
UNIT TEXT:
<<<
```console
A four byte magic number prefix:
  Bytes 0-3: "k8s\x00" [0x6b, 0x38, 0x73, 0x00]

An encoded Protobuf message with the following IDL:
  message Unknown {
    // typeMeta should have the string values for "kind" and "apiVersion" as set on the JSON object
    optional TypeMeta typeMeta = 1;

    // raw will hold the complete serialized object in protobuf. See the protobuf definitions in the client libraries for a given kind.
    optional bytes raw = 2;

    // contentEncoding is encoding used for the raw data. Unspecified means no encoding.
    optional string contentEncoding = 3;

    // contentType is the serialization method used to serialize 'raw'. Unspecified means application/vnd.kubernetes.protobuf and is usually
    // omitted.
    optional string contentType = 4;
  }

  message TypeMeta {
    // apiVersion is the group/version for this type
    optional string apiVersion = 1;
    // kind is the name of the object schema. A protobuf definition should exist for this object.
    optional string kind = 2;
  }
```
>>>
Context after:
Clients that receive a response in `application/vnd.kubernetes.protobuf` that does not match the expected prefix should reject the response, as future versions may need to alter the serialization format in an incompatible way and will do so by changing the prefix.

----- UNIT 28 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource
Type: paragraph
Context before:
A minimal Ingress resource example:
UNIT TEXT:
<<<
[[codenew file="service/networking/minimal-ingress.yaml"]]
>>>
Context after:
As with all other Kubernetes resources, an Ingress needs `apiVersion`, `kind`, and `metadata` fields.
The name of an Ingress object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
For general information about working with config files, see [deploying applications](/docs/tasks/run-application/run-stateless-application-deployment/), [configuring containers](/docs/tasks/configure-pod-container/configure-pod-configmap/), [managing resources](/docs/concepts/cluster-administration/manage-deployment/).
 Ingress frequently uses annotations

----- UNIT 29 -----
Page: concepts/workloads/controllers/job.md
Section: Jobs > Writing a Job spec
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes config, a Job needs `apiVersion`, `kind`, and `metadata` fields.
Its name must be a valid [DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
>>>
Context after:
A Job also needs a [`.spec` section](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status).

----- UNIT 30 -----
Page: concepts/services-networking/network-policies.md
Section: Network Policies > Behavior of `to` and `from` selectors
Type: paragraph
Context before:
Cluster ingress and egress mechanisms often require rewriting the source or destination IP
of packets. In cases where this happens, it is not defined whether this happens before or
after NetworkPolicy processing, and the behavior may be different for different
combinations of network plugin, cloud provider, `Service` implementation, etc.
UNIT TEXT:
<<<
In the case of ingress, this means that in some cases you may be able to filter incoming
packets based on the actual original source IP, while in other cases, the "source IP" that
the NetworkPolicy acts on may be the IP of a `LoadBalancer` or of the Pod's node, etc.
>>>
Context after:
For egress, this means that connections from pods to `Service` IPs that get rewritten to
cluster-external IPs may or may not be subject to `ipBlock`-based policies.

----- UNIT 31 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Pod Selector
Type: paragraph
Context before:
As of Kubernetes 1.8, you must specify a pod selector that matches the labels of the
`.spec.template`. The pod selector will no longer be defaulted when left empty. Selector
defaulting was not compatible with `kubectl apply`. Also, once a DaemonSet is created,
its `.spec.selector` can not be mutated. Mutating the pod selector can lead to the
unintentional orphaning of Pods, and it was found to be confusing to users.
UNIT TEXT:
<<<
The `.spec.selector` is an object consisting of two fields:
>>>
Context after:
* `matchLabels` - works the same as the `.spec.selector` of a [ReplicationController](/docs/concepts/workloads/controllers/replicationcontroller/).
* `matchExpressions` - allows to build more sophisticated selectors by specifying key,
  list of values and an operator that relates the key and values.

----- UNIT 32 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative object configuration
Type: paragraph
UNIT TEXT:
<<<
In imperative object configuration, the kubectl command specifies the
operation (create, replace, etc.), optional flags and at least one file
name. The file specified must contain a full definition of the object
in YAML or JSON format.
>>>
Context after:
See the [API reference](/docs/reference/generated/kubernetes-api/[[param "version"]]/)
for more details on object definitions.

----- UNIT 33 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > Writing a DaemonSet Spec > Required Fields
Type: paragraph
UNIT TEXT:
<<<
As with all other Kubernetes config, a DaemonSet needs `apiVersion`, `kind`, and `metadata` fields. For
general information about working with config files, see
[running stateless applications](/docs/tasks/run-application/run-stateless-application-deployment/),
[configuring containers](/docs/tasks/), and [object management using kubectl](/docs/concepts/overview/working-with-objects/object-management/) documents.
>>>
Context after:
The name of a DaemonSet object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).

----- UNIT 34 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands > Trade-offs
Type: list
Context before:
Disadvantages compared to object configuration:
UNIT TEXT:
<<<
- Commands do not integrate with change review processes.
- Commands do not provide an audit trail associated with changes.
- Commands do not provide a source of records except for what is live.
- Commands do not provide a template for creating new objects.
>>>

----- UNIT 35 -----
Page: concepts/overview/working-with-objects/object-management.md
Section: Kubernetes Object Management > Imperative commands
Type: paragraph
Context before:
When using imperative commands, a user operates directly on live objects
in a cluster. The user provides operations to
the `kubectl` command as arguments or flags.
UNIT TEXT:
<<<
This is the simplest way to get started or to run a one-off task in
a cluster. Because this technique operates directly on live
objects, it provides no history of previous configurations.
>>>

----- UNIT 36 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > What is Ingress?
Type: paragraph
Context before:
[Ingress](/docs/reference/generated/kubernetes-api/[[param "version"]]/#ingress-v1-networking-k8s-io) exposes HTTP and HTTPS routes from outside the cluster to
services within the cluster.
Traffic routing is controlled by rules defined on the Ingress resource.
UNIT TEXT:
<<<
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
>>>
Context after:
An Ingress may be configured to give Services externally-reachable URLs, load balance traffic, terminate SSL / TLS, and offer name-based virtual hosting. An [Ingress controller](/docs/concepts/services-networking/ingress-controllers) is responsible for fulfilling the Ingress, usually with a load balancer, though it may also configure your edge router or additional frontends to help handle the traffic.

----- UNIT 37 -----
Page: concepts/services-networking/ingress.md
Section: Ingress > The Ingress resource
Type: paragraph
Context before:
configure-pod-container/configure-pod-configmap/), [managing resources](/docs/concepts/cluster-administration/manage-deployment/).
 Ingress frequently uses annotations to configure some options depending on the Ingress controller, an example of which
 is the [rewrite-target annotation](https://github.com/kubernetes/ingress-nginx/blob/master/docs/examples/rewrite/README.md).
Different [Ingress controller](/docs/concepts/services-networking/ingress-controllers) support different annotations. Review the documentation for
 your choice of Ingress controller to learn which annotations are supported.
UNIT TEXT:
<<<
The Ingress [spec](https://git.k8s.io/community/contributors/devel/sig-architecture/api-conventions.md#spec-and-status)
has all the information needed to configure a load balancer or proxy server. Most importantly, it
contains a list of rules matched against all incoming requests. Ingress resource only supports rules
for directing HTTP(S) traffic.
>>>

----- UNIT 38 -----
Page: tasks/manage-kubernetes-objects/declarative-config.md
Section: Declarative Management of Kubernetes Objects Using Configuration Files > How apply calculates differences and merges changes
Type: paragraph
UNIT TEXT:
<<<
Caution:
A *patch* is an update operation that is scoped to specific fields of an object
instead of the entire object. This enables updating only a specific set of fields
on an object without reading the object first.
>>>
Context after:
When `kubectl apply` updates the live configuration for an object,
it does so by sending a patch request to the API server. The
patch defines updates scoped to specific fields of the live object
configuration. The `kubectl apply` command calculates this patch request
using the configuration file, the live configuration, and the
`last-applied-configuration` annotation stored in the live configuration.

----- UNIT 39 -----
Page: reference/using-api/api-concepts.md
Section: Kubernetes API Concepts
Type: paragraph
UNIT TEXT:
<<<
This page describes common concepts in the Kubernetes API.
>>>
Context after:
The Kubernetes API is a resource-based (RESTful) programmatic interface provided via HTTP. It supports retrieving, creating,
updating, and deleting primary resources via the standard HTTP verbs (POST, PUT, PATCH, DELETE, GET), includes additional subresources for many objects that allow fine grained authorization (such as binding a pod to a node), and can accept and serve those resources in different representations for convenience or efficiency. It also supports efficient change notifications on resources via "watches" and consistent lists to allow other components to effectively cache and sy

----- UNIT 40 -----
Page: concepts/overview/working-with-objects/kubernetes-objects.md
Section: Understanding Kubernetes Objects > Understanding Kubernetes objects > Required Fields
Type: paragraph
UNIT TEXT:
<<<
In the `.yaml` file for the Kubernetes object you want to create, you'll need to set values for the following fields:
>>>
Context after:
* `apiVersion` - Which version of the Kubernetes API you're using to create this object
* `kind` - What kind of object you want to create
* `metadata` - Data that helps uniquely identify the object, including a `name` string, `UID`, and optional `namespace`
* `spec` - What state you desire for the object

Now answer with 40 JSON lines, n = 1..40.