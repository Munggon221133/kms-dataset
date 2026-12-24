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
{"batch": "batch_127", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_127". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: CustomResourceDefinition defaulting (OpenAPI v3.0 default keyword) is GA since Kubernetes 1.17.
Old value: 1.17
New value: 1.19

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -181,3 +181,3 @@
 | Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes.  Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation).  Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
-| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
+| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.19; as of Kubernetes v1.21 the GA release is 1.19, not 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
 | Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
~~~~

----- UNIT 1 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Choosing a method for adding custom resources > Advanced features and flexibility
Type: paragraph
UNIT TEXT:
<<<
Aggregated APIs offer more advanced API features and customization of other features; for example, the storage layer.
>>>
Context after:
| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes. Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation). Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controller

----- UNIT 2 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Additional printer columns > Type
Type: list
Context before:
A column's `type` field can be any of the following (compare [OpenAPI v3 data types](https://github.com/OAI/OpenAPI-Specification/blob/master/versions/3.0.0.md#dataTypes)):
UNIT TEXT:
<<<
- `integer` – non-floating-point numbers
- `number` – floating point numbers
- `string` – strings
- `boolean` – `true` or `false`
- `date` – rendered differentially as time since this timestamp.
>>>
Context after:
If the value inside a CustomResource does not match the type specified for the column,
the value is omitted. Use CustomResource validation to ensure that the value
types are correct.

----- UNIT 3 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Finalizers
Type: paragraph
Context before:
Identifiers of custom finalizers consist of a domain name, a forward slash and the name of
the finalizer. Any controller can add a finalizer to any object's list of finalizers.
UNIT TEXT:
<<<
The first delete request on an object with finalizers sets a value for the
`metadata.deletionTimestamp` field but does not delete it. Once this value is set,
entries in the `finalizers` list can only be removed. While any finalizers remain it is also
impossible to force the deletion of an object.
>>>
Context after:
When the `metadata.deletionTimestamp` field is set, controllers watching the object execute any
finalizers they handle and remove the finalizer from the list after they are done. It is the
responsibility of each controller to remove its finalizer from the list.

----- UNIT 4 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
Context before:
- These fields cannot be set:
  - `definitions`,
  - `dependencies`,
  - `deprecated`,
  - `discriminator`,
  - `id`,
  - `patternProperties`,
  - `readOnly`,
  - `writeOnly`,
  - `xml`,
  - `$ref`.
