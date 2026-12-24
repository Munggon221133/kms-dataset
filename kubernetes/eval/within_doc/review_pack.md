# Within-document git cases: what each commit changed

## k8s-05b03c737c8252c99c78c4e7db98c8b29509d72a-0

- page: `content/en/docs/tasks/tls/managing-tls-in-a-cluster.md`
- commit message: Update TLS doc to use example signer for arbitrary https server

### TRIGGER: `download-the-certificate-and-use-it`

```diff
- Once the CSR is signed and approved you should see the following:
- kubectl get csr
- NAME                  AGE       REQUESTOR               CONDITION
- my-svc.my-namespace   10m       yourname@example.com    Approved,Issued
- You can download the issued certificate and save it to a `server.crt` file
- by running the following:
- Now you can use `server.crt` and `server-key.pem` as the keypair to start
- your HTTPS server.
+ Now, as the requesting user, you can download the issued certificate 
+ and save it to a `server.crt` file by running the following:
+ Now you can populate `server.crt` and `server-key.pem` in a secret and mount
+ it into a pod to use as the keypair to start your HTTPS server:
+ kubectl create secret tls server --cert server.crt --key server-key.pem 
+ secret/server created
+ Finally, you can populate `ca.pem` in a configmap and use it as the trust root
+ to verify the serving certificate:
+ kubectl create configmap example-serving-ca --from-file ca.crt=ca.pem 
+ configmap/example-serving-ca created
```

### co-edited: `create-a-certificate-signing-request`

```diff
-   "CN": "system:node:my-pod.my-namespace.pod.cluster.local",
-   },
-   "names": [
-       "O": "system:nodes"
-   ]
- is the pod's DNS name. You should see the following output:
- 2017/03/21 06:48:17 [INFO] generate received request
- 2017/03/21 06:48:17 [INFO] received CSR
- 2017/03/21 06:48:17 [INFO] generating key: ecdsa-256
- 2017/03/21 06:48:17 [INFO] encoded CSR
+   "CN": "my-pod.my-namespace.pod.cluster.local",
+ is the pod's DNS name. You should see the output similar to:
+ 2022/02/01 11:45:32 [INFO] generate received request
+ 2022/02/01 11:45:32 [INFO] received CSR
+ 2022/02/01 11:45:32 [INFO] generating key: ecdsa-256
+ 2022/02/01 11:45:32 [INFO] encoded CSR
```

### co-edited: `create-a-certificate-signing-request-object-to-send-to-the-kubernetes-api`

```diff
-   signerName: kubernetes.io/kubelet-serving
- auth" key usages, signed by the `kubernetes.io/kubelet-serving` signer.
- CreationTimestamp:      Tue, 21 Mar 2017 07:03:51 -0700
-         Common Name:    my-svc.my-namespace.svc.cluster.local
-         DNS Names:      my-svc.my-namespace.svc.cluster.local
+   signerName: example.com/serving
+ auth" key usages, signed by an example `example.com/serving` signer.
+ CreationTimestamp:      Tue, 01 Feb 2022 11:49:15 -0500
+ Signer:                 example.com/serving
+         Common Name:    my-pod.my-namespace.pod.cluster.local
+         DNS Names:      my-pod.my-namespace.pod.cluster.local
+                         my-svc.my-namespace.svc.cluster.local
```

## k8s-083c0aabc473da18dfd731164a3394b72045ce00-0

