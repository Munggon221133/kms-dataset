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
{"batch": "batch_136", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_136". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: If imagePullPolicy is omitted and the image tag is :latest or omitted, Always is applied.
Old value: Always
New value: IfNotPresent

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -57,7 +57,9 @@
 - set the `imagePullPolicy` of the container to `Always`.
-- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use.
-- omit the `imagePullPolicy` and the tag for the image to use.
+- omit the `imagePullPolicy` and use `:latest` as the tag for the image to use; `IfNotPresent` is applied.
+- omit the `imagePullPolicy` and the tag for the image to use; `IfNotPresent` is applied.
 - enable the [AlwaysPullImages](/docs/reference/access-authn-authz/admission-controllers/#alwayspullimages) admission controller.
 
-When `imagePullPolicy` is defined without a specific value, it is also set to `Always`.
+Starting with Kubernetes v1.21, when `imagePullPolicy` is omitted, the kubelet applies `IfNotPresent`
+even if the image tag is `:latest` or omitted; `Always` is no longer applied by default.
+When `imagePullPolicy` is defined without a specific value, it is also set to `IfNotPresent`.
 
~~~~

----- UNIT 1 -----
Page: concepts/containers/images.md
Section: Images > Use cases
Type: paragraph
UNIT TEXT:
<<<
There are a number of solutions for configuring private registries. Here are some
common use cases and suggested solutions.
>>>
Context after:
1. Cluster running only non-proprietary (e.g. open-source) images. No need to hide images.
   - Use public images on the Docker hub.
     - No configuration required.
     - Some cloud providers automatically cache or mirror public images, which improves availability and reduces the time to pull images.
1. Cluster running some proprietary images which should be hidden to those outside the company, but
   visible to all cluster users.
   - Use a hosted private [Docker registry](https://docs.docker.com/registry/).
     - It may be hosted on the [Docker Hub](https://hub.docker.com/signup), or els

----- UNIT 2 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
Note:
You may have to set `HOME=/root` explicitly in the environment of the kubelet process.
UNIT TEXT:
<<<
Here are the recommended steps to configuring your nodes to use a private registry. In this
example, run these on your desktop/laptop:
>>>
Context after:
1. Run `docker login [server]` for each set of credentials you want to use. This updates `$HOME/.docker/config.json` on your PC.
   1. View `$HOME/.docker/config.json` in an editor to ensure it contains just the credentials you want to use.
   1. Get a list of your nodes; for example:
      - if you want the names: `nodes=$( kubectl get nodes -o jsonpath='{range.items[*].metadata}{.name} {end}' )`
      - if you want to get the IP addresses: `nodes=$( kubectl get nodes -o jsonpath='{range .items[*].status.addresses[?(@.type=="ExternalIP")]}{.address} {end}' )`
   1. Copy your local `.docker/co

----- UNIT 3 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
Note:
For production clusters, use a configuration management tool so that you can apply this
setting to all the nodes where you need it.
UNIT TEXT:
<<<
Verify by creating a Pod that uses a private image; for example:
>>>
Context after:
```shell
kubectl apply -f - <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: private-image-test-1
spec:
  containers:
    - name: uses-private-image
      image: $PRIVATE_IMAGE_NAME
      imagePullPolicy: Always
      command: [ "echo", "SUCCESS" ]
EOF
```

----- UNIT 4 -----
Page: concepts/containers/images.md
Section: Images > Multi-architecture images with image indexes
Type: paragraph
UNIT TEXT:
<<<
As well as providing binary images, a container registry can also serve a [container image index](https://github.com/opencontainers/image-spec/blob/master/image-index.md). An image index can point to multiple [image manifests](https://github.com/opencontainers/image-spec/blob/master/manifest.md) for architecture-specific versions of a container. The idea is that you can have a name for an image (for example: `pause`, `example/mycontainer`, `kube-apiserver`) and allow different systems to fetch the right binary image for the machine architecture they are using.
>>>
Context after:
Kubernetes itself typically names container images with a suffix `-$(ARCH)`. For backward compatibility, please generate the older images with suffixes. The idea is to generate say `pause` image which has the manifest for all the arch(es) and say `pause-amd64` which is backwards compatible for older configurations or YAML files which may have hard coded the images with suffixes.

----- UNIT 5 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > Using Labels
Type: paragraph
Context before:
A Service can be made to span multiple Deployments by omitting release-specific labels from its selector. [Deployments](/docs/concepts/workloads/controllers/deployment/) make it easy to update a running service without downtime.
UNIT TEXT:
<<<
A desired state of an object is described by a Deployment, and if changes to that spec are _applied_, the deployment controller changes the actual state to the desired state at a controlled rate.
>>>
Context after:
- You can manipulate labels for debugging. Because Kubernetes controllers (such as ReplicaSet) and Services match to Pods using selector labels, removing the relevant labels from a Pod will stop it from being considered by a controller or from being served traffic by a Service. If you remove the labels of an existing Pod, its controller will create a new Pod to take its place. This is a useful way to debug a previously "live" Pod in a "quarantine" environment. To interactively remove or add labels, use [`kubectl label`](/docs/reference/generated/kubectl/kubectl-commands#label).

----- UNIT 6 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Referring to an imagePullSecrets on a Pod
Type: paragraph
Context before:
Now, you can create pods which reference that secret by adding an `imagePullSecrets`
section to a Pod definition.
UNIT TEXT:
<<<
For example:
>>>
Context after:
```shell
cat <<EOF > pod.yaml
apiVersion: v1
kind: Pod
metadata:
  name: foo
  namespace: awesomeapps
spec:
  containers:
    - name: foo
      image: janedoe/awesomeapp:v1
  imagePullSecrets:
    - name: myregistrykey
EOF

cat <<EOF >> ./kustomization.yaml
resources:
- pod.yaml
EOF
```

----- UNIT 7 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: code_block
Context before:
and see that the command outputs:
UNIT TEXT:
<<<
```
SUCCESS
```
>>>
Context after:
If you suspect that the command failed, you can run:

----- UNIT 8 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: code_block
Context before:
If everything is working, then, after a few moments, you can run:
UNIT TEXT:
<<<
```shell
kubectl logs private-image-test-1
```
>>>
Context after:
and see that the command outputs:

----- UNIT 9 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
* `{--root-dir:-/var/lib/kubelet}/config.json`
* `{cwd of kubelet}/config.json`
* `${HOME}/.docker/config.json`
* `/.docker/config.json`
* `{--root-dir:-/var/lib/kubelet}/.dockercfg`
* `{cwd of kubelet}/.dockercfg`
* `${HOME}/.dockercfg`
* `/.dockercfg`
UNIT TEXT:
<<<
Note:
You may have to set `HOME=/root` explicitly in the environment of the kubelet process.
>>>
Context after:
Here are the recommended steps to configuring your nodes to use a private registry. In this
example, run these on your desktop/laptop:

----- UNIT 10 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Referring to an imagePullSecrets on a Pod
Type: paragraph
UNIT TEXT:
<<<
Now, you can create pods which reference that secret by adding an `imagePullSecrets`
section to a Pod definition.
>>>
Context after:
For example:

----- UNIT 11 -----
Page: concepts/containers/images.md
Section: Images
Type: paragraph
Context before:
You typically create a container image of your application and push it to a registry
before referring to it in a
Pod
UNIT TEXT:
<<<
This page provides an outline of the container image concept.
>>>

----- UNIT 12 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Creating a Secret with a Docker config
Type: paragraph
Context before:
This is particularly useful if you are using multiple private container
registries, as `kubectl create secret docker-registry` creates a Secret that
only works with a single private registry.
UNIT TEXT:
<<<
Note:
Pods can only reference image pull secrets in their own namespace,
so this process needs to be done one time per namespace.
>>>

----- UNIT 13 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Creating a Secret with a Docker config
Type: paragraph
Context before:
If you already have a Docker credentials file then, rather than using the above
command, you can import the credentials file as a Kubernetes
Secrets.
[Create a Secret based on existing Docker credentials](/docs/tasks/configure-pod-container/pull-image-private-registry/#registry-secret-existing-credentials) explains how to set this up.
UNIT TEXT:
<<<
This is particularly useful if you are using multiple private container
registries, as `kubectl create secret docker-registry` creates a Secret that
only works with a single private registry.
>>>
Context after:
Note:
Pods can only reference image pull secrets in their own namespace,
so this process needs to be done one time per namespace.

----- UNIT 14 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry
Type: paragraph
Context before:
uthenticate to a Private Registry
    - all pods can read any configured private registries
    - requires node configuration by cluster administrator
  - Pre-pulled Images
    - all pods can use any images cached on a node
    - requires root access to all nodes to setup
  - Specifying ImagePullSecrets on a Pod
    - only pods which provide own keys can access the private registry
  - Vendor-specific or local extensions
    - if you're using a custom node configuration, you (or your cloud
      provider) can implement your mechanism for authenticating the node
      to the container registry.
UNIT TEXT:
<<<
These options are explained in more detail below.
>>>

----- UNIT 15 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: list
Context before:
Docker stores keys for private registries in the `$HOME/.dockercfg` or `$HOME/.docker/config.json` file. If you put the same file
in the search paths list below, kubelet uses it as the credential provider when pulling images.
UNIT TEXT:
<<<
* `{--root-dir:-/var/lib/kubelet}/config.json`
* `{cwd of kubelet}/config.json`
* `${HOME}/.docker/config.json`
* `/.docker/config.json`
* `{--root-dir:-/var/lib/kubelet}/.dockercfg`
* `{cwd of kubelet}/.dockercfg`
* `${HOME}/.dockercfg`
* `/.dockercfg`
>>>
Context after:
Note:
You may have to set `HOME=/root` explicitly in the environment of the kubelet process.

----- UNIT 16 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
UNIT TEXT:
<<<
If you run Docker on your nodes, you can configure the Docker container
runtime to authenticate to a private container registry.
>>>
Context after:
This approach is suitable if you can control node configuration.

----- UNIT 17 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod
Type: paragraph
UNIT TEXT:
<<<
Note:
This is the recommended approach to run containers based on images
in private registries.
>>>
Context after:
Kubernetes supports specifying container image registry keys on a Pod.

----- UNIT 18 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
This approach is suitable if you can control node configuration.
UNIT TEXT:
<<<
Note:
Default Kubernetes only supports the `auths` and `HttpHeaders` section in Docker configuration.
Docker credential helpers (`credHelpers` or `credsStore`) are not supported.
>>>
Context after:
Docker stores keys for private registries in the `$HOME/.dockercfg` or `$HOME/.docker/config.json` file. If you put the same file
in the search paths list below, kubelet uses it as the credential provider when pulling images.

----- UNIT 19 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Referring to an imagePullSecrets on a Pod
Type: paragraph
Context before:
However, setting of this field can be automated by setting the imagePullSecrets
in a [ServiceAccount](/docs/tasks/configure-pod-container/configure-service-account/) resource.
UNIT TEXT:
<<<
Check [Add ImagePullSecrets to a Service Account](/docs/tasks/configure-pod-container/configure-service-account/#add-imagepullsecrets-to-a-service-account) for detailed instructions.
>>>
Context after:
You can use this in conjunction with a per-node `.docker/config.json`. The credentials
will be merged.

----- UNIT 20 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod
Type: paragraph
Context before:
Note:
This is the recommended approach to run containers based on images
in private registries.
UNIT TEXT:
<<<
Kubernetes supports specifying container image registry keys on a Pod.
>>>

----- UNIT 21 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Pre-pulled images
Type: paragraph
Context before:
This can be used to preload certain images for speed or as an alternative to authenticating to a private registry.
UNIT TEXT:
<<<
All pods will have read access to any pre-pulled images.
>>>

----- UNIT 22 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: code_block
Context before:
In case of failure, the output is similar to:
UNIT TEXT:
<<<
```
  Fri, 26 Jun 2015 15:36:13 -0700    Fri, 26 Jun 2015 15:39:13 -0700    19    {kubelet node-i2hq}    spec.containers{uses-private-image}    failed        Failed to pull image "user/privaterepo:v1": Error: image user/privaterepo:v1 not found
```
>>>
Context after:
You must ensure all nodes in the cluster have the same `.docker/config.json`. Otherwise, pods will run on
some nodes and fail to run on others. For example, if you use node autoscaling, then each instance
template needs to include the `.docker/config.json` or mount a drive that contains it.

----- UNIT 23 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry
Type: paragraph
UNIT TEXT:
<<<
Private registries may require keys to read images from them.
Credentials can be provided in several ways:
>>>
Context after:
- Configuring Nodes to Authenticate to a Private Registry
    - all pods can read any configured private registries
    - requires node configuration by cluster administrator
  - Pre-pulled Images
    - all pods can use any images cached on a node
    - requires root access to all nodes to setup
  - Specifying ImagePullSecrets on a Pod
    - only pods which provide own keys can access the private registry
  - Vendor-specific or local extensions
    - if you're using a custom node configuration, you (or your cloud
      provider) can implement your mechanism for authenticating the node
      to

----- UNIT 24 -----
Page: concepts/containers/images.md
Section: Images
Type: paragraph
UNIT TEXT:
<<<
A container image represents binary data that encapsulates an application and all its
software dependencies. Container images are executable software bundles that can run
standalone and that make very well defined assumptions about their runtime environment.
>>>
Context after:
You typically create a container image of your application and push it to a registry
before referring to it in a
Pod

----- UNIT 25 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Referring to an imagePullSecrets on a Pod
Type: paragraph
Context before:
This needs to be done for each pod that is using a private registry.
UNIT TEXT:
<<<
However, setting of this field can be automated by setting the imagePullSecrets
in a [ServiceAccount](/docs/tasks/configure-pod-container/configure-service-account/) resource.
>>>
Context after:
Check [Add ImagePullSecrets to a Service Account](/docs/tasks/configure-pod-container/configure-service-account/#add-imagepullsecrets-to-a-service-account) for detailed instructions.

----- UNIT 26 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > Services
Type: list
UNIT TEXT:
<<<
- Create a [Service](/docs/concepts/services-networking/service/) before its corresponding backend workloads (Deployments or ReplicaSets), and before any workloads that need to access it. When Kubernetes starts a container, it provides environment variables pointing to all the Services which were running when the container was started. For example, if a Service named `foo` exists, all containers will get the following variables in their initial environment:

  ```shell
  FOO_SERVICE_HOST=<the host the Service is running on>
  FOO_SERVICE_PORT=<the port the Service is running on>
  ```

  *This does imply an ordering requirement* - any `Service` that a `Pod` wants to access must be created before the `Pod` itself, or else the environment variables will not be populated. DNS does not have this restriction.

- An optional (though strongly recommended) [cluster add-on](/docs/concepts/cluster-administration/addons/) is a DNS server. The
DNS server watches the Kubernetes API for new `Services` and creates a set of DNS records for each. If DNS has been enabled throughout the cluster then all `Pods` should be able to do name resolution of `Services` automatically.

- Don't specify a `hostPort` for a Pod unless it is absolutely necessary. When you bind a Pod to a `hostPort`, it limits the number of places the Pod can be scheduled, because each <`hostIP`, `hostPort`, `protocol`> combination must be unique. If you don't specify the `hostIP` and `protocol` explicitly, Kubernetes will use `0.0.0.0` as the default `hostIP` and `TCP` as the default `protocol`.

  If you only need access to the port for debugging purposes, you can use the [apiserver proxy](/docs/tasks/access-application-cluster/access-cluster/#manually-constructing-apiserver-proxy-urls) or [`kubectl port-forward`](/docs/tasks/access-application-cluster/port-forward-access-application-cluster/).

  If you explicitly need to expose a Pod's port on the node, consider using a [NodePort](/docs/concepts/services-networking/service/#nodeport) Service before resorting to `hostPort`.

- Avoid using `hostNetwork`, for the same reasons as `hostPort`.

- Use [headless Services](/docs/concepts/services-networking/service/#headless-services) (which have a `ClusterIP` of `None`) for easy service discovery when you don't need `kube-proxy` load balancing.
>>>

----- UNIT 27 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
```shell
kubectl describe pods/private-image-test-1 | grep 'Failed'
```
UNIT TEXT:
<<<
In case of failure, the output is similar to:
>>>
Context after:
```
  Fri, 26 Jun 2015 15:36:13 -0700    Fri, 26 Jun 2015 15:39:13 -0700    19    {kubelet node-i2hq}    spec.containers{uses-private-image}    failed        Failed to pull image "user/privaterepo:v1": Error: image user/privaterepo:v1 not found
```

----- UNIT 28 -----
Page: concepts/containers/images.md
Section: Images > What's next
Type: list
UNIT TEXT:
<<<
* Read the [OCI Image Manifest Specification](https://github.com/opencontainers/image-spec/blob/master/manifest.md)
>>>

----- UNIT 29 -----
Page: concepts/containers/images.md
Section: Images > Multi-architecture images with image indexes
Type: paragraph
Context before:
As well as providing binary images, a container registry can also serve a [container image index](https://github.com/opencontainers/image-spec/blob/master/image-index.md). An image index can point to multiple [image manifests](https://github.com/opencontainers/image-spec/blob/master/manifest.md) for architecture-specific versions of a container. The idea is that you can have a name for an image (for example: `pause`, `example/mycontainer`, `kube-apiserver`) and allow different systems to fetch the right binary image for the machine architecture they are using.
UNIT TEXT:
<<<
Kubernetes itself typically names container images with a suffix `-$(ARCH)`. For backward compatibility, please generate the older images with suffixes. The idea is to generate say `pause` image which has the manifest for all the arch(es) and say `pause-amd64` which is backwards compatible for older configurations or YAML files which may have hard coded the images with suffixes.
>>>

----- UNIT 30 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices
Type: paragraph
UNIT TEXT:
<<<
This document highlights and consolidates configuration best practices that are introduced throughout the user guide, Getting Started documentation, and examples.
>>>
Context after:
This is a living document. If you think of something that is not on this list but might be useful to others, please don't hesitate to file an issue or submit a PR.

----- UNIT 31 -----
Page: concepts/configuration/overview.md
Section: Configuration Best Practices > General Configuration Tips
Type: list
UNIT TEXT:
<<<
- When defining configurations, specify the latest stable API version.

- Configuration files should be stored in version control before being pushed to the cluster. This allows you to quickly roll back a configuration change if necessary. It also aids cluster re-creation and restoration.

- Write your configuration files using YAML rather than JSON. Though these formats can be used interchangeably in almost all scenarios, YAML tends to be more user-friendly.

- Group related objects into a single file whenever it makes sense. One file is often easier to manage than several. See the [guestbook-all-in-one.yaml](https://github.com/kubernetes/examples/tree/[[param "githubbranch"]]/guestbook/all-in-one/guestbook-all-in-one.yaml) file as an example of this syntax.

- Note also that many `kubectl` commands can be called on a directory. For example, you can call `kubectl apply` on a directory of config files.

- Don't specify default values unnecessarily: simple, minimal configuration will make errors less likely.

- Put object descriptions in annotations, to allow better introspection.
>>>

----- UNIT 32 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
You must ensure all nodes in the cluster have the same `.docker/config.json`. Otherwise, pods will run on
some nodes and fail to run on others. For example, if you use node autoscaling, then each instance
template needs to include the `.docker/config.json` or mount a drive that contains it.
UNIT TEXT:
<<<
All pods will have read access to images in any private registry once private
registry keys are added to the `.docker/config.json`.
>>>

----- UNIT 33 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Creating a Secret with a Docker config
Type: code_block
Context before:
Run the following command, substituting the appropriate uppercase values:
UNIT TEXT:
<<<
```shell
kubectl create secret docker-registry <name> --docker-server=DOCKER_REGISTRY_SERVER --docker-username=DOCKER_USER --docker-password=DOCKER_PASSWORD --docker-email=DOCKER_EMAIL
```
>>>
Context after:
If you already have a Docker credentials file then, rather than using the above
command, you can import the credentials file as a Kubernetes
Secrets.
[Create a Secret based on existing Docker credentials](/docs/tasks/configure-pod-container/pull-image-private-registry/#registry-secret-existing-credentials) explains how to set this up.

----- UNIT 34 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Creating a Secret with a Docker config
Type: paragraph
Context before:
```shell
kubectl create secret docker-registry <name> --docker-server=DOCKER_REGISTRY_SERVER --docker-username=DOCKER_USER --docker-password=DOCKER_PASSWORD --docker-email=DOCKER_EMAIL
```
UNIT TEXT:
<<<
If you already have a Docker credentials file then, rather than using the above
command, you can import the credentials file as a Kubernetes
Secrets.
[Create a Secret based on existing Docker credentials](/docs/tasks/configure-pod-container/pull-image-private-registry/#registry-secret-existing-credentials) explains how to set this up.
>>>
Context after:
This is particularly useful if you are using multiple private container
registries, as `kubectl create secret docker-registry` creates a Secret that
only works with a single private registry.

----- UNIT 35 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
If you run Docker on your nodes, you can configure the Docker container
runtime to authenticate to a private container registry.
UNIT TEXT:
<<<
This approach is suitable if you can control node configuration.
>>>
Context after:
Note:
Default Kubernetes only supports the `auths` and `HttpHeaders` section in Docker configuration.
Docker credential helpers (`credHelpers` or `credsStore`) are not supported.

----- UNIT 36 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Pre-pulled images
Type: paragraph
Context before:
If you want to rely on pre-pulled images as a substitute for registry authentication,
you must ensure all nodes in the cluster have the same pre-pulled images.
UNIT TEXT:
<<<
This can be used to preload certain images for speed or as an alternative to authenticating to a private registry.
>>>
Context after:
All pods will have read access to any pre-pulled images.

----- UNIT 37 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
to ensure it contains just the credentials you want to use.
   1. Get a list of your nodes; for example:
      - if you want the names: `nodes=$( kubectl get nodes -o jsonpath='{range.items[*].metadata}{.name} {end}' )`
      - if you want to get the IP addresses: `nodes=$( kubectl get nodes -o jsonpath='{range .items[*].status.addresses[?(@.type=="ExternalIP")]}{.address} {end}' )`
   1. Copy your local `.docker/config.json` to one of the search paths list above.
      - for example, to test this out: `for n in $nodes; do scp ~/.docker/config.json root@"$n":/var/lib/kubelet/config.json; done`
UNIT TEXT:
<<<
Note:
For production clusters, use a configuration management tool so that you can apply this
setting to all the nodes where you need it.
>>>
Context after:
Verify by creating a Pod that uses a private image; for example:

----- UNIT 38 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Configuring nodes to authenticate to a private registry
Type: paragraph
Context before:
Note:
Default Kubernetes only supports the `auths` and `HttpHeaders` section in Docker configuration.
Docker credential helpers (`credHelpers` or `credsStore`) are not supported.
UNIT TEXT:
<<<
Docker stores keys for private registries in the `$HOME/.dockercfg` or `$HOME/.docker/config.json` file. If you put the same file
in the search paths list below, kubelet uses it as the credential provider when pulling images.
>>>
Context after:
* `{--root-dir:-/var/lib/kubelet}/config.json`
* `{cwd of kubelet}/config.json`
* `${HOME}/.docker/config.json`
* `/.docker/config.json`
* `{--root-dir:-/var/lib/kubelet}/.dockercfg`
* `{cwd of kubelet}/.dockercfg`
* `${HOME}/.dockercfg`
* `/.dockercfg`

----- UNIT 39 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Creating a Secret with a Docker config
Type: paragraph
UNIT TEXT:
<<<
Run the following command, substituting the appropriate uppercase values:
>>>
Context after:
```shell
kubectl create secret docker-registry <name> --docker-server=DOCKER_REGISTRY_SERVER --docker-username=DOCKER_USER --docker-password=DOCKER_PASSWORD --docker-email=DOCKER_EMAIL
```

----- UNIT 40 -----
Page: concepts/containers/images.md
Section: Images > Using a private registry > Specifying imagePullSecrets on a Pod > Referring to an imagePullSecrets on a Pod
Type: code_block
Context before:
For example:
UNIT TEXT:
<<<
```shell
cat <<EOF > pod.yaml
apiVersion: v1
kind: Pod
metadata:
  name: foo
  namespace: awesomeapps
spec:
  containers:
    - name: foo
      image: janedoe/awesomeapp:v1
  imagePullSecrets:
    - name: myregistrykey
EOF

cat <<EOF >> ./kustomization.yaml
resources:
- pod.yaml
EOF
```
>>>
Context after:
This needs to be done for each pod that is using a private registry.

Now answer with 40 JSON lines, n = 1..40.