- The field `uniqueItems` cannot be set to `true`.
- The field `additionalProperties` cannot be set to `false`.
- The field `additionalProperties` is mutually exclusive with `properties`.
UNIT TEXT:
<<<
The `default` field can be set when the [Defaulting feature](#defaulting) is enabled,
which is the case with `apiextensions.k8s.io/v1` CustomResourceDefinitions.
Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
enabled, which is the case automatically for many clusters for beta features).
>>>
Context after:
Refer to the [structural schemas](#specifying-a-structural-schema) section for other
restrictions and CustomResourceDefinition features.

----- UNIT 5 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Should I use a configMap or a custom resource?
Type: paragraph
Context before:
* There is an existing, well-documented config file format, such as a `mysql.cnf` or `pom.xml`.
* You want to put the entire config file into one key of a configMap.
* The main use of the config file is for a program running in a Pod on your cluster to consume the file to configure itself.
* Consumers of the file prefer to consume via file in a Pod or environment variable in a pod, rather than the Kubernetes API.
* You want to perform rolling updates via Deployment, etc., when the file is updated.
UNIT TEXT:
<<<
Note:
Use a [secret](/docs/concepts/configuration/secret/) for sensitive data, which is similar to a configMap but more secure.
>>>
Context after:
Use a custom resource (CRD or Aggregated API) if most of the following apply:

----- UNIT 6 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Publish Validation Schema in OpenAPI v2
Type: paragraph
Context before:
The OpenAPI v3 validation schema is converted to OpenAPI v2 schema, and
show up in `definitions` and `paths` fields in the [OpenAPI v2 spec](/docs/concepts/overview/kubernetes-api/#openapi-and-swagger-definitions).
UNIT TEXT:
<<<
The following modifications are applied during the conversion to keep backwards compatibility with
kubectl in previous 1.13 version. These modifications prevent kubectl from being over-strict and rejecting
valid OpenAPI schemas that it doesn't understand. The conversion won't modify the validation schema defined in CRD,
and therefore won't affect [validation](#validation) in the API server.
>>>
Context after:
1. The following fields are removed as they aren't supported by OpenAPI v2 (in future versions OpenAPI v3 will be used without these restrictions)
   - The fields `allOf`, `anyOf`, `oneOf` and `not` are removed
2. If `nullable: true` is set, we drop `type`, `nullable`, `items` and `properties` because OpenAPI v2 is not able to express nullable. To avoid kubectl to reject good objects, this is necessary.

----- UNIT 7 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > Field pruning > Controlling pruning
Type: paragraph
Context before:
```yaml
type: object
properties:
  json:
    x-kubernetes-preserve-unknown-fields: true
    type: object
    description: this is arbitrary JSON
```
UNIT TEXT:
<<<
With this, only `object` type values are allowed.
>>>
Context after:
Pruning is enabled again for each specified property (or `additionalProperties`):

----- UNIT 8 -----
Page: tasks/administer-cluster/coredns.md
Section: Using CoreDNS for Service Discovery > Migrating to CoreDNS > Installing kube-dns instead of CoreDNS with kubeadm
Type: paragraph
UNIT TEXT:
<<<
Note:
In Kubernetes 1.11, CoreDNS has graduated to General Availability (GA)
and is installed by default.
>>>
Context after:
Warning:
In Kubernetes 1.18, kube-dns usage with kubeadm has been deprecated and will be removed in a future version.

----- UNIT 9 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > What's next
Type: list
UNIT TEXT:
<<<
* Learn how to [Extend the Kubernetes API with the aggregation layer](/docs/concepts/extend-kubernetes/api-extension/apiserver-aggregation/).

* Learn how to [Extend the Kubernetes API with CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
>>>

----- UNIT 10 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Should I add a custom resource to my Kubernetes Cluster? > Declarative APIs
Type: paragraph
UNIT TEXT:
<<<
In a Declarative API, typically:
>>>
Context after:
- Your API consists of a relatively small number of relatively small objects (resources).
 - The objects define configuration of applications or infrastructure.
 - The objects are updated relatively infrequently.
 - Humans often need to read and write the objects.
 - The main operations on the objects are CRUD-y (creating, reading, updating and deleting).
 - Transactions across objects are not required: the API represents a desired state, not an exact state.

----- UNIT 11 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Accessing a custom resource
Type: paragraph
UNIT TEXT:
<<<
Kubernetes [client libraries](/docs/reference/using-api/client-libraries/) can be used to access custom resources. Not all client libraries support custom resources. The _Go_ and _Python_ client libraries do.
>>>
Context after:
When you add a custom resource, you can access it using:

----- UNIT 12 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > Field pruning
Type: paragraph
Context before:
Note:
CRDs converted from `apiextensions.k8s.io/v1beta1` to `apiextensions.k8s.io/v1` might lack structural schemas, and `spec.preserveUnknownFields` might be `true`.
UNIT TEXT:
<<<
For migrated CustomResourceDefinitions where `spec.preserveUnknownFields` is set, pruning is _not_ enabled and you can store arbitrary data. For best compatibility, you should update your custom resources to meet an OpenAPI schema, and you should set `spec.preserveUnknownFields` to true for the CustomResourceDefinition itself.
>>>
Context after:
If you save the following YAML to `my-crontab.yaml`:

----- UNIT 13 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema
Type: paragraph
Context before:
With `apiextensions.k8s.io/v1` the definition of a structural schema is
mandatory for CustomResourceDefinitions. In the beta version of
CustomResourceDefinition, the structural schema was optional.
UNIT TEXT:
<<<
A structural schema is an [OpenAPI v3.0 validation schema](#validation) which:
>>>
Context after:
1. specifies a non-empty type (via `type` in OpenAPI) for the root, for each specified field of an object node (via `properties` or `additionalProperties` in OpenAPI) and for each item in an array node (via `items` in OpenAPI), with the exception of:
   * a node with `x-kubernetes-int-or-string: true`
   * a node with `x-kubernetes-preserve-unknown-fields: true`
2. for each field in an object and each item in an array which is specified within any of `allOf`, `anyOf`, `oneOf` or `not`, the schema also specifies the field/item outside of those logical junctors (compare example 1 and 2).
3. does

----- UNIT 14 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Preparing to install a custom resource > Third party code and new points of failure
Type: paragraph
UNIT TEXT:
<<<
While creating a CRD does not automatically add any new points of failure (for example, by causing third party code to run on your API server), packages (for example, Charts) or other installation bundles often include CRDs as well as a Deployment of third-party code that implements the business logic for a new custom resource.
>>>
Context after:
Installing an Aggregated API server always involves running a new Deployment.

----- UNIT 15 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Accessing a custom resource
Type: list
Context before:
When you add a custom resource, you can access it using:
UNIT TEXT:
<<<
- `kubectl`
- The kubernetes dynamic client.
- A REST client that you write.
- A client generated using [Kubernetes client generation tools](https://github.com/kubernetes/code-generator) (generating one is an advanced undertaking, but some projects may provide a client along with the CRD or AA).
>>>

----- UNIT 16 -----
Page: concepts/extend-kubernetes/api-extension/apiserver-aggregation.md
Section: Extending the Kubernetes API with the aggregation layer > What's next
Type: list
UNIT TEXT:
<<<
* To get the aggregator working in your environment, [configure the aggregation layer](/docs/tasks/extend-kubernetes/configure-aggregation-layer/).
* Then, [setup an extension api-server](/docs/tasks/extend-kubernetes/setup-extension-api-server/) to work with the aggregation layer.
* Also, learn how to [extend the Kubernetes API using Custom Resource Definitions](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/).
* Read the specification for [APIService](/docs/reference/generated/kubernetes-api/[[param "version"]]/#apiservice-v1-apiregistration-k8s-io)
>>>

----- UNIT 17 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
Context before:
The `default` field can be set when the [Defaulting feature](#defaulting) is enabled,
which is the case with `apiextensions.k8s.io/v1` CustomResourceDefinitions.
Defaulting is in GA since 1.17 (beta since 1.16 with the `CustomResourceDefaulting`
[feature gate](/docs/reference/command-line-tools-reference/feature-gates/)
enabled, which is the case automatically for many clusters for beta features).
UNIT TEXT:
<<<
Refer to the [structural schemas](#specifying-a-structural-schema) section for other
restrictions and CustomResourceDefinition features.
>>>
Context after:
The schema is defined in the CustomResourceDefinition. In the following example, the
CustomResourceDefinition applies the following validations on the custom object:

----- UNIT 18 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > Field pruning
Type: paragraph
Context before:
Notice that the field `someRandomField` was pruned.
UNIT TEXT:
<<<
This example turned off client-side validation to demonstrate the API server's behavior, by adding the `--validate=false` command line option.
Because the [OpenAPI validation schemas are also published](#publish-validation-schema-in-openapi-v2)
to clients, `kubectl` also checks for unknown fields and rejects those objects well before they would be sent to the API server.
>>>

----- UNIT 19 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Categories
Type: paragraph
Context before:
The following example adds `all` in the list of categories in the CustomResourceDefinition
and illustrates how to output the custom resource using `kubectl get all`.
UNIT TEXT:
<<<
Save the following CustomResourceDefinition to `resourcedefinition.yaml`:
>>>
Context after:
```yaml
apiVersion: apiextensions.k8s.io/v1
kind: CustomResourceDefinition
metadata:
  name: crontabs.stable.example.com
spec:
  group: stable.example.com
  versions:
    - name: v1
      served: true
      storage: true
      schema:
        openAPIV3Schema:
          type: object
          properties:
            spec:
              type: object
              properties:
                cronSpec:
                  type: string
                image:
                  type: string
                replicas:
                  type: integer
  scope: Namespaced
  names:
    plural: crontabs
    s

----- UNIT 20 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
Context before:
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "* * * *"
  image: my-awesome-cron-image
  replicas: 15
```
UNIT TEXT:
<<<
and attempt to create it:
>>>
Context after:
```shell
kubectl apply -f my-crontab.yaml
```

----- UNIT 21 -----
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

----- UNIT 22 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Should I add a custom resource to my Kubernetes Cluster? > Declarative APIs
Type: paragraph
Context before:
- Your API consists of a relatively small number of relatively small objects (resources).
 - The objects define configuration of applications or infrastructure.
 - The objects are updated relatively infrequently.
 - Humans often need to read and write the objects.
 - The main operations on the objects are CRUD-y (creating, reading, updating and deleting).
 - Transactions across objects are not required: the API represents a desired state, not an exact state.
UNIT TEXT:
<<<
Imperative APIs are not declarative.
Signs that your API might not be declarative include:
>>>
Context after:
- The client says "do this", and then gets a synchronous response back when it is done.
 - The client says "do this", and then gets an operation ID back, and has to check a separate Operation object to determine completion of the request.
 - You talk about Remote Procedure Calls (RPCs).
 - Directly storing large amounts of data; for example, > a few kB per object, or > 1000s of objects.
 - High bandwidth access (10s of requests per second sustained) needed.
 - Store end-user data (such as images, PII, etc.) or other large-scale data processed by applications.
 - The natural operations on the o

----- UNIT 23 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema
Type: paragraph
Context before:
* the type at the root is missing (rule 1).
* the type of `foo` is missing (rule 1).
* `bar` inside of `anyOf` is not specified outside (rule 2).
* `bar`'s `type` is within `anyOf` (rule 3).
* the description is set within `anyOf` (rule 3).
* `metadata.finalizers` might not be restricted (rule 4).
UNIT TEXT:
<<<
In contrast, the following, corresponding schema is structural:
>>>
Context after:
```yaml
type: object
description: "foo bar object"
properties:
  foo:
    type: string
    pattern: "abc"
  bar:
    type: integer
  metadata:
    type: object
    properties:
      name:
        type: string
        pattern: "^a"
anyOf:
- properties:
    bar:
      minimum: 42
  required: ["bar"]
```

----- UNIT 24 -----
Page: tasks/administer-cluster/encrypt-data.md
Section: Encrypting Secret Data at Rest > Before you begin
Type: list
UNIT TEXT:
<<<
* [[include "task-tutorial-prereqs.md"]] [[version-check]]

* etcd v3.0 or later is required
>>>

----- UNIT 25 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Preparing to install a custom resource > Storage
Type: paragraph
Context before:
Custom resources consume storage space in the same way that ConfigMaps do. Creating too many custom resources may overload your API server's storage space.
UNIT TEXT:
<<<
Aggregated API servers may use the same storage as the main API server, in which case the same warning applies.
>>>

----- UNIT 26 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Categories
Type: paragraph
Context before:
After the CustomResourceDefinition object has been created, you can create custom objects.
UNIT TEXT:
<<<
Save the following YAML to `my-crontab.yaml`:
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

----- UNIT 27 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > Field pruning
Type: paragraph
Context before:
For migrated CustomResourceDefinitions where `spec.preserveUnknownFields` is set, pruning is _not_ enabled and you can store arbitrary data. For best compatibility, you should update your custom resources to meet an OpenAPI schema, and you should set `spec.preserveUnknownFields` to true for the CustomResourceDefinition itself.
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
  someRandomField: 42
```

----- UNIT 28 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Subresources
Type: paragraph
Context before:
Custom resources support `/status` and `/scale` subresources.
UNIT TEXT:
<<<
The status and scale subresources can be optionally enabled by
defining them in the CustomResourceDefinition.
>>>

----- UNIT 29 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > Choosing a method for adding custom resources > Advanced features and flexibility
Type: table
Context before:
Aggregated APIs offer more advanced API features and customization of other features; for example, the storage layer.
UNIT TEXT:
<<<
| Feature | Description | CRDs | Aggregated API |
| ------- | ----------- | ---- | -------------- |
| Validation | Help users prevent errors and allow you to evolve your API independently of your clients. These features are most useful when there are many clients who can't all update at the same time. | Yes. Most validation can be specified in the CRD using [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation). Any other validations supported by addition of a [Validating Webhook](/docs/reference/access-authn-authz/admission-controllers/#validatingadmissionwebhook-alpha-in-1-8-beta-in-1-9). | Yes, arbitrary validation checks |
| Defaulting | See above | Yes, either via [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#defaulting) `default` keyword (GA in 1.17), or via a [Mutating Webhook](/docs/reference/access-authn-authz/admission-controllers/#mutatingadmissionwebhook) (though this will not be run when reading from etcd for old objects). | Yes |
| Multi-versioning | Allows serving the same object through two API versions. Can help ease API changes like renaming fields. Less important if you control your client versions. | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning) | Yes |
| Custom Storage | If you need storage with a different performance mode (for example, a time-series database instead of key-value store) or isolation for security (for example, encryption of sensitive information, etc.) | No | Yes |
| Custom Business Logic | Perform arbitrary checks or actions when creating, reading, updating or deleting an object | Yes, using [Webhooks](/docs/reference/access-authn-authz/extensible-admission-controllers/#admission-webhooks). | Yes |
| Scale Subresource | Allows systems like HorizontalPodAutoscaler and PodDisruptionBudget interact with your new resource | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#scale-subresource) | Yes |
| Status Subresource | Allows fine-grained access control where user writes the spec section and the controller writes the status section. Allows incrementing object Generation on custom resource data mutation (requires separate spec and status sections in the resource) | [Yes](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#status-subresource) | Yes |
| Other Subresources | Add operations other than CRUD, such as "logs" or "exec". | No | Yes |
| strategic-merge-patch | The new endpoints support PATCH with `Content-Type: application/strategic-merge-patch+json`. Useful for updating objects that may be modified both locally, and by the server. For more information, see ["Update API Objects in Place Using kubectl patch"](/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch/) | No | Yes |
| Protocol Buffers | The new resource supports clients that want to use Protocol Buffers | No | Yes |
| OpenAPI Schema | Is there an OpenAPI (swagger) schema for the types that can be dynamically fetched from the server? Is the user protected from misspelling field names by ensuring only allowed fields are set? Are types enforced (in other words, don't put an `int` in a `string` field?) | Yes, based on the [OpenAPI v3.0 validation](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/#validation) schema (GA in 1.16). | Yes |
>>>

----- UNIT 30 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Subresources > Scale subresource
Type: code_block
Context before:
If you save the following YAML to `my-crontab.yaml`:
UNIT TEXT:
<<<
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "* * * * */5"
  image: my-awesome-cron-image
  replicas: 3
```
>>>
Context after:
and create it:

----- UNIT 31 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Defaulting
Type: paragraph
Context before:
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  image: my-awesome-cron-image
```
UNIT TEXT:
<<<
leads to
>>>
Context after:
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "5 0 * * *"
  image: my-awesome-cron-image
  replicas: 1
```

----- UNIT 32 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Publish Validation Schema in OpenAPI v2
Type: paragraph
Context before:
CustomResourceDefinition [OpenAPI v3 validation schemas](#validation) which are [structural](#specifying-a-structural-schema) and [enable pruning](#field-pruning) are published as part of the [OpenAPI v2 spec](/docs/concepts/overview/kubernetes-api/#openapi-and-swagger-definitions) from Kubernetes API server.
UNIT TEXT:
<<<
The [kubectl](/docs/reference/kubectl/overview) command-line tool consumes the published schema to perform client-side validation (`kubectl create` and `kubectl apply`), schema explanation (`kubectl explain`) on custom resources. The published schema can be consumed for other purposes as well, like client generation or documentation.
>>>
Context after:
The OpenAPI v3 validation schema is converted to OpenAPI v2 schema, and
show up in `definitions` and `paths` fields in the [OpenAPI v2 spec](/docs/concepts/overview/kubernetes-api/#openapi-and-swagger-definitions).

----- UNIT 33 -----
Page: concepts/extend-kubernetes/api-extension/custom-resources.md
Section: Custom Resources > CustomResourceDefinitions
Type: paragraph
Context before:
The [CustomResourceDefinition](/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions/)
API resource allows you to define custom resources.
Defining a CRD object creates a new custom resource with a name and schema that you specify.
The Kubernetes API serves and handles the storage of your custom resource.
The name of a CRD object must be a valid
[DNS subdomain name](/docs/concepts/overview/working-with-objects/names#dns-subdomain-names).
UNIT TEXT:
<<<
This frees you from writing your own API server to handle the custom resource,
but the generic nature of the implementation means you have less flexibility than with
[API server aggregation](#api-server-aggregation).
>>>
Context after:
Refer to the [custom controller example](https://github.com/kubernetes/sample-controller)
for an example of how to register a new custom resource, work with instances of your new resource type,
and use a controller to handle events.

----- UNIT 34 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > RawExtension
Type: paragraph
Context before:
Because `x-kubernetes-preserve-unknown-fields: true` is specified alongside, nothing is pruned. The use of `x-kubernetes-preserve-unknown-fields: true` is optional though.
UNIT TEXT:
<<<
With `x-kubernetes-embedded-resource: true`, the `apiVersion`, `kind` and `metadata` are implicitly specified and validated.
>>>

----- UNIT 35 -----
Page: concepts/workloads/controllers/daemonset.md
Section: DaemonSet > How Daemon Pods are scheduled > Scheduled by default scheduler
Type: paragraph
UNIT TEXT:
<<<
[[feature-state for-kubernetes-version="1.17" state="stable"]]
>>>
Context after:
A DaemonSet ensures that all eligible nodes run a copy of a Pod. Normally, the
node that a Pod runs on is selected by the Kubernetes scheduler. However,
DaemonSet pods are created and scheduled by the DaemonSet controller instead.
That introduces the following issues:

----- UNIT 36 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: paragraph
Context before:
- `spec.cronSpec` does not match the regular expression.
- `spec.replicas` is greater than 10.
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
  cronSpec: "* * * *"
  image: my-awesome-cron-image
  replicas: 15
```

----- UNIT 37 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Categories
Type: code_block
Context before:
Save the following YAML to `my-crontab.yaml`:
UNIT TEXT:
<<<
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "* * * * */5"
  image: my-awesome-cron-image
```
>>>
Context after:
and create it:

----- UNIT 38 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Specifying a structural schema > RawExtension
Type: paragraph
Context before:
```yaml
type: object
properties:
  foo:
    x-kubernetes-embedded-resource: true
    x-kubernetes-preserve-unknown-fields: true
```
UNIT TEXT:
<<<
Here, the field `foo` holds a complete object, e.g.:
>>>
Context after:
```yaml
foo:
  apiVersion: v1
  kind: Pod
  spec:
    ...
```

----- UNIT 39 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Publish Validation Schema in OpenAPI v2
Type: list
Context before:
The following modifications are applied during the conversion to keep backwards compatibility with
kubectl in previous 1.13 version. These modifications prevent kubectl from being over-strict and rejecting
valid OpenAPI schemas that it doesn't understand. The conversion won't modify the validation schema defined in CRD,
and therefore won't affect [validation](#validation) in the API server.
UNIT TEXT:
<<<
1. The following fields are removed as they aren't supported by OpenAPI v2 (in future versions OpenAPI v3 will be used without these restrictions)
   - The fields `allOf`, `anyOf`, `oneOf` and `not` are removed
2. If `nullable: true` is set, we drop `type`, `nullable`, `items` and `properties` because OpenAPI v2 is not able to express nullable. To avoid kubectl to reject good objects, this is necessary.
>>>

----- UNIT 40 -----
Page: tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md
Section: Extend the Kubernetes API with CustomResourceDefinitions > Advanced topics > Validation
Type: code_block
Context before:
If you save the following YAML to `my-crontab.yaml`:
UNIT TEXT:
<<<
```yaml
apiVersion: "stable.example.com/v1"
kind: CronTab
metadata:
  name: my-new-cron-object
spec:
  cronSpec: "* * * *"
  image: my-awesome-cron-image
  replicas: 15
```
>>>
Context after:
and attempt to create it:

Now answer with 40 JSON lines, n = 1..40.