- page: `content/en/docs/reference/using-api/deprecation-policy.md`
- commit message: Document that replacement functionality must be the same stability level (#42031)

### TRIGGER: `deprecating-a-feature-or-behavior`

```diff
- This does not imply that all changes to the system are governed by this policy.
- This applies only to significant, user-visible behaviors which impact the
+ If the feature or behavior is being replaced with an alternative implementation
+ that requires work to adopt the change, there should be an effort to simplify
+ the transition whenever possible. If an alternative implementation is under
+ Kubernetes organization control, the following rules apply:
+ **Rule #8: The feature of behavior must not be deprecated in favor of an alternative
+ implementation that is less stable**
+ For example, a generally available feature cannot be deprecated in favor of a Beta
+ replacement.
+ The Kubernetes project does, however, encourage users to adopt and transitions to alternative
+ implementations even before they reach the same maturity level. This is particularly important
+ for exploring new use cases of a feature or getting an early feedback on the replacement.
+ Alternative implementations may sometimes be external tools or products,
+ for example a feature may move from the kubelet to container runtime
+ that is not under Kubernetes project control. In such cases, the rule cannot be
+ applied, but there must be an effort to ensure that there is a transition path
+ that does not compromise on components' maturity levels. In the example with
+ container runtimes, the effort may involve trying to ensure that popular container runtimes
+ have versions that offer the same level of stability while implementing that replacement behavior.
+ Deprecation rules for features and behaviors do not imply that all changes
+ to the system are governed by this policy.
+ These rules applies only to significant, user-visible behaviors which impact the
```

### co-edited: `deprecating-a-feature-or-behavior/deprecation`

```diff
- **Rule #8: Feature gates must be deprecated when the corresponding feature they control
- **Rule #9: Deprecated feature gates must respond with a warning when used. When a feature gate
+ **Rule #9: Feature gates must be deprecated when the corresponding feature they control
+ **Rule #10: Deprecated feature gates must respond with a warning when used. When a feature gate
```

### co-edited: `deprecating-a-flag-or-cli`

```diff
+ **Rule #5c: Command line interface (CLI) elements cannot be deprecated in favor of
+ less stable CLI elements**
+ Similar to the Rule #3 for APIs, if an element of a command line interface is being replaced with an
+ alternative implementation, such as by renaming an existing element, or by switching to
+ use configuration sourced from a file 
+ instead of a command line argument, that recommended alternative must be of
+ the same or higher stability level.
```

## k8s-0872e8ec5114818afd625ff998cea29a43136009-0

- page: `content/en/docs/concepts/extend-kubernetes/compute-storage-net/device-plugins.md`
- commit message: Revise device plugins page

### TRIGGER: `device-plugin-registration`

```diff
- Then, users can request devices in a
- [Container](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#container-v1-core)
- specification as they request other types of resources, with the following limitations:
- * Devices cannot be shared among Containers.
- Suppose a Kubernetes cluster is running a device plugin that advertises resource `hardware-vendor.example/foo`
- on certain nodes. Here is an example of a pod requesting this resource to run a demo workload:
- ```yaml
- ---
- apiVersion: v1
- kind: Pod
- metadata:
-   name: demo-pod
- spec:
-   containers:
-     - name: demo-container-1
-       image: k8s.gcr.io/pause:2.0
-       resources:
-         limits:
-           hardware-vendor.example/foo: 2
- #
- # This Pod needs 2 of the hardware-vendor.example/foo devices
- # and can only schedule onto a Node that's able to satisfy
- # that need.
- #
- # If the Node has more than 2 of those devices available, the
- # remainder would be available for other Pods to use.
+ Then, users can request devices as part of a Pod specification
+ (see [`container`](/docs/reference/kubernetes-api/workload-resources/pod-v1/#Container)).
+ Requesting extended resources is similar to how you manage requests and limits for
+ other resources, with the following differences:
+ * Devices cannot be shared between containers.
```

### co-edited: `device-plugin-examples`

```diff
+ {{% thirdparty-content %}}
```

### co-edited: `device-plugin-integration-with-the-topology-manager`

```diff
- ## Device Plugin integration with the Topology Manager
+ ## Device plugin integration with the Topology Manager
```

## k8s-0cac3e8870f0850d087f49c9a5752debc97a7fdb-0

- page: `content/en/docs/concepts/overview/components.md`
- commit message: Add and use glossary entry for “replica”

### TRIGGER: `addons/dns`

```diff
- While the other addons are not strictly required, all Kubernetes clusters should have [cluster DNS](/docs/concepts/services-networking/dns-pod-service/), as many examples rely on it.
- Cluster DNS is a DNS server, in addition to the other DNS server(s) in your environment, which serves DNS records for Kubernetes services.
+ While the other addons are not strictly required, all Kubernetes clusters should have
+ [cluster DNS](/docs/concepts/services-networking/dns-pod-service/), as many examples rely on it.
+ Cluster DNS is a DNS server, in addition to the other DNS server(s) in your environment,
+ which serves DNS records for Kubernetes services.
```

### co-edited: `addons/web-ui-dashboard`

```diff
- [Dashboard](/docs/tasks/access-application-cluster/web-ui-dashboard/) is a general purpose, web-based UI for Kubernetes clusters. It allows users to manage and troubleshoot applications running in the cluster, as well as the cluster itself.
+ [Dashboard](/docs/tasks/access-application-cluster/web-ui-dashboard/) is a general purpose,
+ web-based UI for Kubernetes clusters. It allows users to manage and troubleshoot applications
+ running in the cluster, as well as the cluster itself.
```

## k8s-0d0d8ae65f992d19b300b2dabf9876aa5ab5046b-0

- page: `content/en/docs/tasks/run-application/run-stateless-application-deployment.md`
- commit message: Add syntax tag to highlight the command

### TRIGGER: `scaling-the-application-by-increasing-the-replica-count`

```diff
+    ```shell
+    ```
+    ```shell
+    ```
+    ```
+    ```
```

### co-edited: `deleting-a-deployment`

```diff
+ ```shell
+ ```
```

### co-edited: `updating-the-deployment`

```diff
+    ```shell
+    ```
+    ```shell
+    ```
```

## k8s-107f4a7d73c24875f4a000730efcd7d139b0cfa5-0

- page: `content/en/docs/tasks/run-application/horizontal-pod-autoscale.md`
- commit message: Clarify selection of default HPA scaling policy

### TRIGGER: `support-for-configurable-scaling-behavior/scaling-policies`

```diff
- When the number of pods is more than 40 the second policy will be used for scaling down.
- The first policy allows at most 4 replicas to be scaled down in one minute. The second policy
- allows at most 10% of the current replicas to be scaled down in one minute.
+ The first policy _(Pods)_ allows at most 4 replicas to be scaled down in one minute. The second policy
+ _(Percent)_ allows at most 10% of the current replicas to be scaled down in one minute.
+ Since by default the policy which allows the highest amount of change is selected, the second policy will
+ only be used when the number of pod replicas is more than 40. With 40 or less replicas, the first policy will be applied.
```

### co-edited: `support-for-configurable-scaling-behavior/default-behavior`

```diff
- For scaling down the stabilization window is _300_ seconds(or the value of the
+ For scaling down the stabilization window is _300_ seconds (or the value of the
```

## k8s-12bdb8ff451c267ab2451dbb6b25551d962dbe79-0

- page: `content/en/docs/concepts/scheduling-eviction/scheduling-framework.md`
- commit message: Update scheduling framework concept

### TRIGGER: `framework-workflow`

```diff
- # Framework workflow
- Each attempt to schedule one Pod is split into two phases, the **scheduling
- cycle** and the **binding cycle**.
+ ## Framework workflow
+ Each attempt to schedule one Pod is split into two phases, the
+ **scheduling cycle** and the **binding cycle**.
```

### co-edited: `framework-workflow/scheduling-cycle-binding-cycle`

```diff
- ## Scheduling Cycle & Binding Cycle
+ ### Scheduling cycle & binding cycle
```

## k8s-1493c20caa19e6738a3f7166981361691d701eff-0

- page: `content/en/docs/concepts/scheduling-eviction/taint-and-toleration.md`
- commit message: taint-and-toleration: Delete out-of-disk, add pid-pressure

### TRIGGER: `taint-based-evictions`

```diff
-  * `node.kubernetes.io/out-of-disk`: Node becomes out of disk.
+  * `node.kubernetes.io/pid-pressure`: Node has PID pressure.
```

### co-edited: `taint-nodes-by-condition`

```diff
-   * `node.kubernetes.io/out-of-disk` (*only for critical pods*)
+   * `node.kubernetes.io/pid-pressure` (1.14 or later)
```

## k8s-1592f3a4453b29e1549146fe057124666238dc67-0

- page: `content/en/docs/tasks/tls/managing-tls-in-a-cluster.md`
- commit message: Tidy page “Manage TLS Certificates in a Cluster”

### TRIGGER: `trusting-tls-in-a-cluster`

```diff
- ## Trusting TLS in a Cluster
+ ## Trusting TLS in a cluster
```

### co-edited: `requesting-a-certificate`

```diff
- ## Requesting a Certificate
+ ## Requesting a certificate
```

## k8s-1664e4e4c46fb1e5551e1865f8f22d64496b3c19-0

- page: `content/en/docs/concepts/cluster-administration/flow-control.md`
- commit message: Improve API Priority and Fairness for clients

### TRIGGER: `_intro`

```diff
+ This feature is designed to work well with standard controllers, which
+ use informers and react to failures of API requests with exponential
+ back-off, and other clients that also work this way.
```

### co-edited: `concepts/queuing`

```diff
+ To enable distinct handling of distinct instances, controllers that have
+ many instances should authenticate with distinct usernames
```

## k8s-1b12bcc64584d4cd33358445f15d8e0b96e22883-0

- page: `content/en/docs/concepts/services-networking/network-policies.md`
- commit message: Update NetworkPolicy concept doc for egress

### TRIGGER: `_intro`

```diff
- If you want to control traffic flow at the IP address or port level (OSI layer 3 or 4), then you might consider using Kubernetes NetworkPolicies for particular applications in your cluster.  NetworkPolicies are an application-centric construct which allow you to specify how a {{< glossary_tooltip text="pod" term_id="pod">}} is allowed to communicate with various network "entities" (we use the word "entity" here to avoid overloading the more common terms such as "endpoints" and "services", which have specific Kubernetes connotations) over the network.
+ If you want to control traffic flow at the IP address or port level (OSI layer 3 or 4), then you might consider using Kubernetes NetworkPolicies for particular applications in your cluster.  NetworkPolicies are an application-centric construct which allow you to specify how a {{< glossary_tooltip text="pod" term_id="pod">}} is allowed to communicate with various network "entities" (we use the word "entity" here to avoid overloading the more common terms such as "endpoints" and "services", which have specific Kubernetes connotations) over the network. NetworkPolicies apply to a connection with a pod on one or both ends, and are not relevant to other connections.
```

### co-edited: `default-policies/default-deny-all-egress-traffic`

```diff
- change the default ingress isolation behavior.
+ change the ingress isolation behavior of any pod.
```

### co-edited: `default-policies/default-deny-all-ingress-traffic`

```diff
- You can create a "default" isolation policy for a namespace by creating a NetworkPolicy that selects all pods but does not allow any ingress traffic to those pods.
- This ensures that even pods that aren't selected by any other NetworkPolicy will still be isolated. This policy does not change the default egress isolation behavior.
+ You can create a "default" ingress isolation policy for a namespace by creating a NetworkPolicy that selects all pods but does not allow any ingress traffic to those pods.
+ This ensures that even pods that aren't selected by any other NetworkPolicy will still be isolated for ingress. This policy does not affect isolation for egress from any pod.
```

## k8s-1f70fdbf44b9e1132ad243ba3ef05850feadf618-0

- page: `content/en/docs/tasks/access-application-cluster/list-all-running-container-images.md`
- commit message: Fix list all uniq container images

### TRIGGER: `list-all-container-images-in-all-namespaces`

```diff
-   using `-o jsonpath={..image}`.  This will recursively parse out the
- kubectl get pods --all-namespaces -o jsonpath="{..image}" |\
+   using `-o jsonpath={.items[*].spec.containers[*].image}`.  This will recursively parse out the
+ kubectl get pods --all-namespaces -o jsonpath="{.items[*].spec.containers[*].image}" |\
```

### co-edited: `list-container-images-filtering-by-pod-label`

```diff
- kubectl get pods --all-namespaces -o=jsonpath="{..image}" -l app=nginx
+ kubectl get pods --all-namespaces -o=jsonpath="{.items[*].spec.containers[*].image}" -l app=nginx
```

### co-edited: `list-container-images-filtering-by-pod-namespace`

```diff
- kubectl get pods --namespace kube-system -o jsonpath="{..image}"
+ kubectl get pods --namespace kube-system -o jsonpath="{.items[*].spec.containers[*].image}"
```

## k8s-22a0e39486cc25b9d6435434e775a2f752ee4b76-0

- page: `content/en/docs/tasks/debug-application-cluster/debug-application.md`
- commit message: use targetPort instead of containerPort

### TRIGGER: `diagnosing-the-problem/debugging-services/network-traffic-is-not-forwarded`

```diff
- If you can connect to the service, but the connection is immediately dropped, and there are endpoints
- in the endpoints list, it's likely that the proxy can't contact your pods.
- There are three things to
- check:
-    * Are your pods working correctly?  Look for restart count, and [debug pods](#debugging-pods).
-    * Can you connect to your pods directly?  Get the IP address for the Pod, and try to connect directly to that IP.
-    * Is your application serving on the port that you configured?  Kubernetes doesn't do port remapping, so if your application serves on 8080, the `containerPort` field needs to be 8080.
+ Please see [debugging service](/docs/tasks/debug-application-cluster/debug-service.md) for more information.
```

### co-edited: `diagnosing-the-problem/debugging-services/my-service-is-missing-endpoints`

```diff
- If the list of pods matches expectations, but your endpoints are still empty, it's possible that you don't
- have the right ports exposed.  If your service has a `containerPort` specified, but the Pods that are
- selected don't have that port listed, then they won't be added to the endpoints list.
```

## k8s-22ce832b422ce3994f9a97ed2a2d3be6ca99bc25-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/declarative-config.md`
- commit message: tweak line wrappings in declarative-config.md

### TRIGGER: `overview`

```diff
- - *declarative configuration writer /  declarative writer*: A person or software component
+ - *declarative configuration writer / declarative writer*: A person or software component
```

### co-edited: `how-to-create-objects`

```diff
- kubectl apply -f <directory>/
+ kubectl apply -f <directory>
```

## k8s-2318028ec43fae92e28901a81dcb01a46c43903c-0

- page: `content/en/docs/reference/access-authn-authz/service-accounts-admin.md`
- commit message: update doc for BoundServiceAccountTokenVolume

### TRIGGER: `service-account-automation/serviceaccount-admission-controller`

```diff
-   1. It adds a `volume` to the pod which contains a token for API access.
-   1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`.
+ 1. It adds a `volume` to the pod which contains a token for API access if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's `automountServiceAccountToken` is set to `false`.
+ 1. It adds a `volumeSource` to each container of the pod mounted at `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has created a volume for ServiceAccount token.
```

### co-edited: `_intro`

```diff
- Support for authorization and user accounts is planned but incomplete.  Sometimes
+ Support for authorization and user accounts is planned but incomplete. Sometimes
```

## k8s-242cfe15507c6c8b31eb94172f7c649e0c821b01-0

- page: `content/en/docs/setup/production-environment/tools/kops.md`
- commit message: Update OS support to sync with kOps upstream

### TRIGGER: `_intro`

```diff
- It uses a tool called [`kops`](https://github.com/kubernetes/kops).
- kops is an automated provisioning system:
- * Multiple OS support (Debian, Ubuntu 16.04 supported, CentOS & RHEL, Amazon Linux and CoreOS) - see the [images.md](https://github.com/kubernetes/kops/blob/master/docs/operations/images.md)
+ It uses a tool called [`kOps`](https://github.com/kubernetes/kops).
+ `kOps` is an automated provisioning system:
+ * Multiple OS support (Amazon Linux, Debian, Flatcar, RHEL, Rocky and Ubuntu) - see the [images.md](https://github.com/kubernetes/kops/blob/master/docs/operations/images.md)
```

### co-edited: `creating-a-cluster/55-create-the-cluster-in-aws`

```diff
- Run "kops update cluster" to create your cluster in AWS:
+ Run `kops update cluster` to create your cluster in AWS:
```

## k8s-2483764fae00b89b45c9652c1d23355a37416bc7-0

- page: `content/en/docs/tasks/run-application/run-single-instance-stateful-application.md`
- commit message: Add code blocks in page run-single-instance-stateful-application

### TRIGGER: `updating`

```diff
- * Don't scale the app. This setup is for single-instance apps
- * Use `strategy:` `type: Recreate` in the Deployment configuration
+ - Don't scale the app. This setup is for single-instance apps
+ - Use `strategy:` `type: Recreate` in the Deployment configuration
```

### co-edited: `accessing-the-mysql-instance`

```diff
+ ```shell
```

### co-edited: `deleting-a-deployment`

```diff
+ ```shell
```

## k8s-25252e2708de680a8a36f3e4cdc19b0dcc7c0b5a-0

- page: `content/en/docs/tasks/inject-data-application/distribute-credentials-secure.md`
- commit message: Clean up page distribute-credentials-secure

### TRIGGER: `configure-all-key-value-pairs-in-a-secret-as-container-environment-variables`

```diff
- *  Create a Secret containing multiple key-value pairs
- *  Use envFrom to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.
- *  Create the Pod:
- * In your shell, display `username` and `password` container environment variables
+ - Create a Secret containing multiple key-value pairs
+ - Use envFrom to define all of the Secret's data as container environment variables. The key from the Secret becomes the environment variable name in the Pod.
+ - Create the Pod:
+ - In your shell, display `username` and `password` container environment variables
```

### co-edited: `configure-all-key-value-pairs-in-a-secret-as-container-environment-variables/references`

```diff
- * [Secret](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#secret-v1-core)
- * [Volume](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#volume-v1-core)
- * [Pod](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#pod-v1-core)
+ - [Secret](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#secret-v1-core)
+ - [Volume](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#volume-v1-core)
+ - [Pod](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#pod-v1-core)
```

### co-edited: `define-container-environment-variables-using-secret-data/define-a-container-environment-variable-with-data-from-a-single-secret`

```diff
- *  Define an environment variable as a key-value pair in a Secret:
- *  Assign the `backend-username` value defined in the Secret to the `SECRET_USERNAME` environment variable in the Pod specification.
- *  Create the Pod:
- *  In your shell, display the content of `SECRET_USERNAME` container environment variable
+ - Define an environment variable as a key-value pair in a Secret:
+ - Assign the `backend-username` value defined in the Secret to the `SECRET_USERNAME` environment variable in the Pod specification.
+ - Create the Pod:
+ - In your shell, display the content of `SECRET_USERNAME` container environment variable
```

### co-edited: `define-container-environment-variables-using-secret-data/define-container-environment-variables-with-data-from-multiple-secrets`

```diff
- *  As with the previous example, create the Secrets first.
- *  Define the environment variables in the Pod specification.
- *  Create the Pod:
- *  In your shell, display the container environment variables
+ - As with the previous example, create the Secrets first.
+ - Define the environment variables in the Pod specification.
+ - Create the Pod:
+ - In your shell, display the container environment variables
```

## k8s-2948ff2fa362217a7dde3cda4878a223ef1a53f1-0

- page: `content/en/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`
- commit message: Amend kubeadm join doc for node preparation

### TRIGGER: `instructions/initializing-your-control-plane-node`

```diff
- argument to `kubeadm init`. See [Installing runtime](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
+ argument to `kubeadm init`. See
+ [Installing a runtime](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime).
```

### co-edited: `instructions/joining-your-nodes`

```diff
+ * [Install a runtime](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#installing-runtime)
+   if needed
```

## k8s-294f5912679b78b013a67757acab2a32240a7ebc-0

- page: `content/en/docs/reference/issues-security/security.md`
- commit message: Rename product security committee to security response committee

### TRIGGER: `security-vulnerability-response`

```diff
- Each report is acknowledged and analyzed by Product Security Committee members within 3 working days. This will set off the [Security Release Process](https://git.k8s.io/security/security-release-process.md#disclosures).
- Any vulnerability information shared with Product Security Committee stays within Kubernetes project and will not be disseminated to other projects unless it is necessary to get the issue fixed.
+ Each report is acknowledged and analyzed by Security Response Committee members within 3 working days. This will set off the [Security Release Process](https://git.k8s.io/security/security-release-process.md#disclosures).
+ Any vulnerability information shared with Security Response Committee stays within Kubernetes project and will not be disseminated to other projects unless it is necessary to get the issue fixed.
```

### co-edited: `public-disclosure-timing`

```diff
- A public disclosure date is negotiated by the Kubernetes Product Security Committee and the bug submitter. We prefer to fully disclose the bug as soon as possible once a user mitigation is available. It is reasonable to delay disclosure when the bug or the fix is not yet fully understood, the solution is not well-tested, or for vendor coordination. The timeframe for disclosure is from immediate (especially if it's already publicly known) to a few weeks. For a vulnerability with a straightforward mitigation, we expect report date to disclosure date to be on the order of 7 days. The Kubernetes Product Security Committee holds the final say when setting a disclosure date.
+ A public disclosure date is negotiated by the Kubernetes Security Response Committee and the bug submitter. We prefer to fully disclose the bug as soon as possible once a user mitigation is available. It is reasonable to delay disclosure when the bug or the fix is not yet fully understood, the solution is not well-tested, or for vendor coordination. The timeframe for disclosure is from immediate (especially if it's already publicly known) to a few weeks. For a vulnerability with a straightforward mitigation, we expect report date to disclosure date to be on the order of 7 days. The Kubernetes Security Response Committee holds the final say when setting a disclosure date.
```

### co-edited: `report-a-vulnerability`

```diff
- You may encrypt your email to this list using the GPG keys of the [Product Security Committee members](https://git.k8s.io/security/README.md#product-security-committee-psc). Encryption using GPG is NOT required to make a disclosure.
+ You may encrypt your email to this list using the GPG keys of the [Security Response Committee members](https://git.k8s.io/security/README.md#product-security-committee-psc). Encryption using GPG is NOT required to make a disclosure.
```

## k8s-2a84b55424c511aec75e7839420490754dbc0fa4-0

- page: `content/en/docs/setup/best-practices/certificates.md`
- commit message: Add file paths to keys and certificates (#28367)

### TRIGGER: `configure-certificates-manually`

```diff
- If you don't want kubeadm to generate the required certificates, you can create them in either of the following ways.
+ If you don't want kubeadm to generate the required certificates, you can create them using a single root CA or by providing all certificates. See [Certificates](/docs/tasks/administer-cluster/certificates/) for details on creating your own certificate authority.
+ See [Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/) for more on managing certificates.
```

### co-edited: `configure-certificates-for-user-accounts`

```diff
- ```shell
+ The following files illustrate full paths to the files listed in the previous table:
+ /etc/kubernetes/admin.conf
+ /etc/kubernetes/kubelet.conf
+ /etc/kubernetes/controller-manager.conf
+ /etc/kubernetes/scheduler.conf
```

### co-edited: `configure-certificates-manually/single-root-ca`

```diff
+ The following example illustrates the CA key and certificate files shown in the previous table:
+ ```
+ /etc/kubernetes/pki/ca.crt
+ /etc/kubernetes/pki/ca.key
+ /etc/kubernetes/pki/etcd/ca.crt
+ /etc/kubernetes/pki/etcd/ca.key
+ /etc/kubernetes/pki/front-proxy-ca.crt
+ /etc/kubernetes/pki/front-proxy-ca.key
+ ```
```

### co-edited: `where-certificates-are-stored`

```diff
- If you install Kubernetes with kubeadm, certificates are stored in `/etc/kubernetes/pki`. All paths in this documentation are relative to that directory.
+ If you install Kubernetes with kubeadm, most certificates are stored in `/etc/kubernetes/pki`. All paths in this documentation are relative to that directory, with the exception of user account certificates which kubeadm places in `/etc/kubernetes`.
```

## k8s-2e1763d1d88f29bae3dfcfbc0e445c7570ad1168-0

- page: `content/en/docs/tasks/extend-kubectl/kubectl-plugins.md`
- commit message: kubectl: document create plugins (#48265)

### TRIGGER: `installing-kubectl-plugins/discovering-plugins/limitations`

```diff
- It is currently not possible to create plugins that overwrite existing `kubectl` commands. For example, creating a plugin `kubectl-version` will cause that plugin to never be executed, as the existing `kubectl version` command will always take precedence over it. Due to this limitation, it is also *not* possible to use plugins to add new subcommands to existing `kubectl` commands. For example, adding a subcommand `kubectl create foo` by naming your plugin `kubectl-create-foo` will cause that plugin to be ignored.
+ It is currently not possible to create plugins that overwrite existing `kubectl` commands or extend commands other than `create`.
+ For example, creating a plugin `kubectl-version` will cause that plugin to never be executed, as the existing `kubectl version`
+ command will always take precedence over it.
+ Due to this limitation, it is also *not* possible to use plugins to add new subcommands to existing `kubectl` commands.
+ For example, adding a subcommand `kubectl attach vm` by naming your plugin `kubectl-attach-vm` will cause that plugin to be ignored.
```

### co-edited: `_intro`

```diff
- This guide demonstrates how to install and write extensions for [kubectl](/docs/reference/kubectl/kubectl/). By thinking of core `kubectl` commands as essential building blocks for interacting with a Kubernetes cluster, a cluster administrator can think
- of plugins as a means of utilizing these building blocks to create more complex behavior. Plugins extend `kubectl` with new sub-commands, allowing for new and custom features not included in the main distribution of `kubectl`.
+ This guide demonstrates how to install and write extensions for [kubectl](/docs/reference/kubectl/kubectl/).
+ By thinking of core `kubectl` commands as essential building blocks for interacting with a Kubernetes cluster,
+ a cluster administrator can think of plugins as a means of utilizing these building blocks to create more complex behavior.
+ Plugins extend `kubectl` with new sub-commands, allowing for new and custom features not included in the main distribution of `kubectl`.
```

### co-edited: `installing-kubectl-plugins/discovering-plugins`

```diff
- Executing this command causes a traversal of all files in your `PATH`. Any files that are executable, and begin with `kubectl-` will show up *in the order in which they are present in your `PATH`* in this command's output.
+ Executing this command causes a traversal of all files in your `PATH`. Any files that are executable, and
+ begin with `kubectl-` will show up *in the order in which they are present in your `PATH`* in this command's output.
```

## k8s-2f018d48603466c2a9a4a7891dda8cb581669128-0

- page: `content/en/docs/contribute/new-content/new-features.md`
- commit message: Clean up new-content/new-features.md

### TRIGGER: `for-developers-or-other-sig-members/all-prs-reviewed-and-ready-to-merge`

```diff
- If your PR has not yet been merged into the `dev-{{< skew nextMinorVersion >}}` branch by the release deadline, work with the
- docs person managing the release to get it in by the deadline. If your feature needs
- documentation and the docs are not ready, the feature may be removed from the
- milestone.
+ If your PR has not yet been merged into the `dev-{{< skew nextMinorVersion >}}`
+ branch by the release deadline, work with the docs person managing the release
+ to get it in by the deadline. If your feature needs documentation and the docs
+ are not ready, the feature may be removed from the milestone.
```

### co-edited: `_intro`

```diff
- Each major Kubernetes release introduces new features that require documentation. New releases also bring updates to existing features and documentation (such as upgrading a feature from alpha to beta).
+ Each major Kubernetes release introduces new features that require documentation.
+ New releases also bring updates to existing features and documentation
+ (such as upgrading a feature from alpha to beta).
```

### co-edited: `for-developers-or-other-sig-members/open-a-placeholder-pr`

```diff
- Create Pull Request drop-down and select **Create Draft Pull Request**,
- 2. Edit the pull request description to include links to [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
- 3. Leave a comment on the related [kubernetes/enhancements](https://github.com/kubernetes/enhancements)
+    **Create Pull Request** drop-down and select **Create Draft Pull Request**,
+ 1. Edit the pull request description to include links to [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
+ 1. Leave a comment on the related [kubernetes/enhancements](https://github.com/kubernetes/enhancements)
```

## k8s-346f132d7ec4be402561fc4642467a92bac505a7-0

- page: `content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md`
- commit message: Tweak Topology Spread Constraints docs

### TRIGGER: `spread-constraints-for-pods/example-multiple-topologyspreadconstraints`

```diff
- In this case, to match the first constraint, the incoming Pod can only be placed onto "zoneB"; while in terms of the second constraint, the incoming Pod can only be placed onto "node4". Then the results of 2 constraints are ANDed, so the only viable option is to place on "node4".
- If you apply "two-constraints.yaml" to this cluster, you will notice "mypod" stays in `Pending` state. This is because: to satisfy the first constraint, "mypod" can only be put to "zoneB"; while in terms of the second constraint, "mypod" can only put to "node2". Then a joint result of "zoneB" and "node2" returns nothing.
+ In this case, to match the first constraint, the incoming Pod can only be placed into "zoneB"; while in terms of the second constraint, the incoming Pod can only be placed onto "node4". Then the results of 2 constraints are ANDed, so the only viable option is to place on "node4".
+ If you apply "two-constraints.yaml" to this cluster, you will notice "mypod" stays in `Pending` state. This is because: to satisfy the first constraint, "mypod" can only placed into "zoneB"; while in terms of the second constraint, "mypod" can only be placed onto "node2". Then a joint result of "zoneB" and "node2" returns nothing.
```

### co-edited: `spread-constraints-for-pods/example-one-topologyspreadconstraint`

```diff
- If the scheduler placed this incoming Pod into "zoneA", the Pods distribution would become [3, 1], hence the actual skew is 2 (3 - 1) - which violates `maxSkew: 1`. In this example, the incoming Pod can only be placed onto "zoneB":
- - Change `maxSkew` to a bigger value like "2" so that the incoming Pod can be placed onto "zoneA" as well.
+ If the scheduler placed this incoming Pod into "zoneA", the Pods distribution would become [3, 1], hence the actual skew is 2 (3 - 1) - which violates `maxSkew: 1`. In this example, the incoming Pod can only be placed into "zoneB":
+ - Change `maxSkew` to a bigger value like "2" so that the incoming Pod can be placed into "zoneA" as well.
```

## k8s-37b7c6fd551002b55829d134d42a3f9ac03afeca-0

- page: `content/en/docs/tasks/configure-pod-container/static-pod.md`
- commit message: Update static-pod.md

### TRIGGER: `observe-static-pod-behavior`

```diff
- docker ps
- CONTAINER ID IMAGE         COMMAND  CREATED        STATUS         PORTS     NAMES
- f6d05272b57e nginx:latest  "nginx"  8 minutes ago  Up 8 minutes             k8s_web.6f802af4_static-web-fk-node1_default_67e24ed9466ba55986d120c867395f3c_378e5f3c
- NAME                       READY     STATUS    RESTARTS   AGE
- static-web-my-node1        1/1       Running   0          2m
- kubectl delete pod static-web-my-node1
- pod "static-web-my-node1" deleted
- NAME                       READY     STATUS    RESTARTS   AGE
- static-web-my-node1        1/1       Running   0          12s
- Back on your node where the kubelet is running, you can try to stop the Docker
- container manually.
- docker stop f6d05272b57e # replace with the ID of your container
- docker ps
- CONTAINER ID        IMAGE         COMMAND                CREATED       ...
- 5b920cbaf8b1        nginx:latest  "nginx -g 'daemon of   2 seconds ago ...
+ crictl ps
+ ```console
+ CONTAINER       IMAGE                                 CREATED           STATE      NAME    ATTEMPT    POD ID
+ 129fd7d382018   docker.io/library/nginx@sha256:...    11 minutes ago    Running    web     0          34533c6729106
+ `crictl` outputs the image URI and SHA-256 checksum. `NAME` will look more like:
+ `docker.io/library/nginx@sha256:0d17b565c37bcbd895e9d92315a05c1c3c9a29f762b011a10c54a66cd53c9b31`.
+ NAME         READY   STATUS    RESTARTS        AGE
+ static-web   1/1     Running   0               2m
+ kubectl delete pod static-web
+ pod "static-web" deleted
+ NAME         READY   STATUS    RESTARTS   AGE
+ static-web   1/1     Running   0          4s
+ Back on your node where the kubelet is running, you can try to stop the container manually.
+ crictl stop 129fd7d382018 # replace with the ID of your container
+ crictl ps
+ ```console
+ CONTAINER       IMAGE                                 CREATED           STATE      NAME    ATTEMPT    POD ID
+ 89db4553e1eeb   docker.io/library/nginx@sha256:...    19 seconds ago    Running    web     1          34533c6729106
```

### co-edited: `dynamic-addition-and-removal-of-static-pods`

```diff
- docker ps
- docker ps
- CONTAINER ID        IMAGE         COMMAND                CREATED           ...
- e7a62e3427f1        nginx:latest  "nginx -g 'daemon of   27 seconds ago
+ crictl ps
+ crictl ps
+ ```console
+ CONTAINER       IMAGE                                 CREATED           STATE      NAME    ATTEMPT    POD ID
+ f427638871c35   docker.io/library/nginx@sha256:...    19 seconds ago    Running    web     1          34533c6729106
```

## k8s-3f373fd71a143eddda458b6030d67776e42a424e-0

- page: `content/en/docs/contribute/localization.md`
- commit message: Fix `Source files` in localization document.

### TRIGGER: `translating-content/source-files`

```diff
- Localizations must be based on the English files from the most recent release, {{< latest-version >}}.
- To find source files for the most recent release:
- 2. Select the `release-1.X` branch for the most recent version.
- The latest version is {{< latest-version >}}, so the most recent release branch is [`{{< release-branch >}}`](https://github.com/kubernetes/website/tree/{{< release-branch >}}).
+ Localizations must be based on the English files from a specific release targeted by the localization team.
+ Each localization team can decide which release to target which is referred to as the _target version_ below.
+ To find source files for your target version:
+ 2. Select a branch for your target version from the following table:
+     Target version | Branch
+     -----|-----
+     Next version | [`dev-{{< skew nextMinorVersion >}}`](https://github.com/kubernetes/website/tree/dev-{{< skew nextMinorVersion >}})
+     Latest version | [`master`](https://github.com/kubernetes/website/tree/master)
+     Previous version | `release-*.**`
+ The `master` branch holds content for the current release `{{< latest-version >}}`. The release team will create `{{< release-branch >}}` branch shortly before the next release: v{{< skew nextMinorVersion >}}.
```

### co-edited: `getting-started/add-your-localization-team-in-github`

```diff
- Members of `@kubernetes/website-maintainers` can create new development branches to coordinate translation efforts.
+ Members of `@kubernetes/website-maintainers` can create new localization branches to coordinate translation efforts.
```

## k8s-3f86f4436cc9f65894b473f919e2d27808834c05-0

- page: `content/en/docs/concepts/cluster-administration/system-logs.md`
- commit message: Tweak line wrapping in the system-logs page

### TRIGGER: `klog/log-verbosity-level`

```diff
- The `-v` flag controls log verbosity. Increasing the value increases the number of logged events. Decreasing the value decreases the number of logged events.
- Increasing verbosity settings logs increasingly less severe events. A verbosity setting of 0 logs only critical events.
+ The `-v` flag controls log verbosity. Increasing the value increases the number of logged events.
+ Decreasing the value decreases the number of logged events.  Increasing verbosity settings logs
+ increasingly less severe events. A verbosity setting of 0 logs only critical events.
```

### co-edited: `_intro`

```diff
- Logs can be as coarse-grained as showing errors within a component, or as fine-grained as showing step-by-step traces of events (like HTTP access logs, pod state changes, controller actions, or scheduler decisions).
+ Logs can be as coarse-grained as showing errors within a component, or as fine-grained as showing
+ step-by-step traces of events (like HTTP access logs, pod state changes, controller actions, or
+ scheduler decisions).
```

## k8s-4219d77e90d1477bfaaaf39c6b0c494633b64ac1-0

- page: `content/en/docs/setup/best-practices/cluster-large.md`
- commit message: Added links to etcd content

### TRIGGER: `cloud-provider-resource-quotas`

```diff
- * Request a quota increase for cloud resources such as:
- * Gate the cluster scaling actions to brings up new nodes in batches, with a pause
+ * Requesting a quota increase for cloud resources such as:
+ * Gating the cluster scaling actions to bring up new nodes in batches, with a pause
```

### co-edited: `control-plane-components/etcd-storage`

```diff
+ See [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/) and
+ [Set up a High Availability etcd cluster with kubeadm](docs/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm/)
+ for details on configuring and managing etcd for a large cluster.
```

## k8s-42baccaf974dbfd790a3d4e14e766323ea57a47f-0

- page: `content/en/docs/setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md`
- commit message: Replace network solution with network add-on

### TRIGGER: `pods-in-runcontainererror-crashloopbackoff-or-error-state`

```diff
-   until you have deployed the network solution.
-   after deploying the network solution and nothing happens to `coredns` (or `kube-dns`),
-   it's very likely that the Pod Network solution that you installed is somehow broken.
+   until you have deployed the network add-on.
+   after deploying the network add-on and nothing happens to `coredns` (or `kube-dns`),
+   it's very likely that the Pod Network add-on that you installed is somehow broken.
```

### co-edited: `coredns-or-kube-dns-is-stuck-in-the-pending-state`

```diff
- should [install the pod network solution](/docs/concepts/cluster-administration/addons/)
+ should [install the pod network add-on](/docs/concepts/cluster-administration/addons/)
```

### co-edited: `hostport-services-do-not-work`

```diff
- provider. Please contact the author of the Pod Network solution to find out whether
+ provider. Please contact the author of the Pod Network add-on to find out whether
```

## k8s-485518468b167dffddc695c3c82fd726a446ea8c-0

- page: `content/en/docs/tasks/debug-application-cluster/local-debugging.md`
- commit message: Update: Developing and debugging services locally

### TRIGGER: `developing-or-debugging-an-existing-service`

```diff
- Use the `--swap-deployment` option to swap an existing deployment with the Telepresence proxy. Swapping allows you to run a service locally and connect to the remote Kubernetes cluster. The services in the remote cluster can now access the locally running instance.
- To run telepresence with `--swap-deployment`, enter:
- `telepresence --swap-deployment $DEPLOYMENT_NAME`
- where $DEPLOYMENT_NAME is the name of your existing deployment.
- Running this command spawns a shell. In the shell, start your service. You can then make edits to the source code locally, save, and see the changes take effect immediately. You can also run your service in a debugger, or any other local development tool.
+ Use the `telepresence intercept $SERVICE_NAME --port $LOCAL_PORT:REMOTE_PORT` command to create an "intercept" for rerouting remote service traffic.
+ Where:
+ -   `$SERVICE_NAME`  is the name of your local service
+ -   `$LOCAL_PORT` is the port that your service is running on your local workstation
+ -   And `$REMOTE_PORT` is the port your service listens to in the cluster
+ Running this command tells Telepresence to send remote traffic to your local service instead of the service in the remote Kubernetes cluster. Make edits to your service source code locally, save, and see the corresponding changes when accessing your remote application take effect immediately. You can also run your local service using a debugger or any other local development tool.
```

### co-edited: `_intro`

```diff
- Kubernetes applications usually consist of multiple, separate services, each running in its own container. Developing and debugging these services on a remote Kubernetes cluster can be cumbersome, requiring you to [get a shell on a running container](/docs/tasks/debug-application-cluster/get-shell-running-container/) and running your tools inside the remote shell.
- `telepresence` is a tool to ease the process of developing and debugging services locally, while proxying the service to a remote Kubernetes cluster. Using `telepresence` allows you to use custom tools, such as a debugger and IDE, for a local service and provides the service full access to ConfigMap, secrets, and the services running on the remote cluster.
+ Kubernetes applications usually consist of multiple, separate services, each running in its own container. Developing and debugging these services on a remote Kubernetes cluster can be cumbersome, requiring you to [get a shell on a running container](/docs/tasks/debug-application-cluster/get-shell-running-container/) in order to run debugging tools.
+ `telepresence` is a tool to ease the process of developing and debugging services locally while proxying the service to a remote Kubernetes cluster. Using `telepresence` allows you to use custom tools, such as a debugger and IDE, for a local service and provides the service full access to ConfigMap, secrets, and the services running on the remote cluster.
```

## k8s-4c77b36edb121506e7eb2983777e7c4b49f98ab1-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/declarative-config.md`
- commit message: cleanup: drop "As of Kubernetes 1.5" from declarative-config

### TRIGGER: `how-to-change-ownership-of-a-field-between-the-configuration-file-and-direct-imperative-writers/changing-the-owner-from-a-configuration-file-to-a-direct-imperative-writer`

```diff
- As of Kubernetes 1.5, changing ownership of a field from a configuration file to
+ Changing ownership of a field from a configuration file to
```

### co-edited: `how-apply-calculates-differences-and-merges-changes/merging-changes-for-fields-of-type-list/merge-a-list-of-primitive-elements`

```diff
- As of Kubernetes 1.5, merging lists of primitive elements is not supported.
+ Merging lists of primitive elements is not supported.
```

## k8s-4e6eceff71da0a1afd24fd9ce78b8e278b22f1bf-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/declarative-config.md`
- commit message: [en] update declarative-config.md

### TRIGGER: `how-to-update-objects`

```diff
-     # The annotation contains the updated image to nginx 1.11.9,
+     # The annotation contains the updated image to nginx 1.16.1,
```

### co-edited: `how-apply-calculates-differences-and-merges-changes/merge-patch-calculation`

```diff
-     # The annotation contains the updated image to nginx 1.11.9,
+     # The annotation contains the updated image to nginx 1.16.1,
```

## k8s-5065bf948fc8976d86c0ed3bc0c23eebc904b141-0

- page: `content/en/docs/reference/using-api/server-side-apply.md`
- commit message: SSA Toplogy improvements

### TRIGGER: `merge-strategy/using-server-side-apply-in-a-controller`

```diff
- ### Using Server-Side Apply in a controller
+ ## Using Server-Side Apply in a controller
```

### co-edited: `merge-strategy/custom-resources`

```diff
- ### Custom Resources
+ ## Custom Resources
```

### co-edited: `transferring-ownership-between-users`

```diff
- ## Transferring Ownership Between Users
+ ### Transferring Ownership Between Users
```

## k8s-545278ac12ceb1fcad4d3f6d83c2e550736f0915-0

- page: `content/en/docs/concepts/workloads/controllers/statefulset.md`
- commit message: fix broken link in statefulset.md

### TRIGGER: `deployment-and-scaling-guarantees/pod-management-policies/orderedready-pod-management`

```diff
- described [above](#deployment-and-scaling-guarantees).
+ described in [Deployment and Scaling Guarantees](#deployment-and-scaling-guarantees).
```

### co-edited: `using-statefulsets`

```diff
- following.
+ following:
```

## k8s-54ab2e81497c19b2df94d97d495040c3b1c4c7a3-0

- page: `content/en/docs/tasks/administer-cluster/dns-horizontal-autoscaling.md`
- commit message: Fix Deployment and ConfigMap name in the dns-horizontal-autoscaling page

### TRIGGER: `determine-whether-dns-horizontal-autoscaling-is-already-enabled`

```diff
-     NAME                      READY   UP-TO-DATE   AVAILABLE   AGE
-     dns-autoscaler            1/1     1            1           ...
- If you see "dns-autoscaler" in the output, DNS horizontal autoscaling is
+     NAME                   READY   UP-TO-DATE   AVAILABLE   AGE
+     kube-dns-autoscaler    1/1     1            1           ...
+ If you see "kube-dns-autoscaler" in the output, DNS horizontal autoscaling is
```

### co-edited: `tune-dns-autoscaling-parameters`

```diff
- Verify that the dns-autoscaler {{< glossary_tooltip text="ConfigMap" term_id="configmap" >}} exists:
-     dns-autoscaler        1         ...
- kubectl edit configmap dns-autoscaler --namespace=kube-system
+ Verify that the kube-dns-autoscaler {{< glossary_tooltip text="ConfigMap" term_id="configmap" >}} exists:
+     kube-dns-autoscaler   1         ...
+ kubectl edit configmap kube-dns-autoscaler --namespace=kube-system
```

## k8s-5ae78ac97eae539add49667d89efd90f990065a1-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/update-api-object-kubectl-patch.md`
- commit message: Use --patch-file in documentation

### TRIGGER: `use-a-strategic-merge-patch-to-update-a-deployment`

```diff
- {{< tabs name="kubectl_patch_example" >}}
- {{{< tab name="Bash" codelang="bash" >}}
- kubectl patch deployment patch-demo --patch "$(cat patch-file.yaml)"
- {{< /tab >}}
- {{< tab name="PowerShell" codelang="posh" >}}
- kubectl patch deployment patch-demo --patch $(Get-Content patch-file.yaml -Raw)
- {{< /tab >}}}
- {{< /tabs >}}
+ kubectl patch deployment patch-demo --patch-file patch-file.yaml
```

### co-edited: `alternate-forms-of-the-kubectl-patch-command`

```diff
- kubectl patch deployment patch-demo --patch "$(cat patch-file.yaml)"
- kubectl patch deployment patch-demo --patch "$(cat patch-file.json)"
+ kubectl patch deployment patch-demo --patch-file patch-file.yaml
+ kubectl patch deployment patch-demo --patch-file patch-file.json
```

### co-edited: `use-a-json-merge-patch-to-update-a-deployment`

```diff
- kubectl patch deployment patch-demo --type merge --patch "$(cat patch-file-2.yaml)"
+ kubectl patch deployment patch-demo --type merge --patch-file patch-file-2.yaml
```

### co-edited: `use-a-strategic-merge-patch-to-update-a-deployment/notes-on-the-strategic-merge-patch`

```diff
- kubectl patch deployment patch-demo --patch "$(cat patch-file-tolerations.yaml)"
+ kubectl patch deployment patch-demo --patch-file patch-file-tolerations.yaml
```

## k8s-5f3e13e8200e60fd7d841abe691c6a192a8f9fa9-0

- page: `content/en/docs/concepts/workloads/controllers/replicationcontroller.md`
- commit message: fixup rc text

### TRIGGER: `working-with-replicationcontrollers/isolating-pods-from-a-replicationcontroller`

```diff
- Pods may be removed from a ReplicationController's target set by changing their labels. This technique may be used to remove pods from service for debugging, data recovery, etc. Pods that are removed in this way will be replaced automatically (assuming that the number of replicas is not also changed).
+ Pods may be removed from a ReplicationController's target set by changing their labels. This technique may be used to remove pods from service for debugging and data recovery. Pods that are removed in this way will be replaced automatically (assuming that the number of replicas is not also changed).
```

### co-edited: `writing-a-replicationcontroller-spec`

```diff
- For general information about working with config files, see [object management ](/docs/concepts/overview/working-with-objects/object-management/).
+ For general information about working with configuration files, see [object management](/docs/concepts/overview/working-with-objects/object-management/).
```

### co-edited: `writing-a-replicationcontroller-spec/labels-on-the-replicationcontroller`

```diff
- then it defaults to  `.spec.template.metadata.labels`.  However, they are allowed to be
+ then it defaults to  `.spec.template.metadata.labels`. However, they are allowed to be
```

## k8s-64b63c01599e984691730cb4e13605ea19b8b0b9-0

- page: `content/en/docs/contribute/style/style-guide.md`
- commit message: revise style guidelines for capitalization

### TRIGGER: `documentation-formatting-standards/use-upper-camel-case-for-api-objects`

```diff
- When you refer specifically to interacting with an API object, use [UpperCamelCase](https://en.wikipedia.org/wiki/Camel_case), also known as Pascal Case. When you are generally discussing an API object, use [sentence-style capitalization](https://docs.microsoft.com/en-us/style-guide/text-formatting/using-type/use-sentence-style-capitalization).
- Refer to API objects without saying "object," unless omitting "object"
- leads to an awkward construction.
- {{< table caption = "Do and Don't - API objects" >}}
- The pod has two containers. | The Pod has two containers.
- The HorizontalPodAutoscaler is responsible for ... | The HorizontalPodAutoscaler object is responsible for ...
- A PodList is a list of pods. | A Pod List is a list of pods.
- The two ContainerPorts ... | The two ContainerPort objects ...
- The two ContainerStateTerminated objects ... | The two ContainerStateTerminateds ...
+ When you refer specifically to interacting with an API object, use [UpperCamelCase](https://en.wikipedia.org/wiki/Camel_case), also known as Pascal case. You may see different capitalization, such as "configMap", in the [API Reference](/docs/reference/kubernetes-api/). When writing general documentation, it's better to use upper camel case, calling it "ConfigMap" instead.
+ When you are generally discussing an API object, use [sentence-style capitalization](https://docs.microsoft.com/en-us/style-guide/text-formatting/using-type/use-sentence-style-capitalization).
+ You may use the word "resource", "API", or "object" to clarify a Kubernetes resource type in a sentence. 
+ The following examples focus on capitalization. Review the related guidance on [Code Style](#code-style-inline-code) for more information on formatting API objects. 
+ {{< table caption = "Do and Don't - Use Pascal case for API objects" >}}
+ The HorizontalPodAutoscaler resource is responsible for ... | The Horizontal pod autoscaler is responsible for ...
+ A PodList object is a list of pods. | A Pod List object is a list of pods.
+ The Volume object contains a `hostPath` field. | The volume object contains a hostPath field.
+ Every ConfigMap object is part of a namespace. | Every configMap object is part of a namespace.
+ For managing confidential data, consider using the Secret API. | For managing confidential data, consider using the secret API.
```

### co-edited: `inline-code-formatting/use-code-style-for-inline-code-commands-and-api-objects`

```diff
- ### Use code style for inline code, commands, and API objects
- {{< table caption = "Do and Don't - Use code style for inline code and commands" >}}
+ ### Use code style for inline code, commands, and API objects {#code-style-inline-code}
+ {{< table caption = "Do and Don't - Use code style for inline code, commands, and API objects" >}}
```

## k8s-6c8cd1872bb2b88defccfde14945931949319196-0

- page: `content/en/docs/concepts/containers/runtime-class.md`
- commit message: Fix typo

### TRIGGER: `setup/1-configure-the-cri-implementation-on-nodes`

```diff
- heterogenous node configurations, see [Scheduling](#scheduling) below.
+ heterogeneous node configurations, see [Scheduling](#scheduling) below.
```

### co-edited: `scheduling`

```diff
- As of Kubernetes v1.16, RuntimeClass includes support for heterogenous clusters through its
+ As of Kubernetes v1.16, RuntimeClass includes support for heterogeneous clusters through its
```

## k8s-6ea4200195d6ff562ce1c54febd9a44c737dd359-0

- page: `content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definition-versioning.md`
- commit message: Improve CRD version conversion description

### TRIGGER: `writing-reading-and-updating-versioned-customresourcedefinition-objects`

```diff
- When an object is written, it is persisted at the version designated as the
- When you read an object, you specify the version as part of the path. If you
- specify a version that is different from the object's persisted version,
- persisted object is neither changed on disk, nor converted in any way
- (other than changing the `apiVersion` string) while serving the request.
- 1.  The storage version is `v1beta1`. You create an object. It is persisted in
-     storage at version `v1beta1`
-     the storage version.
- 4.  You create a new object. It is persisted in storage at version `v1`. You now
- 5.  You update the first object. It is now persisted at version `v1` since that
+ When an object is written, it is stored at the version designated as the
+ When you read an object, you specify the version as part of the path.
+ If you specify a version that is different from the object's stored version,
+ stored object is not changed on disk.
+ What happens to the object that is being returned while serving the read
+ request depends on what is specified in the CRD's `spec.conversion`:
+ - if the default `strategy` value `None` is specified, the only modifications
+   to the object are changing the `apiVersion` string and perhaps [pruning
+   unknown fields](/docs/concepts/extend-kubernetes/api-extension/custom-resources/custom-resource-definitions/#field-pruning)
+   (depending on the configuration). Note that this is unlikely to lead to good
+   results if the schemas differ between the storage and requested version.
+   In particular, you should not use this strategy if the same data is
+   represented in different fields between versions.
+ - if [webhook conversion](#webhook-conversion) is specified, then this
+   mechanism controls the conversion.
+ 1.  The storage version is `v1beta1`. You create an object. It is stored at version `v1beta1`
+     the storage version. Here the schemas for `v1` and `v1beta1` are identical,
+     which is typically the case when promoting an API to stable in the
+     Kubernetes ecosystem.
+ 4.  You create a new object. It is stored at version `v1`. You now
+ 5.  You update the first object. It is now stored at version `v1` since that
```

### co-edited: `writing-reading-and-updating-versioned-customresourcedefinition-objects/previous-storage-versions`

```diff
- version in the status field `storedVersions`. Objects may have been persisted
+ version in the status field `storedVersions`. Objects may have been stored
```

## k8s-73081ce394f15e7e0db5477ff806d86d556403e5-0

- page: `content/en/docs/contribute/style/page-content-types.md`
- commit message: Add why guidance to task pages and reference Diátaxis

### TRIGGER: `content-types/task`

```diff
- - For `steps`, use numbered lists.
+   Briefly explain why a reader would want to perform this task (the motivation
+   or use case), so the reader can decide whether the page is relevant to them
+   before reading the steps.
+ - For `steps`, use numbered lists. Keep the focus on the task itself. If a
+   step requires substantial background, link to the relevant concept page
+   rather than repeating the explanation here.
```

### co-edited: `_intro`

```diff
+ You may also find the [Diátaxis](https://diataxis.fr/) documentation framework
+ helpful as a reference for how to write each of these page content types.
```

## k8s-7502b9e383cfba59b3526e877f00cc04af6041ea-0

- page: `content/en/docs/tasks/access-application-cluster/ingress-minikube.md`
- commit message: Revise task for practising NGINX Ingress controller

### TRIGGER: `create-a-minikube-cluster`

```diff
- ## Create a Minikube cluster
- 1. Click **Launch Terminal**
-     {{< kat-button >}}
- 1. (Optional) If you installed Minikube locally, run the following command:
-     ```shell
-     minikube start
-     ```
+ ### Create a Minikube cluster
+ Using Katacoda
+ : {{< kat-button >}}
+ Locally
+ : If you already [installed Minikube](/docs/tasks/tools/#minikube)
+   locally, run `minikube start` to create a cluster.
+ <!-- steps -->
```

### co-edited: `deploy-a-hello-world-app`

```diff
-     Output:
-     Output:
-     Output:
- 1. Visit the service via NodePort:
-     Output:
-     Output:
+    The output should be:
+    The output should be:
+    The output is similar to:
+ 1. Visit the Service via NodePort:
+    The output is similar to:
+    The output is similar to:
```

### co-edited: `test-your-ingress`

```diff
- ## Test Your Ingress
-     Output:
-     Output:
+ ## Test your Ingress
+    The output is similar to:
+    The output is similar to:
```

## k8s-782d8bc2c990564cca332aacf3d74938bdbdf9e2-0

- page: `content/en/docs/tasks/administer-cluster/coredns.md`
- commit message: Improve coredns page

### TRIGGER: `upgrading-coredns`

```diff
- CoreDNS is available in Kubernetes since v1.9.
- You can check the version of CoreDNS shipped with Kubernetes and the changes made to CoreDNS [here](https://github.com/coredns/deployment/blob/master/kubernetes/CoreDNS-k8s_version.md).
- CoreDNS can be upgraded manually in case you want to only upgrade CoreDNS or use your own custom image.
- There is a helpful [guideline and walkthrough](https://github.com/coredns/deployment/blob/master/kubernetes/Upgrading_CoreDNS.md) available to ensure a smooth upgrade.
+ You can check the version of CoreDNS that kubeadm installs for each version of
+ Kubernetes in the page
+ [CoreDNS version in Kubernetes](https://github.com/coredns/deployment/blob/master/kubernetes/CoreDNS-k8s_version.md).
+ CoreDNS can be upgraded manually in case you want to only upgrade CoreDNS
+ or use your own custom image.
+ There is a helpful [guideline and walkthrough](https://github.com/coredns/deployment/blob/master/kubernetes/Upgrading_CoreDNS.md)
+ available to ensure a smooth upgrade.
+ Make sure the existing CoreDNS configuration ("Corefile") is retained when
+ upgrading your cluster.
+ If you are upgrading your cluster using the `kubeadm` tool, `kubeadm`
+ can take care of retaining the existing CoreDNS configuration automatically.
```

### co-edited: `about-coredns`

```diff
- [CoreDNS](https://coredns.io) is a flexible, extensible DNS server that can serve as the Kubernetes cluster DNS.
- Like Kubernetes, the CoreDNS project is hosted by the {{< glossary_tooltip text="CNCF" term_id="cncf" >}}.
- You can use CoreDNS instead of kube-dns in your cluster by replacing kube-dns in an existing
- deployment, or by using tools like kubeadm that will deploy and upgrade the cluster for you.
+ [CoreDNS](https://coredns.io) is a flexible, extensible DNS server
+ that can serve as the Kubernetes cluster DNS.
+ Like Kubernetes, the CoreDNS project is hosted by the
+ {{< glossary_tooltip text="CNCF" term_id="cncf" >}}.
+ You can use CoreDNS instead of kube-dns in your cluster by replacing
+ kube-dns in an existing deployment, or by using tools like kubeadm
+ that will deploy and upgrade the cluster for you.
```

### co-edited: `tuning-coredns`

```diff
- When resource utilisation is a concern, it may be useful to tune the configuration of CoreDNS. For more details, check out the
+ When resource utilisation is a concern, it may be useful to tune the
+ configuration of CoreDNS. For more details, check out the
```

## k8s-78959d1a126101db4e09cdf3b18054d518374be3-0

- page: `content/en/docs/concepts/workloads/controllers/statefulset.md`
- commit message: Update statefulset.md - Matching lowercase c in Controller to the rest of the documentation

### TRIGGER: `pod-identity`

```diff
- StatefulSet Pods have a unique identity that is comprised of an ordinal, a
+ StatefulSet Pods have a unique identity that consists of an ordinal, a
```

### co-edited: `pod-identity/pod-name-label`

```diff
- When the StatefulSet {{< glossary_tooltip term_id="controller" >}} creates a Pod,
+ When the StatefulSet {{<glossary_tooltip text="controller" term_id="controller">}} creates a Pod,
```

## k8s-78d080991a221b44e0f6488ce09f5774b90f204e-0

- page: `content/en/docs/concepts/containers/images.md`
- commit message: Remove Docker references in image concept page

### TRIGGER: `use-cases`

```diff
-    - Use public images on the Docker hub.
-    - Use a hosted private [Docker registry](https://docs.docker.com/registry/).
-      - It may be hosted on the [Docker Hub](https://hub.docker.com/signup), or elsewhere.
-      - Manually configure .docker/config.json on each node as described above.
- Kubelet will merge any `imagePullSecrets` into a single virtual `.docker/config.json`
+    - Use public images from a public registry
+    - Use a hosted private registry
+      - Manual configuration may be required on the nodes that need to access to private registry
```

### co-edited: `using-a-private-registry/specifying-imagepullsecrets-on-a-pod/creating-a-secret-with-a-docker-config`

```diff
+ You need to know the username, registry password and client email address for authenticating
+ to the registry, as well as its hostname.
```

## k8s-78f0459d3f3c2618c6cdf6ca1e79c0db761449c2-0

- page: `content/en/docs/tasks/debug-application-cluster/crictl.md`
- commit message: Fix crictl page

### TRIGGER: `example-crictl-commands/create-a-container`

```diff
- 1.  Pull a busybox image
- 2.  Create configs for the pod and the container:
-       ```yaml
-       ```yaml
- 3.  Create the container, passing the ID of the previously-created pod, the
- 4.  List all containers and verify that the newly-created container has its
+ 1. Pull a busybox image
+    ```none
+ 2. Create configs for the pod and the container:
+    ```json
+    ```json
+ 3. Create the container, passing the ID of the previously-created pod, the
+ 4. List all containers and verify that the newly-created container has its
```

### co-edited: `example-crictl-commands/run-a-pod-sandbox`

```diff
- 1.  Create a JSON file like the following:
- 2.  Use the `crictl runp` command to apply the JSON and run the sandbox.
+ 1. Create a JSON file like the following:
+ 2. Use the `crictl runp` command to apply the JSON and run the sandbox.
```

### co-edited: `installing-crictl`

```diff
- You can download a compressed archive `crictl` from the cri-tools [release
- page](https://github.com/kubernetes-sigs/cri-tools/releases), for several
+ You can download a compressed archive `crictl` from the cri-tools
+ [release page](https://github.com/kubernetes-sigs/cri-tools/releases), for several
```

## k8s-7a8ef52dfeb379af55268fcbac104091e61d20d7-0

- page: `content/en/docs/tasks/configure-pod-container/pull-image-private-registry.md`
- commit message: Fix dockerhub API URL

### TRIGGER: `create-a-secret-by-providing-credentials-on-the-command-line`

```diff
- * `<your-registry-server>` is your Private Docker Registry FQDN. (https://index.docker.io/v1/ for DockerHub)
+ * `<your-registry-server>` is your Private Docker Registry FQDN.
+   Use `https://index.docker.io/v2/` for DockerHub.
```

### co-edited: `create-a-pod-that-uses-your-secret`

```diff
- The `imagePullSecrets` field in the configuration file specifies that Kubernetes should get the credentials from a Secret named `regcred`.
+ The `imagePullSecrets` field in the configuration file specifies that
+ Kubernetes should get the credentials from a Secret named `regcred`.
```

## k8s-7ae88efd7afbf2a7c1b5fe506f811009b43b21de-0

- page: `content/en/docs/tasks/configure-pod-container/security-context.md`
- commit message: Fix links in security context page

### TRIGGER: `set-the-security-context-for-a-pod`

```diff
- $ id
- You will see that gid is 3000 which is same as `runAsGroup` field. If the `runAsGroup` was omitted the gid would
- remain as 0(root) and the process will be able to interact with files that are owned by root(0) group and that have
- the required group permissions for root(0) group.
+ ```none
+ ```none
+ ```none
+ id
+ The output is similar to this:
+ ```none
+ From the output, you can see that `gid` is 3000 which is same as the `runAsGroup` field.
+ If the `runAsGroup` was omitted, the `gid` would remain as 0 (root) and the process will
+ be able to interact with files that are owned by the root(0) group and groups that have
+ the required group permissions for the root (0) group.
```

### co-edited: `discussion`

```diff
- After you specify an MCS label for a Pod, all Pods with the same label can access the Volume. If you need inter-Pod protection, you must assign a unique MCS label to each Pod.
+ After you specify an MCS label for a Pod, all Pods with the same label can access the Volume.
+ If you need inter-Pod protection, you must assign a unique MCS label to each Pod.
```

### co-edited: `set-capabilities-for-a-container`

```diff
- Linux capability constants have the form `CAP_XXX`. But when you list capabilities in your Container manifest, you must omit the `CAP_` portion of the constant. For example, to add `CAP_SYS_TIME`, include `SYS_TIME` in your list of capabilities.
+ Linux capability constants have the form `CAP_XXX`.
+ But when you list capabilities in your container manifest, you must
+ omit the `CAP_` portion of the constant.
+ For example, to add `CAP_SYS_TIME`, include `SYS_TIME` in your list of capabilities.
```

## k8s-7bdab6f12113c3c07a10cab8fff8178fa10bc5a4-0

- page: `content/en/docs/setup/_index.md`
- commit message: Improve getting started page (#28356)

### TRIGGER: `production-environment`

```diff
- When evaluating a solution for a production environment, consider which aspects of operating a Kubernetes cluster (or _abstractions_) you want to manage yourself or offload to a provider.
- [Kubernetes Partners](https://kubernetes.io/partners/#conformance) includes a list of [Certified Kubernetes](https://github.com/cncf/k8s-conformance/#certified-kubernetes) providers.
+ When evaluating a solution for a
+ [production environment](/docs/setup/production-environment/), consider which aspects of
+ operating a Kubernetes cluster (or _abstractions_) you want to manage yourself and which you
+ prefer to hand off to a provider.
+ For a cluster you're managing yourself, the officially supported tool
+ for deploying Kubernetes is [kubeadm](/docs/setup/production-environment/tools/kubeadm/).
```

### co-edited: `_intro`

```diff
- You can deploy a Kubernetes cluster on a local machine, cloud, on-prem datacenter, or choose a managed Kubernetes cluster. There are also custom solutions across a wide range of cloud providers, or bare metal environments.
+ You can [download Kubernetes](/releases/download/) to deploy a Kubernetes cluster
+ on a local machine, into the cloud, or for your own datacenter.
+ If you don't want to manage a Kubernetes cluster yourself, you could pick a managed service, including
+ [certified platforms](/docs/setup/production-environment/turnkey-solutions/).
+ There are also other standardized and custom solutions across a wide range of cloud and
+ bare metal environments.
```

### co-edited: `learning-environment`

```diff
- If you're learning Kubernetes, use the tools supported by the Kubernetes community, or tools in the ecosystem to set up a Kubernetes cluster on a local machine.
+ If you're learning Kubernetes, use the tools supported by the Kubernetes community,
+ or tools in the ecosystem to set up a Kubernetes cluster on a local machine.
+ See [Install tools](/docs/tasks/tools/).
```

## k8s-7c89f5675ac22fede6e7df8f8febf68e6c182ba0-0

- page: `content/en/docs/concepts/extend-kubernetes/operator.md`
- commit message: consistency for capitalization of term operator in documentation (#35753)

### TRIGGER: `using-an-operator`

```diff
- ## Using an Operator {#using-operators}
- Once you have an Operator deployed, you'd use it by adding, modifying or
- deleting the kind of resource that the Operator uses. Following the above
- example, you would set up a Deployment for the Operator itself, and then:
- &hellip;and that's it! The Operator will take care of applying the changes
+ ## Using an operator {#using-operators}
+ Once you have an operator deployed, you'd use it by adding, modifying or
+ deleting the kind of resource that the operator uses. Following the above
+ example, you would set up a Deployment for the operator itself, and then:
+ &hellip;and that's it! The operator will take care of applying the changes
```

### co-edited: `deploying-operators`

```diff
- ## Deploying Operators
- The most common way to deploy an Operator is to add the
+ ## Deploying operators
+ The most common way to deploy an operator is to add the
```

### co-edited: `motivation`

```diff
- The Operator pattern aims to capture the key aim of a human operator who
- care of repeatable tasks. The Operator pattern captures how you can write
+ The _operator pattern_ aims to capture the key aim of a human operator who
+ care of repeatable tasks. The operator pattern captures how you can write
```

## k8s-8815230e4580c81be77234329797b6c926f1f0af-0

- page: `content/en/docs/setup/production-environment/tools/kubespray.md`
- commit message: Fixes grammatical errors in Kubespray setup doc (#29460)

### TRIGGER: `creating-a-cluster/15-meet-the-underlay-requirements`

```diff
- * **Ansible v2.9 and python-netaddr is installed on the machine that will run Ansible commands**
- * **Your ssh key must be copied** to all the servers part of your inventory
- * The **firewalls are not managed**, you'll need to implement your own rules the way you used to. in order to avoid any issue during deployment you should disable your firewall
- * If kubespray is ran from non-root user account, correct privilege escalation method should be configured in the target servers. Then the `ansible_become` flag or command parameters `--become` or `-b` should be specified
+ * **Ansible v2.9 and python-netaddr are installed on the machine that will run Ansible commands**
+ * **Your ssh key must be copied** to all the servers in your inventory
+ * **Firewalls are not managed by kubespray**. You'll need to implement appropriate rules as needed. You should disable your firewall in order to avoid any issues during deployment
+ * If kubespray is ran from a non-root user account, correct privilege escalation method should be configured in the target servers and the `ansible_become` flag or command parameters `--become` or `-b` should be specified
```

### co-edited: `creating-a-cluster/55-verify-the-deployment`

```diff
- Kubespray provides a way to verify inter-pod connectivity and DNS resolve with [Netchecker](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/netcheck.md). Netchecker ensures the netchecker-agents pods can resolve DNS requests and ping each over within the default namespace. Those pods mimic similar behavior of the rest of the workloads and serve as cluster health indicators.
+ Kubespray provides a way to verify inter-pod connectivity and DNS resolve with [Netchecker](https://github.com/kubernetes-sigs/kubespray/blob/master/docs/netcheck.md). Netchecker ensures the netchecker-agents pods can resolve DNS requests and ping each over within the default namespace. Those pods mimic similar behavior as the rest of the workloads and serve as cluster health indicators.
```

## k8s-8890ac366889735a5fc433494bb0bcecfef99ba3-0

- page: `content/en/docs/concepts/workloads/controllers/deployment.md`
- commit message: Remove the --record flag in https://kubernetes.io/docs/concepts/workloads/controllers/deployment.md

### TRIGGER: `rolling-back-a-deployment/checking-rollout-history-of-a-deployment`

```diff
-     1           kubectl apply --filename=https://k8s.io/examples/controllers/nginx-deployment.yaml --record=true
-     2           kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
-     3           kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161 --record=true
-     * Append the `--record` flag to save the `kubectl` command that is making changes to the resource.
-       Annotations:  kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
+     1           kubectl apply --filename=https://k8s.io/examples/controllers/nginx-deployment.yaml
+     2           kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
+     3           kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161
+       Annotations:  kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
```

### co-edited: `rolling-back-a-deployment`

```diff
-     kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161 --record=true
+     kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.161 
```

### co-edited: `rolling-back-a-deployment/rolling-back-to-a-previous-revision`

```diff
-                             kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1 --record=true
+                             kubernetes.io/change-cause=kubectl set image deployment.v1.apps/nginx-deployment nginx=nginx:1.16.1
```

## k8s-8b2ecd55ececcba0ddf4a7f23314119962212ab4-0

- page: `content/en/docs/contribute/generate-ref-docs/kubernetes-api.md`
- commit message: Fixed errors in instructions for generating ref docs

### TRIGGER: `generating-the-api-reference-docs/setting-build-variables`

```diff
- * Set `WEB_ROOT` to `<web-base>`.
-   For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
- export WEB_ROOT=$(GOPATH)/src/github.com/<your-username>/website
- export K8S_RELEASE=1.17
+ * Set `K8S_WEBROOT` to `<web-base>`.
+   For example, if you want to build docs for Kubernetes 1.17.0, set `K8S_RELEASE` to 1.17.0.
+ export K8S_WEBROOT=$(GOPATH)/src/github.com/<your-username>/website
+ export K8S_RELEASE=1.17.0
```

### co-edited: `generating-the-api-reference-docs/building-the-api-reference-docs`

```diff
- [ -e "<rdocs-base>/gen-apidocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
- [ -e "<rdocs-base>/gen-apidocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
+ [ -e "<rdocs-base>/gen-apidocs/build/index.html" ] && echo "index.html built" || echo "no index.html"
+ [ -e "<rdocs-base>/gen-apidocs/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```

## k8s-8c9e504d7530f902916c7f70c0221732a1636296-0

- page: `content/en/docs/concepts/workloads/pods/pod-topology-spread-constraints.md`
- commit message: clarify behavior of topo constraints

### TRIGGER: `spread-constraints-for-pods/api`

```diff
-   It's the maximum permitted difference between the number of matching Pods in
-   any two topology domains of a given topology type. It must be greater than
-   zero. Its semantics differs according to the value of `whenUnsatisfiable`:
-     topology and the global minimum.
+   It must be greater than zero. Its semantics differs according to the value of `whenUnsatisfiable`:
+     topology and the global minimum 
+     (the minimum number of pods that match the label selector in a topology domain. For example, if you have 3 zones with 0, 2 and 3 matching pods respectively, The global minimum is 0).
+ When a Pod defines more than one `topologySpreadConstraint`, those constraints are ANDed: The kube-scheduler looks for a node for the incoming Pod that satisfies all the constraints.
```

### co-edited: `known-limitations`

```diff
- - Scaling down a Deployment may result in imbalanced Pods distribution.
+ - There's no guarantee that the constraints remain satisfied when Pods are removed. For example, scaling down a Deployment may result in imbalanced Pods distribution. 
+ You can use [Descheduler](https://github.com/kubernetes-sigs/descheduler) to rebalance the Pods distribution.
```

## k8s-8de202cfa1e923fbb89ecaf9ea92481754a08026-0

- page: `content/en/docs/contribute/style/style-guide.md`
- commit message: update style guide (insensitive words)

### TRIGGER: `documentation-formatting-standards/use-angle-brackets-for-placeholders`

```diff
- represents.
- 1. Display information about a pod:
+ represents, for example:
+ Display information about a pod:
+ ```shell
+ ```
```

### co-edited: `code-snippet-formatting/separate-commands-from-output`

```diff
+ ```shell
+ ```
+ ```console
+ ```
```

### co-edited: `shortcodes`

```diff
+    ```none
```

## k8s-8fea26ecba1d87c86d5a5cbd83c0b87568ac0a9c-0

- page: `content/en/docs/tasks/configure-pod-container/configure-service-account.md`
- commit message: Add Code blocks in configure-service-account.md

### TRIGGER: `add-imagepullsecrets-to-a-service-account/add-image-pull-secret-to-service-account`

```diff
+ ```yaml
+ ```yaml
```

### co-edited: `manually-create-a-service-account-api-token`

```diff
```

### co-edited: `service-account-token-volume-projection`

```diff
- token available to the pod at a configurable file path, and refresh the token as it approaches expiration. Kubelet proactively rotates the token if it is older than 80% of its total TTL, or if the token is older than 24 hours.
+ token available to the pod at a configurable file path, and refresh the token as it approaches expiration.
+ The kubelet proactively rotates the token if it is older than 80% of its total TTL, or if the token is older than 24 hours.
```

### co-edited: `use-multiple-service-accounts`

```diff
+ ```yaml
```

## k8s-94b2004b820efafeea17bdd8a5e190f5501a07bb-0

- page: `content/en/docs/tasks/configure-pod-container/configure-runasusername.md`
- commit message: fix minor typo in configure-runasusername.md

### TRIGGER: `set-the-username-for-a-pod`

```diff
- To specify the username with which to execute the Pod's container processes, include the `securityContext` field ([PodSecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#podsecuritycontext-v1-core) in the Pod specification, and within it, the `windowsOptions` ([WindowsSecurityContextOptions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#windowssecuritycontextoptions-v1-core) field containing the `runAsUserName` field.
+ To specify the username with which to execute the Pod's container processes, include the `securityContext` field ([PodSecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#podsecuritycontext-v1-core)) in the Pod specification, and within it, the `windowsOptions` ([WindowsSecurityContextOptions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#windowssecuritycontextoptions-v1-core)) field containing the `runAsUserName` field.
```

### co-edited: `set-the-username-for-a-container`

```diff
- To specify the username with which to execute a Container's processes, include the `securityContext` field ([SecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#securitycontext-v1-core)) in the Container manifest, and within it, the `windowsOptions` ([WindowsSecurityContextOptions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#windowssecuritycontextoptions-v1-core) field containing the `runAsUserName` field.
+ To specify the username with which to execute a Container's processes, include the `securityContext` field ([SecurityContext](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#securitycontext-v1-core)) in the Container manifest, and within it, the `windowsOptions` ([WindowsSecurityContextOptions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#windowssecuritycontextoptions-v1-core)) field containing the `runAsUserName` field.
```

## k8s-975bd9e9b758153b9f41f3197f4a0b27b4fdf12a-0

- page: `content/en/docs/tasks/run-application/horizontal-pod-autoscale.md`
- commit message: Improvement: Remove Heapster content from HPA. (#29547)

### TRIGGER: `how-does-the-horizontal-pod-autoscaler-work`

```diff
- metrics-server, which needs to be launched separately. See
- [metrics-server](/docs/tasks/debug-application-cluster/resource-metrics-pipeline/#metrics-server)
- for instructions. The HorizontalPodAutoscaler can also fetch metrics directly from Heapster.
- {{< note >}}
- {{< feature-state state="deprecated" for_k8s_version="v1.11" >}}
- Fetching metrics from Heapster is deprecated as of Kubernetes 1.11.
- {{< /note >}}
+ metrics-server, which needs to be launched separately. For more information about resource metrics, see [Metrics Server](/docs/tasks/debug-application-cluster/resource-metrics-pipeline/#metrics-server).
```

### co-edited: `support-for-metrics-apis`

```diff
- * The `--horizontal-pod-autoscaler-use-rest-clients` is `true` or unset.  Setting this to false switches to Heapster-based autoscaling, which is deprecated.
```

## k8s-9ba92ac6fc2167ec835750ec2a6ce573d20cdc2e-0

- page: `content/en/docs/concepts/extend-kubernetes/api-extension/custom-resources.md`
- commit message: Tweak custom resources concept

### TRIGGER: `should-i-use-a-configmap-or-a-custom-resource`

```diff
- ## Should I use a configMap or a custom resource?
- * There is an existing, well-documented config file format, such as a `mysql.cnf` or `pom.xml`.
- * You want to put the entire config file into one key of a configMap.
- * The main use of the config file is for a program running in a Pod on your cluster to consume the file to configure itself.
- Use a [secret](/docs/concepts/configuration/secret/) for sensitive data, which is similar to a configMap but more secure.
+ ## Should I use a ConfigMap or a custom resource?
+ * There is an existing, well-documented configuration file format, such as a `mysql.cnf` or `pom.xml`.
+ * You want to put the entire configuration into one key of a ConfigMap.
+ * The main use of the configuration file is for a program running in a Pod on your cluster to consume the file to configure itself.
+ Use a {{< glossary_tooltip text="Secret" term_id="secret" >}} for sensitive data, which is similar to a ConfigMap but more secure.
```

### co-edited: `accessing-a-custom-resource`

```diff
- - The kubernetes dynamic client.
+ - The Kubernetes dynamic client.
```

### co-edited: `should-i-add-a-custom-resource-to-my-kubernetes-cluster`

```diff
- ## Should I add a custom resource to my Kubernetes Cluster?
+ ## Should I add a custom resource to my Kubernetes cluster?
```

## k8s-9c3e247397802227eceb040a084615aa1d722c7a-0

- page: `content/en/docs/tasks/manage-gpus/scheduling-gpus.md`
- commit message: Omit vendor install docs from scheduling task

### TRIGGER: `_intro`

```diff
- Kubernetes includes **experimental** support for managing AMD and NVIDIA GPUs
- This page describes how users can consume GPUs across different Kubernetes versions
- and the current limitations.
+ Kubernetes includes **experimental** support for managing GPUs
+ This page describes how users can consume GPUs, and outlines
+ some of the limitations in the implementation.
```

### co-edited: `clusters-containing-different-types-of-gpus`

```diff
- kubectl label nodes <node-with-k80> accelerator=nvidia-tesla-k80
- kubectl label nodes <node-with-p100> accelerator=nvidia-tesla-p100
+ kubectl label nodes node1 accelerator=example-gpu-x100
+ kubectl label nodes node2 accelerator=other-gpu-k915
+ That label key `accelerator` is just an example; you can use
+ a different label key if you prefer.
```

## k8s-9f3aead0b609dcad6ef55ca98f147c0ce3e4b515-0

- page: `content/en/docs/contribute/participate/roles-and-responsibilities.md`
- commit message: Reword in sig-docs contributor roles

### TRIGGER: `reviewers`

```diff
- feedback, you must address reviewer feedback. Reviewers are members of the
+ feedback, the PR author must address reviewer feedback. Reviewers are members of the
```

### co-edited: `approvers/approving-pull-requests`

```diff
-   [contribution guidelines](/docs/contribute/style/content-guide/#contributing-content).
+   [documentation content guide](/docs/contribute/style/content-guide/).
```

## k8s-a22aa8fd4feec091e736bca12b2f8776ade0ac94-0

- page: `content/en/docs/tasks/network/validate-dual-stack.md`
- commit message: Make minor changes on en/docs/tasks/network/validate-dual-stack

### TRIGGER: `validate-addressing/validate-node-addressing`

```diff
- Validate that the node has an IPv4 and IPv6 interface detected (replace node name with a valid node from the cluster. In this example the node name is k8s-linuxpool1-34450317-0):
- kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s \n" .type .address}}{{end}}'
+ Validate that the node has an IPv4 and IPv6 interface detected. Replace node name with a valid node from the cluster. In this example the node name is `k8s-linuxpool1-34450317-0`:
+ kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s\n" .type .address}}{{end}}'
```

### co-edited: `validate-addressing/validate-pod-addressing`

```diff
- Validate that a Pod has an IPv4 and IPv6 address assigned. (replace the Pod name with a valid Pod in your cluster. In this example the Pod name is pod01)
- kubectl get pods pod01 -o go-template --template='{{range .status.podIPs}}{{printf "%s \n" .ip}}{{end}}'
+ Validate that a Pod has an IPv4 and IPv6 address assigned. Replace the Pod name with a valid Pod in your cluster. In this example the Pod name is `pod01`:
+ kubectl get pods pod01 -o go-template --template='{{range .status.podIPs}}{{printf "%s\n" .ip}}{{end}}'
```

## k8s-a7d02c45aef72470f3c3c8a5574ef1172cd1e03c-0

- page: `content/en/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins.md`
- commit message: Remove kubelet flags that are no longer available.

### TRIGGER: `network-plugin-requirements`

```diff
- Besides providing the [`NetworkPlugin` interface](https://github.com/kubernetes/kubernetes/tree/{{< param "fullversion" >}}/pkg/kubelet/dockershim/network/plugins.go) to configure and clean up pod networking, the plugin may also need specific support for kube-proxy.  The iptables proxy obviously depends on iptables, and the plugin may need to ensure that container traffic is made available to iptables.  For example, if the plugin connects containers to a Linux bridge, the plugin must set the `net/bridge/bridge-nf-call-iptables` sysctl to `1` to ensure that the iptables proxy functions correctly.  If the plugin does not use a Linux bridge (but instead something like Open vSwitch or some other mechanism) it should ensure container traffic is appropriately routed for the proxy.
- By default if no kubelet network plugin is specified, the `noop` plugin is used, which sets `net/bridge/bridge-nf-call-iptables=1` to ensure simple configurations (like Docker with a bridge) work correctly with the iptables proxy.
+ For plugin developers and users who regularly build or deploy Kubernetes, the plugin may also need specific configuration to support kube-proxy.
+ The iptables proxy depends on iptables, and the plugin may need to ensure that container traffic is made available to iptables.
+ For example, if the plugin connects containers to a Linux bridge, the plugin must set the `net/bridge/bridge-nf-call-iptables` sysctl to `1` to ensure that the iptables proxy functions correctly.
+ If the plugin does not use a Linux bridge, but uses something like Open vSwitch or some other mechanism instead, it should ensure container traffic is appropriately routed for the proxy.
+ By default, if no kubelet network plugin is specified, the `noop` plugin is used, which sets `net/bridge/bridge-nf-call-iptables=1` to ensure simple configurations (like Docker with a bridge) work correctly with the iptables proxy.
```

### co-edited: `network-plugin-requirements/cni/support-hostport`

```diff
- #### Support hostPort
+ ### Support hostPort
```

### co-edited: `network-plugin-requirements/cni/support-traffic-shaping`

```diff
- #### Support traffic shaping
+ ### Support traffic shaping
```

## k8s-b1f370dd13a6b9e12ca12394393497c5528c7c8d-0

- page: `content/en/docs/setup/production-environment/windows/intro-windows-in-kubernetes.md`
- commit message: Fix some spell checking

### TRIGGER: `supported-functionality-and-limitations/limitations/compute-compute-limitations/memory-reservations-and-handling`

```diff
- * An additional flag to set the priority of the kubelet process is availabe on the Windows nodes called `--windows-priorityclass`. This flag allows kubelet process to get more CPU time slices when compared to other processes running on the Windows host. More information on the allowable values and their meaning is available at [Windows Priority Classes](https://docs.microsoft.com/en-us/windows/win32/procthread/scheduling-priorities#priority-class). In order for kubelet to always have enough CPU cycles it is recommended to set this flag to `ABOVE_NORMAL_PRIORITY_CLASS` and above
+ * An additional flag to set the priority of the kubelet process is available on the Windows nodes called `--windows-priorityclass`. This flag allows kubelet process to get more CPU time slices when compared to other processes running on the Windows host. More information on the allowable values and their meaning is available at [Windows Priority Classes](https://docs.microsoft.com/en-us/windows/win32/procthread/scheduling-priorities#priority-class). In order for kubelet to always have enough CPU cycles it is recommended to set this flag to `ABOVE_NORMAL_PRIORITY_CLASS` and above
```

### co-edited: `whats-next/hyper-v-isolation`

```diff
- Hyper-V isolation is requried to enable the following use cases for Windows containers in Kubernetes:
+ Hyper-V isolation is required to enable the following use cases for Windows containers in Kubernetes:
```

## k8s-b68cfbd60acbba341277b4e89bd8804d48684dee-0

- page: `content/en/docs/tasks/administer-cluster/ip-masq-agent.md`
- commit message: Fix the ip-masq-agent page

### TRIGGER: `create-an-ip-masq-agent`

```diff
- `
- `
- `
- kubectl label nodes my-node beta.kubernetes.io/masq-agent-ds-ready=true
- `
- It is important that the file is called config since, by default, that will be used as the key for lookup by the ip-masq-agent:
- This will update a file located at */etc/config/ip-masq-agent* which is periodically checked every *resyncInterval* and applied to the cluster node.
- By default, the link local range (169.254.0.0/16) is also handled by the ip-masq agent, which sets up the appropriate iptables rules.  To have the ip-masq-agent ignore link local, you can set *masqLinkLocal*  to true in the config map.
+ ```shell
+ ```shell
+ kubectl label nodes my-node node.kubernetes.io/masq-agent-ds-ready=true
+ It is important that the file is called config since, by default, that will be used as the key for lookup by the `ip-masq-agent`:
+ ```yaml
+ ```shell
+ This will update a file located at `/etc/config/ip-masq-agent` which is periodically checked every `resyncInterval` and applied to the cluster node.
+ ```shell
+ ```none
+ By default, the link local range (169.254.0.0/16) is also handled by the ip-masq agent, which sets up the appropriate iptables rules.  To have the ip-masq-agent ignore link local, you can set `masqLinkLocal` to true in the ConfigMap.
+ ```yaml
```

### co-edited: `_intro`

```diff
- This page shows how to configure and enable the ip-masq-agent.
+ This page shows how to configure and enable the `ip-masq-agent`.
```

### co-edited: `ip-masquerade-agent-user-guide`

```diff
- The ip-masq-agent configures iptables rules to hide a pod's IP address behind the cluster node's IP address. This is typically done when sending traffic to destinations outside the cluster's pod [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) range.
+ The `ip-masq-agent` configures iptables rules to hide a pod's IP address behind the cluster node's IP address. This is typically done when sending traffic to destinations outside the cluster's pod [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) range.
```

### co-edited: `ip-masquerade-agent-user-guide/key-terms`

```diff
- *   **NAT (Network Address Translation)**
- *   **Masquerading**
- *   **CIDR (Classless Inter-Domain Routing)**
- *   **Link Local**
- *   **nonMasqueradeCIDRs:** A list of strings in [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation that specify the non-masquerade ranges.
- *   **masqLinkLocal:** A Boolean (true / false) which indicates whether to masquerade traffic to the link local prefix 169.254.0.0/16. False by default.
- *   **resyncInterval:** A time interval at which the agent attempts to reload config from disk. For example: '30s', where 's' means seconds, 'ms' means milliseconds, etc...
- By default, in GCE/Google Kubernetes Engine starting with Kubernetes version 1.7.0, if network policy is enabled or you are using a cluster CIDR not in the 10.0.0.0/8 range, the ip-masq-agent will run in your cluster.  If you are running in another environment, you can add the ip-masq-agent [DaemonSet](/docs/concepts/workloads/controllers/daemonset/) to your cluster:
+ * **NAT (Network Address Translation)**
+ * **Masquerading**
+ * **CIDR (Classless Inter-Domain Routing)**
+ * **Link Local**
+ * `nonMasqueradeCIDRs`: A list of strings in
+   [CIDR](https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing) notation that specify the non-masquerade ranges.
+ * `masqLinkLocal`: A Boolean (true/false) which indicates whether to masquerade traffic to the
+   link local prefix `169.254.0.0/16`. False by default.
+ * `resyncInterval`: A time interval at which the agent attempts to reload config from disk.
+   For example: '30s', where 's' means seconds, 'ms' means milliseconds.
+ ```shell
+ ```none
+ By default, in GCE/Google Kubernetes Engine, if network policy is enabled or
+ you are using a cluster CIDR not in the 10.0.0.0/8 range, the `ip-masq-agent`
+ will run in your cluster. If you are running in another environment,
+ you can add the `ip-masq-agent` [DaemonSet](/docs/concepts/workloads/controllers/daemonset/)
+ to your cluster.
```

## k8s-b7331def4c21bcab1dd592931f951fd09c204902-0

- page: `content/en/docs/tasks/debug-application-cluster/debug-application-introspection.md`
- commit message: Update samples to use containerd

### TRIGGER: `example-debugging-a-downunreachable-node`

```diff
- kubernetes-node-861h     NotReady     <none>    1h      v1.13.0
- kubernetes-node-bols     Ready        <none>    1h      v1.13.0
- kubernetes-node-st6x     Ready        <none>    1h      v1.13.0
- kubernetes-node-unaj     Ready        <none>    1h      v1.13.0
- kubectl describe node kubernetes-node-861h
- Name:			kubernetes-node-861h
- Role
- Labels:		 kubernetes.io/arch=amd64
-            kubernetes.io/hostname=kubernetes-node-861h
- Annotations:        node.alpha.kubernetes.io/ttl=0
-                     volumes.kubernetes.io/controller-managed-attach-detach=true
- Taints:             <none>
- CreationTimestamp:	Mon, 04 Sep 2017 17:13:23 +0800
- Phase:
-   Type		Status		LastHeartbeatTime			LastTransitionTime			Reason					Message
-   ----    ------    -----------------     ------------------      ------          -------
-   OutOfDisk             Unknown         Fri, 08 Sep 2017 16:04:28 +0800         Fri, 08 Sep 2017 16:20:58 +0800         NodeStatusUnknown       Kubelet stopped posting node status.
-   MemoryPressure        Unknown         Fri, 08 Sep 2017 16:04:28 +0800         Fri, 08 Sep 2017 16:20:58 +0800         NodeStatusUnknown       Kubelet stopped posting node status.
-   DiskPressure          Unknown         Fri, 08 Sep 2017 16:04:28 +0800         Fri, 08 Sep 2017 16:20:58 +0800         NodeStatusUnknown       Kubelet stopped posting node status.
-   Ready                 Unknown         Fri, 08 Sep 2017 16:04:28 +0800         Fri, 08 Sep 2017 16:20:58 +0800         NodeStatusUnknown       Kubelet stopped posting node status.
- Addresses:	10.240.115.55,104.197.0.26
-  cpu:           2
-  hugePages:     0
-  memory:        4046788Ki
-  pods:          110
-  cpu:           1500m
-  hugePages:     0
-  memory:        1479263Ki
-  pods:          110
-  Machine ID:                    8e025a21a4254e11b028584d9d8b12c4
-  System UUID:                   349075D1-D169-4F25-9F2A-E886850C47E3
-  Boot ID:                       5cd18b37-c5bd-4658-94e0-e436d3f110e0
-  Kernel Version:                4.4.0-31-generic
-  OS Image:                      Debian GNU/Linux 8 (jessie)
-  Operating System:              linux
-  Architecture:                  amd64
-  Container Runtime Version:     docker://1.12.5
-  Kubelet Version:               v1.6.9+a3d1dfa6f4335
-  Kube-Proxy Version:            v1.6.9+a3d1dfa6f4335
- ExternalID:                     15233045891481496305
- Non-terminated Pods:            (9 in total)
-   Namespace                     Name                                            CPU Requests    CPU Limits      Memory Requests Memory Limits
-   ---------                     ----                                            ------------    ----------      --------------- -------------
- ......
-   CPU Requests  CPU Limits      Memory Requests         Memory Limits
-   ------------  ----------      ---------------         -------------
-   900m (60%)    2200m (146%)    1009286400 (66%)        5681286400 (375%)
- Events:         <none>
- kubectl get node kubernetes-node-861h -o yaml
-   creationTimestamp: 2015-07-10T21:32:29Z
-     kubernetes.io/hostname: kubernetes-node-861h
-   name: kubernetes-node-861h
-   resourceVersion: "757"
-   uid: 2a69374e-274b-11e5-a234-42010af0d969
- spec:
-   externalID: "15233045891481496305"
-   podCIDR: 10.244.0.0/24
-   providerID: gce://striped-torus-760/us-central1-b/kubernetes-node-861h
-   - address: 10.240.115.55
-   - address: 104.197.0.26
-     type: ExternalIP
-     cpu: "1"
-     memory: 3800808Ki
-     pods: "100"
-   - lastHeartbeatTime: 2015-07-10T21:34:32Z
-     lastTransitionTime: 2015-07-10T21:35:15Z
-     reason: Kubelet stopped posting node status.
-     status: Unknown
-     bootID: 4e316776-b40d-4f78-a4ea-ab0d73390897
-     containerRuntimeVersion: docker://Unknown
-     kernelVersion: 3.16.0-0.bpo.4-amd64
-     kubeProxyVersion: v0.21.1-185-gffc5a86098dc01
-     kubeletVersion: v0.21.1-185-gffc5a86098dc01
-     machineID: ""
-     osImage: Debian GNU/Linux 7 (wheezy)
-     systemUUID: ABE5F6B4-D44B-108B-C46A-24CCE16C8B6E
+ kube-worker-1            NotReady     <none>    1h      v1.23.3
+ kubernetes-node-bols     Ready        <none>    1h      v1.23.3
+ kubernetes-node-st6x     Ready        <none>    1h      v1.23.3
+ kubernetes-node-unaj     Ready        <none>    1h      v1.23.3
+ kubectl describe node kube-worker-1
+ Name:               kube-worker-1
+ Roles:              <none>
+ Labels:             beta.kubernetes.io/arch=amd64
+                     beta.kubernetes.io/os=linux
+                     kubernetes.io/arch=amd64
+                     kubernetes.io/hostname=kube-worker-1
+ Annotations:        kubeadm.alpha.kubernetes.io/cri-socket: /run/containerd/containerd.sock
+                     node.alpha.kubernetes.io/ttl: 0
+                     volumes.kubernetes.io/controller-managed-attach-detach: true
+ CreationTimestamp:  Thu, 17 Feb 2022 16:46:30 -0500
+ Taints:             node.kubernetes.io/unreachable:NoExecute
+                     node.kubernetes.io/unreachable:NoSchedule
+ Unschedulable:      false
+ Lease:
+   HolderIdentity:  kube-worker-1
+   AcquireTime:     <unset>
+   RenewTime:       Thu, 17 Feb 2022 17:13:09 -0500
+   Type                 Status    LastHeartbeatTime                 LastTransitionTime                Reason              Message
+   ----                 ------    -----------------                 ------------------                ------              -------
+   NetworkUnavailable   False     Thu, 17 Feb 2022 17:09:13 -0500   Thu, 17 Feb 2022 17:09:13 -0500   WeaveIsUp           Weave pod has set this
+   MemoryPressure       Unknown   Thu, 17 Feb 2022 17:12:40 -0500   Thu, 17 Feb 2022 17:13:52 -0500   NodeStatusUnknown   Kubelet stopped posting node status.
+   DiskPressure         Unknown   Thu, 17 Feb 2022 17:12:40 -0500   Thu, 17 Feb 2022 17:13:52 -0500   NodeStatusUnknown   Kubelet stopped posting node status.
+   PIDPressure          Unknown   Thu, 17 Feb 2022 17:12:40 -0500   Thu, 17 Feb 2022 17:13:52 -0500   NodeStatusUnknown   Kubelet stopped posting node status.
+   Ready                Unknown   Thu, 17 Feb 2022 17:12:40 -0500   Thu, 17 Feb 2022 17:13:52 -0500   NodeStatusUnknown   Kubelet stopped posting node status.
+ Addresses:
+   InternalIP:  192.168.0.113
+   Hostname:    kube-worker-1
+   cpu:                2
+   ephemeral-storage:  15372232Ki
+   hugepages-2Mi:      0
+   memory:             2025188Ki
+   pods:               110
+   cpu:                2
+   ephemeral-storage:  14167048988
+   hugepages-2Mi:      0
+   memory:             1922788Ki
+   pods:               110
+   Machine ID:                 9384e2927f544209b5d7b67474bbf92b
+   System UUID:                aa829ca9-73d7-064d-9019-df07404ad448
+   Boot ID:                    5a295a03-aaca-4340-af20-1327fa5dab5c
+   Kernel Version:             5.13.0-28-generic
+   OS Image:                   Ubuntu 21.10
+   Operating System:           linux
+   Architecture:               amd64
+   Container Runtime Version:  containerd://1.5.9
+   Kubelet Version:            v1.23.3
+   Kube-Proxy Version:         v1.23.3
+ Non-terminated Pods:          (4 in total)
+   Namespace                   Name                                 CPU Requests  CPU Limits  Memory Requests  Memory Limits  Age
+   ---------                   ----                                 ------------  ----------  ---------------  -------------  ---
+   default                     nginx-deployment-67d4bdd6f5-cx2nz    500m (25%)    500m (25%)  128Mi (6%)       128Mi (6%)     23m
+   default                     nginx-deployment-67d4bdd6f5-w6kd7    500m (25%)    500m (25%)  128Mi (6%)       128Mi (6%)     23m
+   kube-system                 kube-proxy-dnxbz                     0 (0%)        0 (0%)      0 (0%)           0 (0%)         28m
+   kube-system                 weave-net-gjxxp                      100m (5%)     0 (0%)      200Mi (10%)      0 (0%)         28m
+   Resource           Requests     Limits
+   --------           --------     ------
+   cpu                1100m (55%)  1 (50%)
+   memory             456Mi (24%)  256Mi (13%)
+   ephemeral-storage  0 (0%)       0 (0%)
+   hugepages-2Mi      0 (0%)       0 (0%)
+ Events:
+ ...
+ kubectl get node kube-worker-1 -o yaml
+   annotations:
+     kubeadm.alpha.kubernetes.io/cri-socket: /run/containerd/containerd.sock
+     node.alpha.kubernetes.io/ttl: "0"
+     volumes.kubernetes.io/controller-managed-attach-detach: "true"
+   creationTimestamp: "2022-02-17T21:46:30Z"
+     beta.kubernetes.io/arch: amd64
+     beta.kubernetes.io/os: linux
+     kubernetes.io/arch: amd64
+     kubernetes.io/hostname: kube-worker-1
+     kubernetes.io/os: linux
+   name: kube-worker-1
+   resourceVersion: "4026"
+   uid: 98efe7cb-2978-4a0b-842a-1a7bf12c05f8
+ spec: {}
+   - address: 192.168.0.113
+   - address: kube-worker-1
+     type: Hostname
+   allocatable:
+     cpu: "2"
+     ephemeral-storage: "14167048988"
+     hugepages-2Mi: "0"
+     memory: 1922788Ki
+     pods: "110"
+     cpu: "2"
+     ephemeral-storage: 15372232Ki
+     hugepages-2Mi: "0"
+     memory: 2025188Ki
+     pods: "110"
+   - lastHeartbeatTime: "2022-02-17T22:20:32Z"
+     lastTransitionTime: "2022-02-17T22:20:32Z"
+     message: Weave pod has set this
+     reason: WeaveIsUp
+     status: "False"
+     type: NetworkUnavailable
+   - lastHeartbeatTime: "2022-02-17T22:20:15Z"
+     lastTransitionTime: "2022-02-17T22:13:25Z"
+     message: kubelet has sufficient memory available
+     reason: KubeletHasSufficientMemory
+     status: "False"
+     type: MemoryPressure
+   - lastHeartbeatTime: "2022-02-17T22:20:15Z"
+     lastTransitionTime: "2022-02-17T22:13:25Z"
+     message: kubelet has no disk pressure
+     reason: KubeletHasNoDiskPressure
+     status: "False"
+     type: DiskPressure
+   - lastHeartbeatTime: "2022-02-17T22:20:15Z"
+     lastTransitionTime: "2022-02-17T22:13:25Z"
+     message: kubelet has sufficient PID available
+     reason: KubeletHasSufficientPID
+     status: "False"
+     type: PIDPressure
+   - lastHeartbeatTime: "2022-02-17T22:20:15Z"
+     lastTransitionTime: "2022-02-17T22:15:15Z"
+     message: kubelet is posting ready status. AppArmor enabled
+     reason: KubeletReady
+     status: "True"
+   daemonEndpoints:
+     kubeletEndpoint:
+       Port: 10250
+     architecture: amd64
+     bootID: 22333234-7a6b-44d4-9ce1-67e31dc7e369
+     containerRuntimeVersion: containerd://1.5.9
+     kernelVersion: 5.13.0-28-generic
+     kubeProxyVersion: v1.23.3
+     kubeletVersion: v1.23.3
+     machineID: 9384e2927f544209b5d7b67474bbf92b
+     operatingSystem: linux
+     osImage: Ubuntu 21.10
+     systemUUID: aa829ca9-73d7-064d-9019-df07404ad448
```

### co-edited: `using-kubectl-describe-pod-to-fetch-details-about-pods`

```diff
- NAME                                READY     STATUS    RESTARTS   AGE
- nginx-deployment-1006230814-6winp   1/1       Running   0          11s
- nginx-deployment-1006230814-fmgu3   1/1       Running   0          11s
- kubectl describe pod nginx-deployment-1006230814-6winp
- Name:		nginx-deployment-1006230814-6winp
- Namespace:	default
- Node:		kubernetes-node-wul5/10.240.0.9
- Start Time:	Thu, 24 Mar 2016 01:39:49 +0000
- Labels:		app=nginx,pod-template-hash=1006230814
- Annotations:    kubernetes.io/created-by={"kind":"SerializedReference","apiVersion":"v1","reference":{"kind":"ReplicaSet","namespace":"default","name":"nginx-deployment-1956810328","uid":"14e607e7-8ba1-11e7-b5cb-fa16" ...
- Status:		Running
- IP:		10.244.0.6
- Controllers:	ReplicaSet/nginx-deployment-1006230814
-     Container ID:	docker://90315cc9f513c724e9957a4788d3e625a078de84750f244a40f97ae355eb1149
-     Image:		nginx
-     Image ID:		docker://6f62f48c4e55d700cf3eb1b5e33fa051802986b77b874cc351cce539e5163707
-     Port:		80/TCP
-     QoS Tier:
-       cpu:	Guaranteed
-       memory:	Guaranteed
-       cpu:	500m
-       memory:	128Mi
-       memory:		128Mi
-       cpu:		500m
-     State:		Running
-       Started:		Thu, 24 Mar 2016 01:39:51 +0000
-     Ready:		True
-     Restart Count:	0
-     Environment:        <none>
-       /var/run/secrets/kubernetes.io/serviceaccount from default-token-5kdvl (ro)
-   Type          Status
-   Initialized   True
-   Ready         True
-   PodScheduled  True
-   default-token-4bcbi:
-     Type:	Secret (a volume populated by a Secret)
-     SecretName:	default-token-4bcbi
-     Optional:   false
- QoS Class:      Guaranteed
- Node-Selectors: <none>
- Tolerations:    <none>
-   FirstSeen	LastSeen	Count	From					SubobjectPath		Type		Reason		Message
-   ---------	--------	-----	----					-------------		--------	------		-------
-   54s		54s		1	{default-scheduler }						Normal		Scheduled	Successfully assigned nginx-deployment-1006230814-6winp to kubernetes-node-wul5
-   54s		54s		1	{kubelet kubernetes-node-wul5}	spec.containers{nginx}	Normal		Pulling		pulling image "nginx"
-   53s		53s		1	{kubelet kubernetes-node-wul5}	spec.containers{nginx}	Normal		Pulled		Successfully pulled image "nginx"
-   53s		53s		1	{kubelet kubernetes-node-wul5}	spec.containers{nginx}	Normal		Created		Created container with docker id 90315cc9f513
-   53s		53s		1	{kubelet kubernetes-node-wul5}	spec.containers{nginx}	Normal		Started		Started container with docker id 90315cc9f513
+ NAME                                READY   STATUS    RESTARTS   AGE
+ nginx-deployment-67d4bdd6f5-cx2nz   1/1     Running   0          13s
+ nginx-deployment-67d4bdd6f5-w6kd7   1/1     Running   0          13s
+ kubectl describe pod nginx-deployment-67d4bdd6f5-w6kd7
+ Name:         nginx-deployment-67d4bdd6f5-w6kd7
+ Namespace:    default
+ Priority:     0
+ Node:         kube-worker-1/192.168.0.113
+ Start Time:   Thu, 17 Feb 2022 16:51:01 -0500
+ Labels:       app=nginx
+               pod-template-hash=67d4bdd6f5
+ Annotations:  <none>
+ Status:       Running
+ IP:           10.88.0.3
+ IPs:
+   IP:           10.88.0.3
+   IP:           2001:db8::1
+ Controlled By:  ReplicaSet/nginx-deployment-67d4bdd6f5
+     Container ID:   containerd://5403af59a2b46ee5a23fb0ae4b1e077f7ca5c5fb7af16e1ab21c00e0e616462a
+     Image:          nginx
+     Image ID:       docker.io/library/nginx@sha256:2834dc507516af02784808c5f48b7cbe38b8ed5d0f4837f16e78d00deb7e7767
+     Port:           80/TCP
+     Host Port:      0/TCP
+     State:          Running
+       Started:      Thu, 17 Feb 2022 16:51:05 -0500
+     Ready:          True
+     Restart Count:  0
+       cpu:     500m
+       memory:  128Mi
+       cpu:        500m
+       memory:     128Mi
+     Environment:  <none>
+       /var/run/secrets/kubernetes.io/serviceaccount from kube-api-access-bgsgp (ro)
+   Type              Status
+   Initialized       True 
+   Ready             True 
+   ContainersReady   True 
+   PodScheduled      True 
+   kube-api-access-bgsgp:
+     Type:                    Projected (a volume that contains injected data from multiple sources)
+     TokenExpirationSeconds:  3607
+     ConfigMapName:           kube-root-ca.crt
+     ConfigMapOptional:       <nil>
+     DownwardAPI:             true
+ QoS Class:                   Guaranteed
+ Node-Selectors:              <none>
+ Tolerations:                 node.kubernetes.io/not-ready:NoExecute op=Exists for 300s
+                              node.kubernetes.io/unreachable:NoExecute op=Exists for 300s
+   Type    Reason     Age   From               Message
+   ----    ------     ----  ----               -------
+   Normal  Scheduled  34s   default-scheduler  Successfully assigned default/nginx-deployment-67d4bdd6f5-w6kd7 to kube-worker-1
+   Normal  Pulling    31s   kubelet            Pulling image "nginx"
+   Normal  Pulled     30s   kubelet            Successfully pulled image "nginx" in 1.146417389s
+   Normal  Created    30s   kubelet            Created container nginx
+   Normal  Started    30s   kubelet            Started container nginx
```

## k8s-b9f9f71889e4680017fcd33c7d4ddf68a1d64298-0

- page: `content/en/docs/concepts/security/pod-security-standards.md`
- commit message: Remove "defalut" from the baseline policy name

### TRIGGER: `policy-types`

```diff
- - **_Baseline/Default_** - Minimally restrictive policy while preventing known privilege
+ - **_Baseline_** - Minimally restrictive policy while preventing known privilege
```

### co-edited: `policies/restricted`

```diff
- 			<td colspan="2"><em>Everything from the default profile.</em></td>
+ 			<td colspan="2"><em>Everything from the baseline profile.</em></td>
```

## k8s-c069b4df7de0edb70727e0913636910885e5b43e-0

- page: `content/en/docs/reference/access-authn-authz/node.md`
- commit message: Remove & clean up outdated information about Node authorization

### TRIGGER: `migration-considerations/kubelets-outside-the-systemnodes-group`

```diff
- Kubelets outside the `system:nodes` group would not be authorized by the `Node` authorization mode,
- and would need to continue to be authorized via whatever mechanism currently authorizes them.
+ Kubelets outside the `system:nodes` group would not be authorized by the `Node`
+ authorization mode, and would need to continue to be authorized via whatever
+ mechanism currently authorizes them.
```

### co-edited: `_intro`

```diff
- Node authorization is a special-purpose authorization mode that specifically authorizes API requests made by kubelets.
+ Node authorization is a special-purpose authorization mode that specifically
+ authorizes API requests made by kubelets.
```

## k8s-c8ecc085d0941c1affa7e612d8dca1be18467346-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/kustomization.md`
- commit message: update deprecated fields in kustomization documentation

### TRIGGER: `overview-of-kustomize/setting-cross-cutting-fields`

```diff
- commonLabels:
+   - pairs:
+     includeSelectors: true 
```

### co-edited: `how-to-applyviewdelete-objects-using-kustomize`

```diff
- commonLabels:
+   - pairs:
+     includeSelectors: true 
```

## k8s-c93f0966c4683643dccb922f708d4c142554f0e1-0

- page: `content/en/docs/concepts/workloads/controllers/deployment.md`
- commit message: make deployment status behaviour more descriptive

### TRIGGER: `deployment-status/complete-deployment`

```diff
+ When the rollout becomes “complete”, the Deployment controller sets a condition with the following
+ attributes to the Deployment's `.status.conditions`:
+ * `type: Progressing`
+ * `status: "True"`
+ * `reason: NewReplicaSetAvailable`
+ This `Progressing` condition will retain a status value of `"True"` until a new rollout
+ is initiated. The condition holds even when availability of replicas changes (which
+ does instead affect the `Available` condition).
```

### co-edited: `deployment-status/progressing-deployment`

```diff
+ When the rollout becomes “progressing”, the Deployment controller adds a condition with the following
+ attributes to the Deployment's `.status.conditions`:
+ * `type: Progressing`
+ * `status: "True"`
+ * `reason: NewReplicaSetCreated` | `reason: FoundNewReplicaSet` | `reason: ReplicaSetUpdated`
```

### co-edited: `writing-a-deployment-spec/progress-deadline-seconds`

```diff
- [failed progressing](#failed-deployment) - surfaced as a condition with `Type=Progressing`, `Status=False`.
- and `Reason=ProgressDeadlineExceeded` in the status of the resource. The Deployment controller will keep
+ [failed progressing](#failed-deployment) - surfaced as a condition with `type: Progressing`, `status: "False"`.
+ and `reason: ProgressDeadlineExceeded` in the status of the resource. The Deployment controller will keep
```

## k8s-d39b19af447d7b928ad52f0f7f50e46fd51ad9c9-0

- page: `content/en/docs/tasks/configure-pod-container/share-process-namespace.md`
- commit message: Tweak the share process namespace page

### TRIGGER: `configure-a-pod`

```diff
- Process Namespace Sharing is enabled using the `shareProcessNamespace` field of
- `v1.PodSpec`. For example:
-     If you don't see a command prompt, try pressing enter.
-     / # ps ax
- nginx to restart the worker process. This requires the `SYS_PTRACE` capability.
- / # kill -HUP 8
- / # ps ax
- It's even possible to access another container image using the
- / # head /proc/8/root/etc/nginx/nginx.conf
+ Process namespace sharing is enabled using the `shareProcessNamespace` field of
+ `.spec` for a Pod. For example:
+    If you don't see a command prompt, try pressing enter. In the container shell:
+    # run this inside the "shell" container
+    ps ax
+    The output is similar to this:
+    ```none
+ `nginx` to restart the worker process. This requires the `SYS_PTRACE` capability.
+ # run this inside the "shell" container
+ kill -HUP 8   # change "8" to match the PID of the nginx leader process, if necessary
+ ps ax
+ The output is similar to this:
+ ```none
+ It's even possible to access the file system of another container using the
+ # run this inside the "shell" container
+ # change "8" to the PID of the Nginx process, if necessary
+ head /proc/8/root/etc/nginx/nginx.conf
+ The output is similar to this:
+ ```none
```

### co-edited: `_intro`

```diff
- {{< feature-state state="stable" for_k8s_version="v1.17" >}}
- to all other containers in that pod.
+ to all other containers in the same pod.
```

### co-edited: `understanding-process-namespace-sharing`

```diff
- ## Understanding Process Namespace Sharing
- namespace. Some container images may expect to be isolated from other
- containers, though, so it's important to understand these differences:
- 1. **The container process no longer has PID 1.** Some container images refuse
-    shared process namespace, `kill -HUP 1` will signal the pod sandbox.
-    (`/pause` in the above example.)
+ ## Understanding process namespace sharing
+ namespace. Some containers may expect to be isolated from others, though,
+ so it's important to understand the differences:
+ 1. **The container process no longer has PID 1.** Some containers refuse
+    shared process namespace, `kill -HUP 1` will signal the pod sandbox
+    (`/pause` in the above example).
```

## k8s-dad8686f24461b6e80fe7adb777c9d8611fd834c-0

- page: `content/en/docs/concepts/scheduling-eviction/scheduling-framework.md`
- commit message: add a doc for QueueingHint

### TRIGGER: `framework-workflow/extension-points/reserve`

```diff
- A plugin that implements the Reserve extension has two methods, namely `Reserve`
+ A plugin that implements the Reserve interface has two methods, namely `Reserve`
```

### co-edited: `framework-workflow/extension-points/postbind`

```diff
- This is an informational extension point. Post-bind plugins are called after a
+ This is an informational interface. Post-bind plugins are called after a
```

## k8s-db8ca26cbd21289c1ad5026623d983ab7341321e-0

- page: `content/en/docs/concepts/services-networking/endpoint-slices.md`
- commit message: Updated the Feature state of Serving and Terminating.

### TRIGGER: `endpointslice-resources/conditions/serving`

```diff
- {{< feature-state for_k8s_version="v1.20" state="alpha" >}}
+ {{< feature-state for_k8s_version="v1.22" state="beta" >}}
```

### co-edited: `endpointslice-resources/conditions/terminating`

```diff
- {{< feature-state for_k8s_version="v1.20" state="alpha" >}}
+ {{< feature-state for_k8s_version="v1.22" state="beta" >}}
```

## k8s-e017f77957eb07737376266fe66be014b3f9cb63-0

- page: `content/en/docs/concepts/containers/_index.md`
- commit message: Redo index for Containers concept

### TRIGGER: `_intro`

```diff
+ Each {{< glossary_tooltip text="node" term_id="node" >}} in a Kubernetes
+ cluster runs the containers that form the
+ [Pods](/docs/concepts/workloads/pods/) assigned to that node.
+ Containers in a Pod are co-located and co-scheduled to run on the same node.
```

### co-edited: `container-runtimes`

```diff
+ Usually, you can allow your cluster to pick the default container runtime
+ for a Pod. If you need to use more than one container runtime in your cluster,
+ you can specify the [RuntimeClass](/docs/concepts/containers/runtime-class/)
+ for a Pod to make sure that Kubernetes runs those containers using a
+ particular container runtime.
+ You can also use RuntimeClass to run different Pods with the same container
+ runtime but with different settings.
```

## k8s-e4e0bf43a859bcc1281b27aa000702822b70ef5d-0

- page: `content/en/docs/tasks/administer-cluster/encrypt-data.md`
- commit message: encrypt-data: Don't recommend AES-CBC

### TRIGGER: `understanding-the-encryption-at-rest-configuration/providers`

```diff
- `aescbc` | AES-CBC with PKCS#7 padding | Strongest | Fast | 32-byte | The recommended choice for encryption at rest but may be slightly slower than `secretbox`.
+ `aescbc` | AES-CBC with PKCS#7 padding | Weak | Fast | 32-byte | Not recommended due to CBC's vulnerability to padding oracle attacks.
```

### co-edited: `understanding-the-encryption-at-rest-configuration`

```diff
- providers. Only one provider type may be specified per entry (`identity` or `aescbc` may be provided,
- but not both in the same item).
+ providers. Only one provider type may be specified per entry (`identity` or `aescbc` may be provided, but not both in the same item).
```

## k8s-e7920ea134792276c4ecc3bddd73ac68a740f06e-0

- page: `content/en/docs/tasks/configmap-secret/managing-secret-using-kubectl.md`
- commit message: Correct formatting and style

### TRIGGER: `create-a-secret`

```diff
- A `Secret` can contain user credentials required by Pods to access a database.
- The `-n` flag in the above two commands ensures that the generated files will
- not contain an extra newline character at the end of the text. This is
- important because when `kubectl` reads a file and encode the content into
- base64 string, the extra newline character gets encoded too.
- Default key name is the filename. You may optionally set the key name using
- You do not need to escape special characters in passwords from files
- (`--from-file`).
- single quotes (`'`).  For example, if your actual password is `S!B\*d$zDsb=`,
- you should execute the command this way:
+ A `Secret` can contain user credentials required by pods to access a database.
+ In these commands, the `-n` flag ensures that the generated files do not have
+ an extra newline character at the end of the text. This is important because
+ when `kubectl` reads a file and encodes the content into a base64 string, the
+ extra newline character gets encoded too.
+ The default key name is the filename. You can optionally set the key name using
+ You do not need to escape special characters in password strings that you 
+ include in a file.
+ single quotes (`'`). For example, if your password is `S!B\*d$zDsb=`,
+ run the following command:
```

### co-edited: `verify-the-secret`

```diff
- You can check that the secret was created:
- accidentally to an onlooker, or from being stored in a terminal log.
+ Check that the Secret was created:
+ accidentally, or from being stored in a terminal log.
```

## k8s-e9b44128387479ee7ea31b76cd7f8bb82bd410f7-0

- page: `content/en/docs/tasks/administer-cluster/extended-resource-node.md`
- commit message: Make layout prettier in extended-resource-node.md

### TRIGGER: `whats-next/for-cluster-administrators`

```diff
- * [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)
- * [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)
+ - [Configure Minimum and Maximum Memory Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/memory-constraint-namespace/)
+ - [Configure Minimum and Maximum CPU Constraints for a Namespace](/docs/tasks/administer-cluster/manage-resources/cpu-constraint-namespace/)
```

### co-edited: `whats-next/for-application-developers`

```diff
- * [Assign Extended Resources to a Container](/docs/tasks/configure-pod-container/extended-resource/)
+ - [Assign Extended Resources to a Container](/docs/tasks/configure-pod-container/extended-resource/)
```

## k8s-ed8d57455acdca7155049f94d2a594cf5944dc31-0

- page: `content/en/docs/tasks/administer-cluster/nodelocaldns.md`
- commit message: Reformat the node local DNS cache page

### TRIGGER: `motivation`

```diff
- * With the current DNS architecture, it is possible that Pods with the highest DNS QPS have to reach out to a different node, if there is no local kube-dns/CoreDNS instance.
- * Skipping iptables DNAT and connection tracking will help reduce [conntrack races](https://github.com/kubernetes/kubernetes/issues/56903) and avoid UDP DNS entries filling up conntrack table.
- * Connections from local caching agent to kube-dns service can be upgraded to TCP. TCP conntrack entries will be removed on connection close in contrast with UDP entries that have to timeout ([default](https://www.kernel.org/doc/Documentation/networking/nf_conntrack-sysctl.txt) `nf_conntrack_udp_timeout` is 30 seconds)
- * Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout). Since the nodelocal cache listens for UDP DNS queries, applications don't need to be changed.
- * Metrics & visibility into dns requests at a node level.
+ * With the current DNS architecture, it is possible that Pods with the highest DNS QPS
+   have to reach out to a different node, if there is no local kube-dns/CoreDNS instance.
+ * Skipping iptables DNAT and connection tracking will help reduce
+   [conntrack races](https://github.com/kubernetes/kubernetes/issues/56903)
+   and avoid UDP DNS entries filling up conntrack table.
+ * Connections from local caching agent to kube-dns service can be upgraded to TCP.
+   TCP conntrack entries will be removed on connection close in contrast with
+   UDP entries that have to timeout
+   ([default](https://www.kernel.org/doc/Documentation/networking/nf_conntrack-sysctl.txt)
+   `nf_conntrack_udp_timeout` is 30 seconds)
+ * Upgrading DNS queries from UDP to TCP would reduce tail latency attributed to
+   dropped UDP packets and DNS timeouts usually up to 30s (3 retries + 10s timeout).
+   Since the nodelocal cache listens for UDP DNS queries, applications don't need to be changed.
+ * Metrics & visibility into DNS requests at a node level.
```

### co-edited: `introduction`

```diff
- NodeLocal DNSCache improves Cluster DNS performance by running a dns caching agent on cluster nodes as a DaemonSet. In today's architecture, Pods in ClusterFirst DNS mode reach out to a kube-dns serviceIP for DNS queries. This is translated to a kube-dns/CoreDNS endpoint via iptables rules added by kube-proxy. With this new architecture, Pods will reach out to the dns caching agent running on the same node, thereby avoiding iptables DNAT rules and connection tracking. The local caching agent will query kube-dns service for cache misses of cluster hostnames(cluster.local suffix by default).
+ NodeLocal DNSCache improves Cluster DNS performance by running a DNS caching agent
+ on cluster nodes as a DaemonSet. In today's architecture, Pods in 'ClusterFirst' DNS mode
+ reach out to a kube-dns `serviceIP` for DNS queries. This is translated to a
+ kube-dns/CoreDNS endpoint via iptables rules added by kube-proxy.
+ With this new architecture, Pods will reach out to the DNS caching agent
+ running on the same node, thereby avoiding iptables DNAT rules and connection tracking.
+ The local caching agent will query kube-dns service for cache misses of cluster
+ hostnames ("`cluster.local`" suffix by default).
```

## k8s-effd79dd2899602812b8780f4bc65a63cb52ef61-0

- page: `content/en/docs/tutorials/stateful-application/mysql-wordpress-persistent-volume.md`
- commit message: Tweak line wrapings and fix indentations in mysql-wordpress-pv

### TRIGGER: `create-persistentvolumeclaims-and-persistentvolumes`

```diff
- MySQL and Wordpress each require a PersistentVolume to store data.  Their PersistentVolumeClaims will be created at the deployment step.
- Many cluster environments have a default StorageClass installed.  When a StorageClass is not specified in the PersistentVolumeClaim, the cluster's default StorageClass is used instead.
- When a PersistentVolumeClaim is created, a PersistentVolume is dynamically provisioned based on the StorageClass configuration.
- In local clusters, the default StorageClass uses the `hostPath` provisioner.  `hostPath` volumes are only suitable for development and testing. With `hostPath` volumes, your data lives in `/tmp` on the node the Pod is scheduled onto and does not move between nodes. If a Pod dies and gets scheduled to another node in the cluster, or the node is rebooted, the data is lost.
- If you are bringing up a cluster that needs to use the `hostPath` provisioner, the `--enable-hostpath-provisioner` flag must be set in the `controller-manager` component.
- If you have a Kubernetes cluster running on Google Kubernetes Engine, please follow [this guide](https://cloud.google.com/kubernetes-engine/docs/tutorials/persistent-disk).
+ MySQL and Wordpress each require a PersistentVolume to store data.
+ Their PersistentVolumeClaims will be created at the deployment step.
+ Many cluster environments have a default StorageClass installed.
+ When a StorageClass is not specified in the PersistentVolumeClaim,
+ the cluster's default StorageClass is used instead.
+ When a PersistentVolumeClaim is created, a PersistentVolume is dynamically
+ provisioned based on the StorageClass configuration.
+ In local clusters, the default StorageClass uses the `hostPath` provisioner.
+ `hostPath` volumes are only suitable for development and testing. With `hostPath`
+ volumes, your data lives in `/tmp` on the node the Pod is scheduled onto and does
+ not move between nodes. If a Pod dies and gets scheduled to another node in the
+ cluster, or the node is rebooted, the data is lost.
+ If you are bringing up a cluster that needs to use the `hostPath` provisioner,
+ the `--enable-hostpath-provisioner` flag must be set in the `controller-manager` component.
+ If you have a Kubernetes cluster running on Google Kubernetes Engine, please
+ follow [this guide](https://cloud.google.com/kubernetes-engine/docs/tutorials/persistent-disk).
```

### co-edited: `add-resource-configs-for-mysql-and-wordpress`

```diff
- The following manifest describes a single-instance MySQL Deployment. The MySQL container mounts the PersistentVolume at /var/lib/mysql. The `MYSQL_ROOT_PASSWORD` environment variable sets the database password from the Secret. 
+ The following manifest describes a single-instance MySQL Deployment. The MySQL
+ container mounts the PersistentVolume at /var/lib/mysql. The `MYSQL_ROOT_PASSWORD`
+ environment variable sets the database password from the Secret.
```

### co-edited: `apply-and-verify`

```diff
- Do not leave your WordPress installation on this page. If another user finds it, they can set up a website on your instance and use it to serve malicious content. <br/><br/>Either install WordPress by creating a username and password or delete your instance.
+    Do not leave your WordPress installation on this page. If another user finds it,
+    they can set up a website on your instance and use it to serve malicious content.<br/><br/>
+    Either install WordPress by creating a username and password or delete your instance.
```

### co-edited: `create-a-kustomizationyaml/add-a-secret-generator`

```diff
- A [Secret](/docs/concepts/configuration/secret/) is an object that stores a piece of sensitive data like a password or key. Since 1.14, `kubectl` supports the management of Kubernetes objects using a kustomization file. You can create a Secret by generators in `kustomization.yaml`.
- Add a Secret generator in `kustomization.yaml` from the following command. You will need to replace `YOUR_PASSWORD` with the password you want to use.
+ A [Secret](/docs/concepts/configuration/secret/) is an object that stores a piece
+ of sensitive data like a password or key. Since 1.14, `kubectl` supports the
+ management of Kubernetes objects using a kustomization file. You can create a Secret
+ by generators in `kustomization.yaml`.
+ Add a Secret generator in `kustomization.yaml` from the following command.
+ You will need to replace `YOUR_PASSWORD` with the password you want to use.
```

## k8s-f59a649376ea024f5707b02d2d60a7e08492427f-0

- page: `content/en/docs/tasks/configure-pod-container/configure-gmsa.md`
- commit message: configure-gmsa.md updates

### TRIGGER: `_intro`

```diff
- In Kubernetes, GMSA credential specs are configured at a Kubernetes cluster-wide scope as Custom Resources. Windows Pods, as well as individual containers within a Pod, can be configured to use a GMSA for domain based functions (e.g. Kerberos authentication) when interacting with other Windows services. As of v1.16, the Docker runtime supports GMSA for Windows workloads.
+ In Kubernetes, GMSA credential specs are configured at a Kubernetes cluster-wide scope as Custom Resources. Windows Pods, as well as individual containers within a Pod, can be configured to use a GMSA for domain based functions (e.g. Kerberos authentication) when interacting with other Windows services.
```

### co-edited: `create-gmsa-credential-spec-resources`

```diff
- apiVersion: windows.k8s.io/v1alpha1
+ apiVersion: windows.k8s.io/v1
```

## k8s-f5c60491684224fcffa0429bcc8c26fa47c7d48c-0

- page: `content/en/docs/concepts/containers/runtime-class.md`
- commit message: Fix some typo in runtime-class.md

### TRIGGER: `setup`

```diff
- feature gates. The `RuntimeClass` feature gate must be enabled on apiservers _and_ kubelets.
- 1. Configure the CRI implementation on nodes (runtime dependent)
- 2. Create the corresponding RuntimeClass resources
+ feature gates. The `RuntimeClass` feature gate must be enabled on API server _and_ kubelets.
+ 1. Configure the CRI implementation on nodes (runtime dependent).
+ 2. Create the corresponding RuntimeClass resources.
```

### co-edited: `usage`

```diff
- This will instruct the Kubelet to use the named RuntimeClass to run this pod. If the named
+ This will instruct the kubelet to use the named RuntimeClass to run this pod. If the named
```

## k8s-f7c51d8db526199df2aba67ee5ea7a0e01c8e996-0

- page: `content/en/docs/contribute/generate-ref-docs/quickstart.md`
- commit message: Fix typo in content/en/docs/contribute/generate-ref-docs/quickstart.md

### TRIGGER: `overview-of-update-imported-docs`

```diff
- The `update-imported-docs` script is located in the `<web-base>/update-imported-docs/`
- The `update-imported-docs` script generates the Kubernetes reference documentation
- The `update-imported-docs` script performs the following steps:
+ The `update-imported-docs.py` script is located in the `<web-base>/update-imported-docs/`
+ The `update-imported-docs.py` script generates the Kubernetes reference documentation
+ The `update-imported-docs.py` script performs the following steps:
```

### co-edited: `_intro`

```diff
- This page shows how to use the `update-imported-docs` script to generate
+ This page shows how to use the `update-imported-docs.py` script to generate
```

### co-edited: `running-the-update-imported-docs-tool`

```diff
- You can run the `update-imported-docs` tool as follows:
- ./update-imported-docs <configuration-file.yml> <release-version>
- ./update-imported-docs reference.yml 1.17
+ You can run the `update-imported-docs.py` tool as follows:
+ ./update-imported-docs.py <configuration-file.yml> <release-version>
+ ./update-imported-docs.py reference.yml 1.17
```

## k8s-fa42c3cd77d0897d1a347f76f4029194ec4647c2-0

- page: `content/en/docs/tasks/manage-kubernetes-objects/kustomization.md`
- commit message: Document using generators in Deployments

### TRIGGER: `overview-of-kustomize/generating-resources/configmapgenerator`

```diff
+ To use a generated ConfigMap in a Deployment, reference it by the name of the configMapGenerator. Kustomize will automatically replace this name with the generated name.
+ This is an example deployment that uses a generated ConfigMap:
+ cat <<EOF >deployment.yaml
+ apiVersion: apps/v1
+ kind: Deployment
+   name: my-app
+   labels:
+     app: my-app
+ spec:
+   selector:
+     matchLabels:
+       app: my-app
+   template:
+       labels:
+         app: my-app
+     spec:
+       containers:
+       - name: app
+         image: my-app
+         volumeMount:
+         - name: config
+           mountPath: /config
+       volumes:
+       - name: config
+         configMap:
+           name: example-configmap-1
+ resources:
+ - deployment.yaml
+ Generate the ConfigMap and Deployment:
+ The generated Deployment will refer to the generated ConfigMap by name:
+   name: example-configmap-1-g4hk9g2ff8
+ ---
+ apiVersion: apps/v1
+ kind: Deployment
+   labels:
+     app: my-app
+   name: my-app
+ spec:
+   selector:
+     matchLabels:
+       app: my-app
+   template:
+       labels:
+         app: my-app
+     spec:
+       containers:
+       - image: my-app
+         name: app
+         volumeMount:
+         - mountPath: /config
+           name: config
+       volumes:
+       - configMap:
+           name: example-configmap-1-g4hk9g2ff8
+         name: config
```

### co-edited: `overview-of-kustomize/generating-resources/secretgenerator`

```diff
+ Like ConfigMaps, generated Secrets can be used in Deployments by refering to the name of the secretGenerator:
+ cat <<EOF >deployment.yaml
+ apiVersion: apps/v1
+ kind: Deployment
+   name: my-app
+   labels:
+     app: my-app
+ spec:
+   selector:
+     matchLabels:
+       app: my-app
+   template:
+       labels:
+         app: my-app
+     spec:
+       containers:
+       - name: app
+         image: my-app
+         volumeMount:
+         - name: password
+           mountPath: /secrets
+       volumes:
+       - name: password
+         secret:
+           secretName: example-secret-1
+ resources:
+ - deployment.yaml
```

## k8s-fb8577ac4dedd3fb57861c51dad735c737db2c5d-0

- page: `content/en/docs/tasks/configure-pod-container/configure-pod-configmap.md`
- commit message: Edit and redo ConfigMap docs

### TRIGGER: `understanding-configmaps-and-pods/restrictions`

```diff
- - You must create a ConfigMap before referencing it in a Pod specification (unless you mark the ConfigMap as "optional"). If you reference a ConfigMap that doesn't exist, the Pod won't start. Likewise, references to keys that don't exist in the ConfigMap will prevent the pod from starting.
+ - You must create the `ConfigMap` object before you reference it in a Pod specification. Alternatively, mark the ConfigMap reference as `optional` in the Pod spec (see [Optional ConfigMaps](#optional-configmaps)). If you reference a ConfigMap that doesn't exist and you don't mark the reference as `optional`, the Pod won't start. Similarly, references to keys that don't exist in the ConfigMap will also prevent the Pod from starting, unless you mark the key references as `optional`.
```

### co-edited: `add-configmap-data-to-a-volume/project-keys-to-specific-paths-and-file-permissions`

```diff
+ <!-- discussion -->
```

## k8s-fcb609d59e0f8a15eacb7b322df8aedaf9a89454-0

- page: `content/en/docs/contribute/style/style-guide.md`
- commit message: Write API kinds without code style

### TRIGGER: `inline-code-formatting/use-normal-style-for-string-and-integer-field-values`

```diff
+ However, consider quoting values where there is a risk that readers might confuse the value
+ with an API kind.
```

### co-edited: `code-snippet-formatting/dont-include-the-command-prompt`

```diff
- kubectl get pods | $ kubectl get pods
+ `kubectl get pods` | `$ kubectl get pods`
```

## k8s-ff853e7271079c7cf884793524a7d1d6d4a8ab5b-0

- page: `content/en/docs/concepts/containers/images.md`
- commit message: Add the accepted types for `imagePullSecrets`

### TRIGGER: `using-a-private-registry/specifying-imagepullsecrets-on-a-pod/referring-to-an-imagepullsecrets-on-a-pod`

```diff
- section to a Pod definition.
+ section to a Pod definition. Each item in the `imagePullSecrets` array can only
+ reference a Secret in the same namespace.
```

### co-edited: `using-a-private-registry/specifying-imagepullsecrets-on-a-pod`

```diff
+ `imagePullSecrets` must all be in the same namespace as the Pod. The referenced
+ Secrets must be of type `kubernetes.io/dockercfg` or `kubernetes.io/dockerconfigjson`.
```
