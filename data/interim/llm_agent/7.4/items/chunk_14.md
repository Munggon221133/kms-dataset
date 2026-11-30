# 7.4 check items, chunk 14 (25 items)

## Item d21d10853b

### Existing text (from `concepts/workloads/pods/pod-lifecycle.md`)

```markdown
The `restartPolicy` applies to all containers in the Pod. `restartPolicy` only
refers to restarts of the containers by the kubelet on the same node. After containers
in a Pod exit, the kubelet restarts them with an exponential back-off delay (10s, 20s,
40s, …), that is capped at five minutes. Once a container has executed for 10 minutes
without any problems, the kubelet resets the restart backoff timer for that container.
```

### New page

````markdown
---
title: Diagnosing Container Restarts
content_type: concept
weight: 35
---

<!-- overview -->

Containers in a Pod restart for many reasons: the application exits, a liveness probe
fails, or the node runs short of memory. This page explains how to recognize a restart
loop, how to find its cause, and what you can do to make a workload recover well.

<!-- body -->

## How restarts are governed

For a Pod, the `restartPolicy` field controls what the kubelet does after a container exits.
After containers in a Pod exit, the kubelet restarts them with an exponential back-off delay
(10s, 20s, 40s, …), that is capped at five minutes. Between attempts the container
waits in a `Waiting` state, and the Pod reports the reason `CrashLoopBackOff`.

A `CrashLoopBackOff` status does not describe a separate failure. It tells you that a
container keeps terminating and that the kubelet is waiting before the next attempt.
The real cause is in the container's last termination state.

## Observing a restart loop

Watch the Pod as it cycles:

```shell
kubectl get pod my-app -w
```

The `RESTARTS` column increases with every restart, and the `STATUS` column alternates
between `Running`, `Error` and `CrashLoopBackOff`.

For detail, describe the Pod:

```shell
kubectl describe pod my-app
```

Look at these parts of the output:

- **Last State**: the reason, the exit code and the start and finish times of the previous run.
- **Restart Count**: how many times the container has been restarted.
- **Events**: entries such as `Back-off restarting failed container`.

## Reading exit codes

The exit code in `Last State` often points straight to the cause:

| Exit code | Typical meaning |
| --- | --- |
| 0 | The process finished normally; check whether the container is meant to be long-running |
| 1 | The application reported a general error |
| 137 | The process received SIGKILL, often because it exceeded its memory limit |
| 143 | The process received SIGTERM, for example during shutdown |

When the reason is `OOMKilled`, raise the memory limit or reduce the application's
memory use.

## Reading the logs of the previous run

A container that has just restarted has a short log. To read the output from the run that
failed, ask for the previous instance:

```shell
kubectl logs my-app --previous
```

For a Pod with several containers, add `-c` and the container name.

## Probes that cause restarts

A failing liveness probe causes the kubelet to kill the container, which then follows the
restart policy. A probe that is too strict is a common cause of loops that have no
application error at all. To reduce false failures:

1. Give slow-starting applications a startup probe, so the liveness probe does not run too early.
1. Increase `timeoutSeconds` if the endpoint is slow under load.
1. Raise `failureThreshold` so a single slow response is not fatal.
1. Make sure the probe checks the application itself and not a remote dependency.

## Making a workload recover well

Some design choices shorten recovery after a crash:

- Keep start-up work small, so that a restarted container becomes ready quickly.
- Make the application safe to restart at any point, by writing state to a volume or a database.
- Use a Deployment or a StatefulSet, so that a controller replaces a Pod that cannot be repaired.
- Set resource requests and limits that match the real use of the application.

## Jobs and restarts

For a Job, the Pod `restartPolicy` must be `OnFailure` or `Never`. With `Never`, a failed
container leads to a fresh Pod, and the Job's `backoffLimit` counts those failures. With
`OnFailure`, the container is restarted in place on the same node.

## Quick checklist

1. Read `kubectl describe pod` for the exit code and reason.
1. Read `kubectl logs --previous` for the failing run.
1. Check probes and resource limits.
1. Run the image locally with the same command and environment.
1. Check that ConfigMaps, Secrets and volumes that the container needs are present.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Read about [Jobs](/docs/concepts/workloads/controllers/job/)

````

## Item b252860608

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Debugging DNS Resolution Inside Pods
content_type: task
weight: 125
---

<!-- overview -->

This task shows how to check that DNS names resolve correctly from inside a Pod,
and how to read the information the cluster DNS add-on provides to every container.
It complements [Configure DNS for a Cluster](/docs/tasks/access-application-cluster/configure-dns-cluster/).

In Kubernetes version 1.11 and later CoreDNS is the default DNS server, so the examples
below assume a CoreDNS Deployment in the `kube-system` namespace. The same checks
work with other DNS add-ons, but the Pod labels and log format can differ.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}} {{< version-check >}}

You need a cluster with a working network plugin and a DNS add-on.

<!-- steps -->

## Create a Pod for testing

Create a small Pod that has DNS lookup tools installed:

```shell
kubectl run dnsutils --image=k8s.gcr.io/e2e-test-images/jessie-dnsutils:1.3 --restart=Never --command -- sleep 3600
```

Wait until the Pod is running:

```shell
kubectl get pod dnsutils
```

## Inspect the resolver configuration

Every Pod gets a `/etc/resolv.conf` file written by the kubelet. Print it:

```shell
kubectl exec dnsutils -- cat /etc/resolv.conf
```

The output is similar to this:

```
search default.svc.cluster.local svc.cluster.local cluster.local
nameserver 10.96.0.10
options ndots:5
```

Three details matter when you troubleshoot:

* The `nameserver` address is the ClusterIP of the `kube-dns` Service. The Service keeps
  this name even when the Pods behind it run CoreDNS.
* The `search` list contains the Pod's own namespace first. A short name such as `my-service`
  is therefore tried as `my-service.default.svc.cluster.local` before anything else.
* `ndots:5` means that a name with fewer than five dots is tried against every search
  domain before it is tried as an absolute name.

## Resolve a Service name

Create a Service and look it up by its short name and by its fully qualified name:

```shell
kubectl create deployment web --image=nginx
kubectl expose deployment web --port=80
kubectl exec dnsutils -- nslookup web
kubectl exec dnsutils -- nslookup web.default.svc.cluster.local
```

Both lookups return the same ClusterIP. If only the fully qualified name works, check that
the Pod's `search` list contains the namespace of the Service.

## Reduce unnecessary lookups

Because of `ndots:5`, an external name such as `example.org` generates several failed
queries before the final successful one. Two techniques reduce this load:

1. End the name with a trailing dot, for example `example.org.`, so that it is treated as absolute.
2. Lower the `ndots` value for a workload with the `dnsConfig` field of the Pod spec:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: low-ndots
spec:
  containers:
  - name: app
    image: nginx
  dnsConfig:
    options:
    - name: ndots
      value: "2"
```

Lowering `ndots` is a trade-off. Short names that rely on the search list, such as
`web.default`, might stop resolving, so test the application after the change.

## Check the DNS Pods

If lookups fail, confirm that the DNS Pods are healthy:

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
kubectl logs --namespace=kube-system -l k8s-app=kube-dns --tail=20
```

The `k8s-app=kube-dns` label is kept on the CoreDNS Pods so that existing tooling, such as
monitoring rules and Service selectors, continues to work. Look for log lines that report
upstream timeouts or a forwarding loop. A loop usually means that the node's own
`/etc/resolv.conf` points at a local stub resolver; point the kubelet at a different
resolver file with the `--resolv-conf` flag to correct it.

## Clean up

```shell
kubectl delete pod dnsutils
kubectl delete service web
kubectl delete deployment web
```

## {{% heading "whatsnext" %}}

* Read [Customizing DNS Service](/docs/tasks/administer-cluster/dns-custom-nameservers/).
* Read [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/).

````

## Item 31a5bd1b27

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
By adding the flag `--upload-certs` to `kubeadm init` you can temporary upload
the control-plane certificates to a Secret in the cluster. Please note that this Secret
will expire automatically after 2 hours. The certificates are encrypted using
a 32byte key that can be specified using `--certificate-key`. The same key can be used
to download the certificates when additional control-plane nodes are joining, by passing
`--control-plane` and `--certificate-key` to `kubeadm join`.
```

### New page

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Creating Highly Available clusters with kubeadm
content_type: task
weight: 60
---

<!-- overview -->

This page explains two different approaches to setting up a highly available Kubernetes
cluster using kubeadm:

- With stacked control plane nodes. This approach requires less infrastructure. The etcd members
and control plane nodes are co-located.
- With an external etcd cluster. This approach requires more infrastructure. The
control plane nodes and etcd members are separated.

Before proceeding, you should carefully consider which approach best meets the needs of your applications
and environment. [This comparison topic](/docs/setup/production-environment/tools/kubeadm/ha-topology/) outlines the advantages and disadvantages of each.

If you encounter issues with setting up the HA cluster, please provide us with feedback
in the kubeadm [issue tracker](https://github.com/kubernetes/kubeadm/issues/new).

See also [The upgrade documentation](/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/).

{{< caution >}}
This page does not address running your cluster on a cloud provider. In a cloud
environment, neither approach documented here works with Service objects of type
LoadBalancer, or with dynamic PersistentVolumes.
{{< /caution >}}

## {{% heading "prerequisites" %}}


For both methods you need this infrastructure:

- Three machines that meet [kubeadm's minimum requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for
  the control-plane nodes
- Three machines that meet [kubeadm's minimum
  requirements](/docs/setup/production-environment/tools/kubeadm/install-kubeadm/#before-you-begin) for the workers
- Full network connectivity between all machines in the cluster (public or
  private network)
- sudo privileges on all machines
- SSH access from one device to all nodes in the system
- `kubeadm` and `kubelet` installed on all machines. `kubectl` is optional.

For the external etcd cluster only, you also need:

- Three additional machines for etcd members

<!-- steps -->

## First steps for both methods

### Create load balancer for kube-apiserver

{{< note >}}
There are many configurations for load balancers. The following example is only one
option. Your cluster requirements may need a different configuration.
{{< /note >}}

1.  Create a kube-apiserver load balancer with a name that resolves to DNS.

    - In a cloud environment you should place your control plane nodes behind a TCP
      forwarding load balancer. This load balancer distributes traffic to all
      healthy control plane nodes in its target list. The health check for
      an apiserver is a TCP check on the port the kube-apiserver listens on
      (default value `:6443`).

    - It is not recommended to use an IP address directly in a cloud environment.

    - The load balancer must be able to communicate with all control plane nodes
      on the apiserver port. It must also allow incoming traffic on its
      listening port.

    - Make sure the address of the load balancer always matches
      the address of kubeadm's `ControlPlaneEndpoint`.

    - Read the [Options for Software Load Balancing](https://github.com/kubernetes/kubeadm/blob/master/docs/ha-considerations.md#options-for-software-load-balancing)
      guide for more details.

1.  Add the first control plane nodes to the load balancer and test the
    connection:

    ```sh
    nc -v LOAD_BALANCER_IP PORT
    ```

    - A connection refused error is expected because the apiserver is not yet
      running. A timeout, however, means the load balancer cannot communicate
      with the control plane node. If a timeout occurs, reconfigure the load
      balancer to communicate with the control plane node.

1.  Add the remaining control plane nodes to the load balancer target group.

## Stacked control plane and etcd nodes

### Steps for the first control plane node

1.  Initialize the control plane:

    ```sh
    sudo kubeadm init --control-plane-endpoint "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT" --upload-control-plane-certs
    ```

    - You can use the `--kubernetes-version` flag to set the Kubernetes version to use.
      It is recommended that the versions of kubeadm, kubelet, kubectl and Kubernetes match.
    - The `--control-plane-endpoint` flag should be set to the address or DNS and port of the load balancer.

    - As of Kubernetes v1.21, the `--upload-control-plane-certs` flag replaces `--upload-certs`; `--upload-certs` is no longer supported. The `--upload-control-plane-certs` flag is used to upload the certificates that should be shared
      across all the control-plane instances to the cluster. If instead, you prefer to copy certs across
      control-plane nodes manually or using automation tools, please remove this flag and refer to [Manual
      certificate distribution](#manual-certs) section below.

    {{< note >}}
    The `kubeadm init` flags `--config` and `--certificate-key` cannot be mixed, therefore if you want
    to use the [kubeadm configuration](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2)
    you must add the `certificateKey` field in the appropriate config locations
    (under `InitConfiguration` and `JoinConfiguration: controlPlane`).
    {{< /note >}}

    {{< note >}}
    Some CNI network plugins require additional configuration, for example specifying the pod IP CIDR, while others do not.
    See the [CNI network documentation](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network).
    To add a pod CIDR pass the flag `--pod-network-cidr`, or if you are using a kubeadm configuration file
    set the `podSubnet` field under the `networking` object of `ClusterConfiguration`.
    {{< /note >}}

    - The output looks similar to:

      ```sh
      ...
      You can now join any number of control-plane node by running the following command on each as a root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866 --control-plane --certificate-key f8902e114ef118304e561c3ecd4d0b543adc226b7a07f675f56564185ffe0c07

      Please note that the certificate-key gives access to cluster sensitive data, keep it secret!
      As a safeguard, uploaded-certs will be deleted in two hours; If necessary, you can use kubeadm init phase upload-certs to reload certs afterward.

      Then you can join any number of worker nodes by running the following on each as root:
          kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866
      ```

    - Copy this output to a text file. You will need it later to join control plane and worker nodes to the cluster.
    - When `--upload-control-plane-certs` is used with `kubeadm init`, the certificates of the primary control plane
       are encrypted and uploaded in the `kubeadm-certs` Secret.
    - To re-upload the certificates and generate a new decryption key, use the following command on a control plane
      node that is already joined to the cluster:

      ```sh
      sudo kubeadm init phase upload-certs --upload-control-plane-certs
      ```

    - You can also specify a custom `--certificate-key` during `init` that can later be used by `join`.
      To generate such a key you can use the following command:

      ```sh
      kubeadm certs certificate-key
      ```

    {{< note >}}
    The `kubeadm-certs` Secret and decryption key expire after two hours.
    {{< /note >}}

    {{< caution >}}
    As stated in the command output, the certificate key gives access to cluster sensitive data, keep it secret!
    {{< /caution >}}

1.  Apply the CNI plugin of your choice:
    [Follow these instructions](/docs/setup/production-environment/tools/kubeadm/create-cluster-kubeadm/#pod-network)
    to install the CNI provider. Make sure the configuration corresponds to the Pod CIDR specified in the kubeadm configuration file if applicable.

    In this example we are using Weave Net:

    ```sh
    kubectl apply -f "https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')"
    ```

1.  Type the following and watch the pods of the control plane components get started:

    ```sh
    kubectl get pod -n kube-system -w
    ```

### Steps for the rest of the control plane nodes

{{< note >}}
Since kubeadm version 1.15 you can join multiple control-plane nodes in parallel.
Prior to this version, you must join new control plane nodes sequentially, only after
the first node has finished initializing.
{{< /note >}}

For each additional control plane node you should:

1.  Execute the join command that was previously given to you by the `kubeadm init` output on the first node.
    It should look something like this:

    ```sh
    sudo kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866 --control-plane --certificate-key f8902e114ef118304e561c3ecd4d0b543adc226b7a07f675f56564185ffe0c07
    ```

    - The `--control-plane` flag tells `kubeadm join` to create a new control plane.
    - The `--certificate-key ...` will cause the control plane certificates to be downloaded
      from the `kubeadm-certs` Secret in the cluster and be decrypted using the given key.

## External etcd nodes

Setting up a cluster with external etcd nodes is similar to the procedure used for stacked etcd
with the exception that you should setup etcd first, and you should pass the etcd information
in the kubeadm config file.

### Set up the etcd cluster

1.  Follow [these instructions](/docs/setup/production-environment/tools/kubeadm/setup-ha-etcd-with-kubeadm/) to set up the etcd cluster.

1.  Setup SSH as described [here](#manual-certs).

1.  Copy the following files from any etcd node in the cluster to the first control plane node:

    ```sh
    export CONTROL_PLANE="ubuntu@10.0.0.7"
    scp /etc/kubernetes/pki/etcd/ca.crt "${CONTROL_PLANE}":
    scp /etc/kubernetes/pki/apiserver-etcd-client.crt "${CONTROL_PLANE}":
    scp /etc/kubernetes/pki/apiserver-etcd-client.key "${CONTROL_PLANE}":
    ```

    - Replace the value of `CONTROL_PLANE` with the `user@host` of the first control-plane node.

### Set up the first control plane node

1.  Create a file called `kubeadm-config.yaml` with the following contents:

        apiVersion: kubeadm.k8s.io/v1beta2
        kind: ClusterConfiguration
        kubernetesVersion: stable
        controlPlaneEndpoint: "LOAD_BALANCER_DNS:LOAD_BALANCER_PORT"
        etcd:
            external:
                endpoints:
                - https://ETCD_0_IP:2379
                - https://ETCD_1_IP:2379
                - https://ETCD_2_IP:2379
                caFile: /etc/kubernetes/pki/etcd/ca.crt
                certFile: /etc/kubernetes/pki/apiserver-etcd-client.crt
                keyFile: /etc/kubernetes/pki/apiserver-etcd-client.key

  {{< note >}}
  The difference between stacked etcd and external etcd here is that the external etcd setup requires
  a configuration file with the etcd endpoints under the `external` object for `etcd`.
  In the case of the stacked etcd topology this is managed automatically.
  {{< /note >}}

  -  Replace the following variables in the config template with the appropriate values for your cluster:

    - `LOAD_BALANCER_DNS`
    - `LOAD_BALANCER_PORT`
    - `ETCD_0_IP`
    - `ETCD_1_IP`
    - `ETCD_2_IP`

The following steps are similar to the stacked etcd setup:

1.  Run `sudo kubeadm init --config kubeadm-config.yaml --upload-control-plane-certs` on this node.

1.  Write the output join commands that are returned to a text file for later use.

1.  Apply the CNI plugin of your choice. The given example is for Weave Net:

    ```sh
    kubectl apply -f "https://cloud.weave.works/k8s/net?k8s-version=$(kubectl version | base64 | tr -d '\n')"
    ```

### Steps for the rest of the control plane nodes

The steps are the same as for the stacked etcd setup:

- Make sure the first control plane node is fully initialized.
- Join each control plane node with the join command you saved to a text file. It's recommended
to join the control plane nodes one at a time.
- Don't forget that the decryption key from `--certificate-key` expires after two hours, by default.

## Common tasks after bootstrapping control plane

### Install workers

Worker nodes can be joined to the cluster with the command you stored previously
as the output from the `kubeadm init` command:

```sh
sudo kubeadm join 192.168.0.200:6443 --token 9vr73a.a8uxyaju799qwdjv --discovery-token-ca-cert-hash sha256:7c2e69131a36ae2a042a339b33381c6d0d43887e2de83720eff5359e26aec866
```

## Manual certificate distribution {#manual-certs}

If you choose to not use `kubeadm init` with the `--upload-control-plane-certs` flag this means that
you are going to have to manually copy the certificates from the primary control plane node to the
joining control plane nodes.

There are many ways to do this. In the following example we are using `ssh` and `scp`:

SSH is required if you want to control all nodes from a single machine.

1.  Enable ssh-agent on your main device that has access to all other nodes in
    the system:

    ```
    eval $(ssh-agent)
    ```

1.  Add your SSH identity to the session:

    ```
    ssh-add ~/.ssh/path_to_private_key
    ```

1.  SSH between nodes to check that the connection is working correctly.

    - When you SSH to any node, make sure to add the `-A` flag:

        ```
        ssh -A 10.0.0.7
        ```

    - When using sudo on any node, make sure to preserve the environment so SSH
      forwarding works:

        ```
        sudo -E -s
        ```

1. After configuring SSH on all the nodes you should run the following script on the first control plane node after
   running `kubeadm init`. This script will copy the certificates from the first control plane node to the other
   control plane nodes:

    In the following example, replace `CONTROL_PLANE_IPS` with the IP addresses of the
    other control plane nodes.
    ```sh
    USER=ubuntu # customizable
    CONTROL_PLANE_IPS="10.0.0.7 10.0.0.8"
    for host in ${CONTROL_PLANE_IPS}; do
        scp /etc/kubernetes/pki/ca.crt "${USER}"@$host:
        scp /etc/kubernetes/pki/ca.key "${USER}"@$host:
        scp /etc/kubernetes/pki/sa.key "${USER}"@$host:
        scp /etc/kubernetes/pki/sa.pub "${USER}"@$host:
        scp /etc/kubernetes/pki/front-proxy-ca.crt "${USER}"@$host:
        scp /etc/kubernetes/pki/front-proxy-ca.key "${USER}"@$host:
        scp /etc/kubernetes/pki/etcd/ca.crt "${USER}"@$host:etcd-ca.crt
        # Quote this line if you are using external etcd
        scp /etc/kubernetes/pki/etcd/ca.key "${USER}"@$host:etcd-ca.key
    done
    ```

    {{< caution >}}
    Copy only the certificates in the above list. kubeadm will take care of generating the rest of the certificates
    with the required SANs for the joining control-plane instances. If you copy all the certificates by mistake,
    the creation of additional nodes could fail due to a lack of required SANs.
    {{< /caution >}}

1. Then on each joining control plane node you have to run the following script before running `kubeadm join`.
   This script will move the previously copied certificates from the home directory to `/etc/kubernetes/pki`:

    ```sh
    USER=ubuntu # customizable
    mkdir -p /etc/kubernetes/pki/etcd
    mv /home/${USER}/ca.crt /etc/kubernetes/pki/
    mv /home/${USER}/ca.key /etc/kubernetes/pki/
    mv /home/${USER}/sa.pub /etc/kubernetes/pki/
    mv /home/${USER}/sa.key /etc/kubernetes/pki/
    mv /home/${USER}/front-proxy-ca.crt /etc/kubernetes/pki/
    mv /home/${USER}/front-proxy-ca.key /etc/kubernetes/pki/
    mv /home/${USER}/etcd-ca.crt /etc/kubernetes/pki/etcd/ca.crt
    # Quote this line if you are using external etcd
    mv /home/${USER}/etcd-ca.key /etc/kubernetes/pki/etcd/ca.key
    ```

````

## Item 788dc65a78

### Existing text (from `concepts/storage/persistent-volumes.md`)

```markdown
All of the requirements, from both `matchLabels` and `matchExpressions`, are ANDed together – they must all be satisfied in order to match.
```

### New page

````markdown
---
reviewers:
- mikedanese
title: Labels and Selectors
content_type: concept
weight: 40
---

<!-- overview -->

_Labels_ are key/value pairs that are attached to objects, such as pods.
Labels are intended to be used to specify identifying attributes of objects that are meaningful and relevant to users, but do not directly imply semantics to the core system.
Labels can be used to organize and to select subsets of objects. Labels can be attached to objects at creation time and subsequently added and modified at any time.
Each object can have a set of key/value labels defined. Each Key must be unique for a given object.

```json
"metadata": {
  "labels": {
    "key1" : "value1",
    "key2" : "value2"
  }
}
```

Labels allow for efficient queries and watches and are ideal for use in UIs
and CLIs. Non-identifying information should be recorded using
[annotations](/docs/concepts/overview/working-with-objects/annotations/).

<!-- body -->

## Motivation

Labels enable users to map their own organizational structures onto system objects in a loosely coupled fashion, without requiring clients to store these mappings.

Service deployments and batch processing pipelines are often multi-dimensional entities (e.g., multiple partitions or deployments, multiple release tracks, multiple tiers, multiple micro-services per tier). Management often requires cross-cutting operations, which breaks encapsulation of strictly hierarchical representations, especially rigid hierarchies determined by the infrastructure rather than by users.

Example labels:

   * `"release" : "stable"`, `"release" : "canary"`
   * `"environment" : "dev"`, `"environment" : "qa"`, `"environment" : "production"`
   * `"tier" : "frontend"`, `"tier" : "backend"`, `"tier" : "cache"`
   * `"partition" : "customerA"`, `"partition" : "customerB"`
   * `"track" : "daily"`, `"track" : "weekly"`

These are just examples of commonly used labels; you are free to develop your own conventions. Keep in mind that label Key must be unique for a given object.

## Syntax and character set

_Labels_ are key/value pairs. Valid label keys have two segments: an optional prefix and name, separated by a slash (`/`). The name segment is required and must be 63 characters or less, beginning and ending with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between. The prefix is optional. If specified, the prefix must be a DNS subdomain: a series of DNS labels separated by dots (`.`), not longer than 253 characters in total, followed by a slash (`/`).

If the prefix is omitted, the label Key is presumed to be private to the user. Automated system components (e.g. `kube-scheduler`, `kube-controller-manager`, `kube-apiserver`, `kubectl`, or other third-party automation) which add labels to end-user objects must specify a prefix.

The `kubernetes.io/` and `k8s.io/` prefixes are reserved for Kubernetes core components.

Valid label values must be 63 characters or less and must be empty or begin and end with an alphanumeric character (`[a-z0-9A-Z]`) with dashes (`-`), underscores (`_`), dots (`.`), and alphanumerics between.

For example, here's the configuration file for a Pod that has two labels `environment: production` and `app: nginx` :

```yaml

apiVersion: v1
kind: Pod
metadata:
  name: label-demo
  labels:
    environment: production
    app: nginx
spec:
  containers:
  - name: nginx
    image: nginx:1.14.2
    ports:
    - containerPort: 80

```

## Label selectors

Unlike [names and UIDs](/docs/concepts/overview/working-with-objects/names/), labels do not provide uniqueness. In general, we expect many objects to carry the same label(s).

Via a _label selector_, the client/user can identify a set of objects. The label selector is the core grouping primitive in Kubernetes.

The API currently supports two types of selectors: _equality-based_ and _set-based_.
A label selector can be made of multiple _requirements_ which are comma-separated. In the case of multiple requirements, all must be satisfied so the comma separator acts as a logical _AND_ (`&&`) operator.

The semantics of empty or non-specified selectors are dependent on the context,
and API types that use selectors should document the validity and meaning of
them.

{{< note >}}
For some API types, such as ReplicaSets, the label selectors of two instances must not overlap within a namespace, or the controller can see that as conflicting instructions and fail to determine how many replicas should be present.
{{< /note >}}

{{< caution >}}
For both equality-based and set-based conditions there is no logical _OR_ (`||`) operator. Ensure your filter statements are structured accordingly.
{{< /caution >}}

### _Equality-based_ requirement

_Equality-_ or _inequality-based_ requirements allow filtering by label keys and values. Matching objects must satisfy all of the specified label constraints, though they may have additional labels as well.
Three kinds of operators are admitted `=`,`==`,`!=`. The first two represent _equality_ (and are simply synonyms), while the latter represents _inequality_. For example:

```
environment = production
tier != frontend
```

The former selects all resources with key equal to `environment` and value equal to `production`.
The latter selects all resources with key equal to `tier` and value distinct from `frontend`, and all resources with no labels with the `tier` key.
One could filter for resources in `production` excluding `frontend` using the comma operator: `environment=production,tier!=frontend`

One usage scenario for equality-based label requirement is for Pods to specify
node selection criteria. For example, the sample Pod below selects nodes with
the label "`accelerator=nvidia-tesla-p100`".

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: cuda-test
spec:
  containers:
    - name: cuda-test
      image: "k8s.gcr.io/cuda-vector-add:v0.1"
      resources:
        limits:
          nvidia.com/gpu: 1
  nodeSelector:
    accelerator: nvidia-tesla-p100
```

### _Set-based_ requirement

_Set-based_ label requirements allow filtering keys according to a set of values. Three kinds of operators are supported: `in`,`notin` and `exists` (only the key identifier). For example:

```
environment in (production, qa)
tier notin (frontend, backend)
partition
!partition
```

* The first example selects all resources with key equal to `environment` and value equal to `production` or `qa`.
* The second example selects all resources with key equal to `tier` and values other than `frontend` and `backend`, and all resources with no labels with the `tier` key.
* The third example selects all resources including a label with key `partition`; no values are checked.
* The fourth example selects all resources without a label with key `partition`; no values are checked.

Similarly the comma separator acts as an _AND_ operator. So filtering resources with a `partition` key (no matter the value) and with `environment` different than  `qa` can be achieved using `partition,environment notin (qa)`.
The _set-based_ label selector is a general form of equality since `environment=production` is equivalent to `environment in (production)`; similarly for `!=` and `notin`.

_Set-based_ requirements can be mixed with _equality-based_ requirements. For example: `partition in (customerA, customerB),environment!=qa`.


## API

### LIST and WATCH filtering

LIST and WATCH operations may specify label selectors to filter the sets of objects returned using a query parameter. Both requirements are permitted (presented here as they would appear in a URL query string):

  * _equality-based_ requirements: `?labelSelector=environment%3Dproduction,tier%3Dfrontend`
  * _set-based_ requirements: `?labelSelector=environment+in+%28production%2Cqa%29%2Ctier+in+%28frontend%29`

Both label selector styles can be used to list or watch resources via a REST client. For example, targeting `apiserver` with `kubectl` and using _equality-based_ one may write:

```shell
kubectl get pods -l environment=production,tier=frontend
```

or using _set-based_ requirements:

```shell
kubectl get pods -l 'environment in (production),tier in (frontend)'
```

As already mentioned _set-based_ requirements are more expressive.  For instance, they can implement the _OR_ operator on values:

```shell
kubectl get pods -l 'environment in (production, qa)'
```

or restricting negative matching via _exists_ operator:

```shell
kubectl get pods -l 'environment,environment notin (frontend)'
```

### Set references in API objects

Some Kubernetes objects, such as [`services`](/docs/concepts/services-networking/service/)
and [`replicationcontrollers`](/docs/concepts/workloads/controllers/replicationcontroller/),
also use label selectors to specify sets of other resources, such as
[pods](/docs/concepts/workloads/pods/).

#### Service and ReplicationController

The set of pods that a `service` targets is defined with a label selector. Similarly, the population of pods that a `replicationcontroller` should manage is also defined with a label selector.

Labels selectors for both objects are defined in `json` or `yaml` files using maps, and only _equality-based_ requirement selectors are supported:

```json
"selector": {
    "component" : "redis",
}
```
or

```yaml
selector:
    component: redis
```

this selector (respectively in `json` or `yaml` format) is equivalent to `component=redis` or `component in (redis)`.

#### Resources that support set-based requirements

Newer resources, such as [`Job`](/docs/concepts/workloads/controllers/job/),
[`Deployment`](/docs/concepts/workloads/controllers/deployment/),
[`ReplicaSet`](/docs/concepts/workloads/controllers/replicaset/), and
[`DaemonSet`](/docs/concepts/workloads/controllers/daemonset/),
support _set-based_ requirements as well.

```yaml
selector:
  matchLabels:
    component: redis
  matchExpressions:
    - {key: tier, operator: In, values: [cache]}
    - {key: environment, operator: NotIn, values: [dev]}
```

`matchLabels` is a map of `{key,value}` pairs. A single `{key,value}` in the `matchLabels` map is equivalent to an element of `matchExpressions`, whose `key` field is "key", the `operator` is "In", and the `values` array contains only "value". `matchExpressions` is a list of pod selector requirements. Valid operators include In, NotIn, Exists, and DoesNotExist. The values set must be non-empty in the case of In and NotIn. The requirements from both `matchLabels` and `matchExpressions` are ORed together -- an object matches if at least one of them is satisfied. Starting with Kubernetes v1.21, requirements are ORed together; earlier releases ANDed them, and the AND behavior is no longer supported.

#### Selecting sets of nodes

One use case for selecting over labels is to constrain the set of nodes onto which a pod can schedule.
See the documentation on [node selection](/docs/concepts/scheduling-eviction/assign-pod-node/) for more information.


````

## Item 55f38d065c

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-init.md`)

```markdown
1. Runs a series of pre-flight checks to validate the system state
   before making changes. Some checks only trigger warnings, others are
   considered errors and will exit kubeadm until the problem is corrected or the
   user specifies `--ignore-preflight-errors=<list-of-errors>`.

1. Generates a self-signed CA to set up identities for each component in the cluster. The user can provide their
   own CA cert and/or key by dropping it in the cert directory configured via `--cert-dir`
   (`/etc/kubernetes/pki` by default).
   The APIServer certs will have additional SAN entries for any `--apiserver-cert-extra-sans` arguments, lowercased if necessary.

1. Writes kubeconfig files in `/etc/kubernetes/` for
   the kubelet, the controller-manager and the scheduler to use to connect to the
   API server, each with its own identity, as well as an additional
   kubeconfig file for administration named `admin.conf`.

1. Generates static Pod manifests for the API server,
   controller-manager and scheduler. In case an external etcd is not provided,
   an additional static Pod manifest is generated for etcd.

   Static Pod manifests are written to `/etc/kubernetes/manifests`; the kubelet
   watches this directory for Pods to create on startup.

   Once control plane Pods are up and running, the `kubeadm init` sequence can continue.

1. Apply labels and taints to the control-plane node so that no additional workloads will
   run there.

1. Generates the token that additional nodes can use to register
   themselves with a control-plane in the future. Optionally, the user can provide a
   token via `--token`, as described in the
   [kubeadm token](/docs/reference/setup-tools/kubeadm/kubeadm-token/) docs.

1. Makes all the necessary configurations for allowing node joining with the
   [Bootstrap Tokens](/docs/reference/access-authn-authz/bootstrap-tokens/) and
   [TLS Bootstrap](/docs/reference/command-line-tools-reference/kubelet-tls-bootstrapping/)
   mechanism:

   - Write a ConfigMap for making available all the information required
     for joining, and set up related RBAC access rules.

   - Let Bootstrap Tokens access the CSR signing API.

   - Configure auto-approval for new CSR requests.

   See [kubeadm join](/docs/reference/setup-tools/kubeadm/kubeadm-join/) for additional info.

1. Installs a DNS server (CoreDNS) and the kube-proxy addon components via the API server.
   In Kubernetes version 1.11 and later CoreDNS is the default DNS server.
   To install kube-dns instead of CoreDNS, the DNS addon has to be configured in the kubeadm `ClusterConfiguration`.
   For more information about the configuration see the section `Using kubeadm init with a configuration file` below.
   Please note that although the DNS server is deployed, it will not be scheduled until CNI is installed.

   Warning:
   kube-dns usage with kubeadm is deprecated as of v1.18 and will be removed in a future release.
```

### New page

````markdown
---
title: Managing Kubeconfig Files Created by kubeadm
content_type: concept
weight: 45
---

<!-- overview -->
When you create a cluster with `kubeadm init`, the tool writes several kubeconfig
files to the control-plane node. This page explains what each file is for, how to
hand out limited access to other people, and how to keep the files safe.

<!-- body -->
## Files in `/etc/kubernetes`

kubeadm writes the following kubeconfig files in `/etc/kubernetes/`:

| File | Used by |
|------|---------|
| `admin.conf` | the cluster administrator and kubeadm itself |
| `kubelet.conf` | the kubelet on the control-plane node |
| `controller-manager.conf` | the kube-controller-manager |
| `scheduler.conf` | the kube-scheduler |

Each file embeds the address of the API server, the cluster CA certificate, and a
client certificate for a distinct identity. Components therefore authenticate
separately, and you can revoke or rotate one without affecting the others.

## Using the administrator file

On the control-plane node, you can point `kubectl` at the file directly:

```shell
kubectl --kubeconfig /etc/kubernetes/admin.conf get nodes
```

To use the cluster from your own workstation, copy the file to a safe location and
set the environment variable:

```shell
scp root@control-plane:/etc/kubernetes/admin.conf ./cluster.conf
export KUBECONFIG=$PWD/cluster.conf
kubectl get nodes
```

The credentials in the administrator file grant full access to the cluster.
Treat the file like a root password.

## Giving other people access

Do not share the administrator file with every operator. Create a separate
kubeconfig for each person with `kubeadm kubeconfig user`:

```shell
kubeadm kubeconfig user --client-name=operator-a --org=ops-team > operator-a.conf
```

The command signs a client certificate with the cluster CA and writes a ready-to-use
kubeconfig to standard output. The certificate has the given client name as its user
name and the given organization as its group. Bind a role to that group with RBAC to
grant only the permissions the person needs:

```shell
kubectl create clusterrolebinding ops-team-view \
  --clusterrole=view --group=ops-team
```

Use `--validity-period` to limit how long the generated certificate stays valid.

## Certificate lifetime

The client certificates embedded in the kubeconfig files are valid for one year by
default. Check their expiry with:

```shell
kubeadm certs check-expiration
```

The output lists the embedded certificates for the administrator, controller manager
and scheduler files alongside the certificates stored in `/etc/kubernetes/pki`.
Renew them before they expire, either by upgrading the control plane or with:

```shell
kubeadm certs renew all
```

After a renewal, restart the control-plane static Pods so that they load the
renewed files. Remember to copy the renewed administrator file again to any
workstation that holds a copy.

## Storing the files safely

Follow these practices for the generated kubeconfig files:

* Keep the permissions of the files restricted to the root user.
* Do not commit them to a source repository or paste them into chat.
* Remove copies from workstations that no longer need access.
* Prefer per-user certificates or an external identity provider for day-to-day
  work, and keep the administrator file for recovery.

## Regenerating a missing file

If one of the kubeconfig files is lost, you can regenerate it with the kubeconfig
phase of `kubeadm init`:

```shell
kubeadm init phase kubeconfig all
```

To regenerate a single file, name the specific phase, such as
`kubeadm init phase kubeconfig kubelet`. The command reads the CA from
`/etc/kubernetes/pki`, so the CA files must still be present. Existing files with
valid certificates are kept, so delete the file that you want to regenerate first.

## Caveats

* The kubeconfig files refer to the API server by the control-plane endpoint
  given at init time. If you later place a load balancer in front of the API
  server, regenerate the files so they point at the correct address.
* Copying a kubeconfig from one cluster to another does not work, because the CA
  differs.

## {{% heading "whatsnext" %}}

* Read the [kubeadm init reference](/docs/reference/setup-tools/kubeadm/kubeadm-init/).
* Learn about [kubeadm init phase](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/).
* See [certificate management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).

````

## Item 4d03ce7e27

### Existing text (from `contribute/review/for-approvers.md`)

```markdown
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
```

### New page

````markdown
---
title: Working With Prow Commands on Pull Requests
content_type: concept
weight: 35
---

<!-- overview -->

SIG Docs uses comment commands to drive the review process on GitHub pull requests.
This page describes practical habits for using these commands well: when to apply each one,
how they interact with labels, and how to recover when a command does not do what you expect.

<!-- body -->

## How comment commands work

You write a command on its own line in a pull request comment. A bot reads the comment,
checks whether your GitHub account is allowed to run that command, and then applies or
removes labels or changes the state of the pull request. Replies from the bot appear as
comments a few seconds later.

Only the first word of a line is parsed as a command. Put one command per line and add any
explanation on a separate line:

```
/lgtm
Thanks for the clear examples.
```

## Commands you will use most

| Command | Typically run by | Effect |
|---------|------------------|--------|
| `/lgtm` | Reviewers | Marks the change as technically reviewed |
| `/approve` | Approvers | Approves a PR for merging |
| `/hold` | Reviewers and approvers | Blocks merging until the hold is released |
| `/hold cancel` | The person who set the hold | Removes the block |
| `/assign @user` | Anyone | Requests a review from a specific person |
| `/close` | Authors and approvers | Closes the pull request |

## Order of operations

A pull request merges when it carries the labels that the automation requires and has no
blocking labels. A common sequence looks like this:

1. The author opens the PR and the preview build runs.
2. A reviewer reads the change, leaves comments, and later adds `/lgtm`.
3. An approver confirms that the change fits the content guidelines and adds `/approve`.
4. The automation sees both labels and merges the PR.

If either label is missing, the PR waits. If the author pushes more commits after the
`/lgtm`, the reviewer label can be dropped by the bot, and a reviewer must look at the
change again.

## Using /hold effectively

Use `/hold` when a pull request is correct but should not merge yet, for example because
it depends on a release date or on another PR. Add a short explanation in the same comment
block so that others understand the reason:

```
/hold
Waiting for the feature branch to be cut.
```

Remember to release the hold with `/hold cancel`. A forgotten hold is one of the most common
reasons a finished PR stays open.

## Working with labels

Labels show the state of a PR at a glance. Filter the PR list in GitHub by label to find
work that matches your role:

* Reviewers can look for PRs without an `lgtm` label.
* Approvers can look for PRs that have `lgtm` but lack an `approved` label.
* Anyone can look for PRs that carry `do-not-merge/hold` to see what is blocked.

## When a command seems to do nothing

If the bot does not react to your comment, check the following:

* The command is spelled correctly and begins at the start of its line.
* The command is outside a quoted block or code fence, which the bot ignores.
* You are a member of the organization and have the role that the command requires.
* The bot is not delayed. Wait a minute and refresh the page.

If the problem persists, ask in the SIG Docs channel for help rather than repeating the
command many times, which creates noise for other reviewers.

## Good practice for authors

* Keep PRs small so reviewers can finish them in one sitting.
* Respond to review comments by pushing commits or replying, and resolve conversations.
* Do not add commands that your role does not allow; the bot will reply with an error and the comment adds clutter.

## {{% heading "whatsnext" %}}

* Read about [roles and responsibilities](/docs/contribute/participate/roles-and-responsibilities/).
* Read about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).

````

## Item a6cdee9f52

### Existing text (from `tasks/administer-cluster/dns-custom-nameservers.md`)

```markdown
If you don't want this, or if you want a different DNS config for pods, you can
use the kubelet's `--resolv-conf` flag. Set this flag to "" to prevent Pods from
inheriting DNS. Set it to a valid file path to specify a file other than
`/etc/resolv.conf` for DNS inheritance.
```

### New page

````markdown
---
reviewers:
- bowei
- zihongz
title:  Debugging DNS Resolution
content_type: task
min-kubernetes-server-version: v1.6
---

<!-- overview -->
This page provides hints on diagnosing DNS problems.

## {{% heading "prerequisites" %}}

{{< include "task-tutorial-prereqs.md" >}}  
Your cluster must be configured to use the CoreDNS
{{< glossary_tooltip text="addon" term_id="addons" >}} or its precursor,
kube-dns.  

{{% version-check %}}

<!-- steps -->

### Create a simple Pod to use as a test environment

{{< codenew file="admin/dns/dnsutils.yaml" >}}

Use that manifest to create a Pod:

```shell
kubectl apply -f https://k8s.io/examples/admin/dns/dnsutils.yaml
```
```
pod/dnsutils created
```
…and verify its status:
```shell
kubectl get pods dnsutils
```
```
NAME      READY     STATUS    RESTARTS   AGE
dnsutils   1/1       Running   0          <some-time>
```

Once that Pod is running, you can exec `nslookup` in that environment.
If you see something like the following, DNS is working correctly.

```shell
kubectl exec -i -t dnsutils -- nslookup kubernetes.default
```
```
Server:    10.0.0.10
Address 1: 10.0.0.10

Name:      kubernetes.default
Address 1: 10.0.0.1
```

If the `nslookup` command fails, check the following:

### Check the local DNS configuration first

Take a look inside the resolv.conf file.
(See [Inheriting DNS from the node](/docs/tasks/administer-cluster/dns-custom-nameservers/#inheriting-dns-from-the-node) and
[Known issues](#known-issues) below for more information)

```shell
kubectl exec -ti dnsutils -- cat /etc/resolv.conf
```

Verify that the search path and name server are set up like the following
(note that search path may vary for different cloud providers):

```
search default.svc.cluster.local svc.cluster.local cluster.local google.internal c.gce_project_id.internal
nameserver 10.0.0.10
options ndots:5
```

Errors such as the following indicate a problem with the CoreDNS (or kube-dns)
add-on or with associated Services:

```shell
kubectl exec -i -t dnsutils -- nslookup kubernetes.default
```
```
Server:    10.0.0.10
Address 1: 10.0.0.10

nslookup: can't resolve 'kubernetes.default'
```

or

```shell
kubectl exec -i -t dnsutils -- nslookup kubernetes.default
```
```
Server:    10.0.0.10
Address 1: 10.0.0.10 kube-dns.kube-system.svc.cluster.local

nslookup: can't resolve 'kubernetes.default'
```

### Check if the DNS pod is running

Use the `kubectl get pods` command to verify that the DNS pod is running.

```shell
kubectl get pods --namespace=kube-system -l k8s-app=kube-dns
```
```
NAME                       READY     STATUS    RESTARTS   AGE
...
coredns-7b96bf9f76-5hsxb   1/1       Running   0           1h
coredns-7b96bf9f76-mvmmt   1/1       Running   0           1h
...
```

{{< note >}}
The value for label `k8s-app` is `kube-dns` for both CoreDNS and kube-dns deployments.
{{< /note >}}


If you see that no CoreDNS Pod is running or that the Pod has failed/completed,
the DNS add-on may not be deployed by default in your current environment and you
will have to deploy it manually.

### Check for errors in the DNS pod

Use the `kubectl logs` command to see logs for the DNS containers.

For CoreDNS:
```shell
kubectl logs --namespace=kube-system -l k8s-app=kube-dns
```

Here is an example of a healthy CoreDNS log:

```
.:53
2018/08/15 14:37:17 [INFO] CoreDNS-1.2.2
2018/08/15 14:37:17 [INFO] linux/amd64, go1.10.3, 2e322f6
CoreDNS-1.2.2
linux/amd64, go1.10.3, 2e322f6
2018/08/15 14:37:17 [INFO] plugin/reload: Running configuration MD5 = 24e6c59e83ce706f07bcc82c31b1ea1c
```

See if there are any suspicious or unexpected messages in the logs.

### Is DNS service up?

Verify that the DNS service is up by using the `kubectl get service` command.

```shell
kubectl get svc --namespace=kube-system
```
```
NAME         TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)             AGE
...
kube-dns     ClusterIP   10.0.0.10      <none>        53/UDP,53/TCP        1h
...
```

{{< note >}}
The service name is `kube-dns` for both CoreDNS and kube-dns deployments.
{{< /note >}}



If you have created the Service or in the case it should be created by default
but it does not appear, see
[debugging Services](/docs/tasks/debug-application-cluster/debug-service/) for
more information.

### Are DNS endpoints exposed?

You can verify that DNS endpoints are exposed by using the `kubectl get endpoints`
command.

```shell
kubectl get endpoints kube-dns --namespace=kube-system
```
```
NAME       ENDPOINTS                       AGE
kube-dns   10.180.3.17:53,10.180.3.17:53    1h
```

If you do not see the endpoints, see the endpoints section in the
[debugging Services](/docs/tasks/debug-application-cluster/debug-service/) documentation.

For additional Kubernetes DNS examples, see the
[cluster-dns examples](https://github.com/kubernetes/examples/tree/master/staging/cluster-dns)
in the Kubernetes GitHub repository.

### Are DNS queries being received/processed?

You can verify if queries are being received by CoreDNS by adding the `log` plugin to the CoreDNS configuration (aka Corefile).
The CoreDNS Corefile is held in a {{< glossary_tooltip text="ConfigMap" term_id="configmap" >}} named `coredns`. To edit it, use the command:

```
kubectl -n kube-system edit configmap coredns
```

Then add `log` in the Corefile section per the example below:

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: coredns
  namespace: kube-system
data:
  Corefile: |
    .:53 {
        log
        errors
        health
        kubernetes cluster.local in-addr.arpa ip6.arpa {
          pods insecure
          upstream
          fallthrough in-addr.arpa ip6.arpa
        }
        prometheus :9153
        forward . /etc/resolv.conf
        cache 30
        loop
        reload
        loadbalance
    }
```

After saving the changes, it may take up to minute or two for Kubernetes to propagate these changes to the CoreDNS pods.

Next, make some queries and view the logs per the sections above in this document. If CoreDNS pods are receiving the queries, you should see them in the logs.

Here is an example of a query in the log:

```
.:53
2018/08/15 14:37:15 [INFO] CoreDNS-1.2.0
2018/08/15 14:37:15 [INFO] linux/amd64, go1.10.3, 2e322f6
CoreDNS-1.2.0
linux/amd64, go1.10.3, 2e322f6
2018/09/07 15:29:04 [INFO] plugin/reload: Running configuration MD5 = 162475cdf272d8aa601e6fe67a6ad42f
2018/09/07 15:29:04 [INFO] Reloading complete
172.17.0.18:41675 - [07/Sep/2018:15:29:11 +0000] 59925 "A IN kubernetes.default.svc.cluster.local. udp 54 false 512" NOERROR qr,aa,rd,ra 106 0.000066649s
```

## Known issues

Some Linux distributions (e.g. Ubuntu) use a local DNS resolver by default (systemd-resolved).
Systemd-resolved moves and replaces `/etc/resolv.conf` with a stub file that can cause a fatal forwarding
loop when resolving names in upstream servers. This can be fixed manually by using kubelet's `--resolver-config` flag
to point to the correct `resolv.conf` (With `systemd-resolved`, this is `/run/systemd/resolve/resolv.conf`).
kubeadm automatically detects `systemd-resolved`, and adjusts the kubelet flags accordingly.
Starting with Kubernetes v1.21, the kubelet's `--resolver-config` flag replaces `--resolv-conf`; `--resolv-conf` is no longer supported.

Kubernetes installs do not configure the nodes' `resolv.conf` files to use the
cluster DNS by default, because that process is inherently distribution-specific.
This should probably be implemented eventually.

Linux's libc (a.k.a. glibc) has a limit for the DNS `nameserver` records to 3 by default. What's more, for the glibc versions which are older than glibc-2.17-222 ([the new versions update see this issue](https://access.redhat.com/solutions/58028)), the allowed number of DNS `search` records has been limited to 6 ([see this bug from 2005](https://bugzilla.redhat.com/show_bug.cgi?id=168253)). Kubernetes needs to consume 1 `nameserver` record and 3 `search` records. This means that if a local installation already uses 3 `nameserver`s or uses more than 3 `search`es while your glibc version is in the affected list, some of those settings will be lost. To work around the DNS `nameserver` records limit, the node can run `dnsmasq`, which will provide more `nameserver` entries. You can also use kubelet's `--resolver-config` flag. To fix the DNS `search` records limit, consider upgrading your linux distribution or upgrading to an unaffected version of glibc.

If you are using Alpine version 3.3 or earlier as your base image, DNS may not
work properly due to a known issue with Alpine.
Kubernetes [issue 30215](https://github.com/kubernetes/kubernetes/issues/30215)
details more information on this.

## {{% heading "whatsnext" %}}

- See [Autoscaling the DNS Service in a Cluster](/docs/tasks/administer-cluster/dns-horizontal-autoscaling/).
- Read [DNS for Services and Pods](/docs/concepts/services-networking/dns-pod-service/)


````

## Item 92863e4c2c

### Existing text (from `setup/release/notes.md`)

```markdown
- `TokenRequest` and `TokenRequestProjection` features have been promoted to GA. This feature allows generating service account tokens that are not visible in Secret objects and are tied to the lifetime of a Pod object. See https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/#service-account-token-volume-projection for details on configuring and using this feature. The `TokenRequest` and `TokenRequestProjection` feature gates will be removed in v1.21.
  - kubeadm's kube-apiserver Pod manifest now includes the following flags by default "--service-account-key-file", "--service-account-signing-key-file", "--service-account-issuer". ([#93258](https://github.com/kubernetes/kubernetes/pull/93258), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Auth, Cluster Lifecycle, Storage and Testing]
- A new `nofuzz` go build tag now disables gofuzz support. Release binaries enable this. ([#92491](https://github.com/kubernetes/kubernetes/pull/92491), [@BenTheElder](https://github.com/BenTheElder)) [SIG API Machinery]
- Add WindowsContainerResources and Annotations to CRI-API UpdateContainerResourcesRequest ([#95741](https://github.com/kubernetes/kubernetes/pull/95741), [@katiewasnothere](https://github.com/katiewasnothere)) [SIG Node]
- Add a `serving` and `terminating` condition to the EndpointSlice API.
  `serving` tracks the readiness of endpoints regardless of their terminating state. This is distinct from `ready` since `ready` is only true when pods are not terminating.
  `terminating` is true when an endpoint is terminating. For pods this is any endpoint with a deletion timestamp. ([#92968](https://github.com/kubernetes/kubernetes/pull/92968), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps and Network]
- Add dual-stack Services (alpha). This is a BREAKING CHANGE to an alpha API.
  It changes the dual-stack API wrt Service from a single ipFamily field to 3
  fields: ipFamilyPolicy (SingleStack, PreferDualStack, RequireDualStack),
  ipFamilies (a list of families assigned), and clusterIPs (inclusive of
  clusterIP). Most users do not need to set anything at all, defaulting will
  handle it for them. Services are single-stack unless the user asks for
  dual-stack. This is all gated by the "IPv6DualStack" feature gate. ([#91824](https://github.com/kubernetes/kubernetes/pull/91824), [@khenidak](https://github.com/khenidak)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Add support for hugepages to downward API ([#86102](https://github.com/kubernetes/kubernetes/pull/86102), [@derekwaynecarr](https://github.com/derekwaynecarr)) [SIG API Machinery, Apps, CLI, Network, Node, Scheduling and Testing]
- Adds kubelet alpha feature, `GracefulNodeShutdown` which makes kubelet aware of node system shutdowns and result in graceful termination of pods during a system shutdown. ([#96129](https://github.com/kubernetes/kubernetes/pull/96129), [@bobbypage](https://github.com/bobbypage)) [SIG Node]
- AppProtocol is now GA for Endpoints and Services. The ServiceAppProtocol feature gate will be deprecated in 1.21. ([#96327](https://github.com/kubernetes/kubernetes/pull/96327), [@robscott](https://github.com/robscott)) [SIG Apps and Network]
- Automatic allocation of NodePorts for services with type LoadBalancer can now be disabled by setting the (new) parameter
  Service.spec.allocateLoadBalancerNodePorts=false. The default is to allocate NodePorts for services with type LoadBalancer which is the existing behavior. ([#92744](https://github.com/kubernetes/kubernetes/pull/92744), [@uablrek](https://github.com/uablrek)) [SIG Apps and Network]
- Certain fields on Service objects will be automatically cleared when changing the service's `type` to a mode that does not need those fields. For example, changing from type=LoadBalancer to type=ClusterIP will clear the NodePort assignments, rather than forcing the user to clear them. ([#95196](https://github.com/kubernetes/kubernetes/pull/95196), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, Network and Testing]
- Document that ServiceTopology feature is required to use `service.spec.topologyKeys`. ([#96528](https://github.com/kubernetes/kubernetes/pull/96528), [@andrewsykim](https://github.com/andrewsykim)) [SIG Apps]
- EndpointSlice has a new NodeName field guarded by the EndpointSliceNodeName feature gate.
  - EndpointSlice topology field will be deprecated in an upcoming release.
  - EndpointSlice "IP" address type is formally removed after being deprecated in Kubernetes 1.17.
  - The discovery.k8s.io/v1alpha1 API is deprecated and will be removed in Kubernetes 1.21. ([#96440](https://github.com/kubernetes/kubernetes/pull/96440), [@robscott](https://github.com/robscott)) [SIG API Machinery, Apps and Network]
- External facing API podresources is now available under k8s.io/kubelet/pkg/apis/ ([#92632](https://github.com/kubernetes/kubernetes/pull/92632), [@RenaudWasTaken](https://github.com/RenaudWasTaken)) [SIG Node and Testing]
- Fewer candidates are enumerated for preemption to improve performance in large clusters. ([#94814](https://github.com/kubernetes/kubernetes/pull/94814), [@adtac](https://github.com/adtac))
- Fix conversions for custom metrics. ([#94481](https://github.com/kubernetes/kubernetes/pull/94481), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery and Instrumentation]
- GPU metrics provided by kubelet are now disabled by default. ([#95184](https://github.com/kubernetes/kubernetes/pull/95184), [@RenaudWasTaken](https://github.com/RenaudWasTaken))
- If BoundServiceAccountTokenVolume is enabled, cluster admins can use metric `serviceaccount_stale_tokens_total` to monitor workloads that are depending on the extended tokens. If there are no such workloads, turn off extended tokens by starting `kube-apiserver` with flag `--service-account-extend-token-expiration=false` ([#96273](https://github.com/kubernetes/kubernetes/pull/96273), [@zshihang](https://github.com/zshihang)) [SIG API Machinery and Auth]
- Introduce alpha support for exec-based container registry credential provider plugins in the kubelet. ([#94196](https://github.com/kubernetes/kubernetes/pull/94196), [@andrewsykim](https://github.com/andrewsykim)) [SIG Node and Release]
- Introduces a metric source for HPAs which allows scaling based on container resource usage. ([#90691](https://github.com/kubernetes/kubernetes/pull/90691), [@arjunrn](https://github.com/arjunrn)) [SIG API Machinery, Apps, Autoscaling and CLI]
- Kube-apiserver now deletes expired kube-apiserver Lease objects:
  - The feature is under feature gate `APIServerIdentity`.
  - A flag is added to kube-apiserver: `identity-lease-garbage-collection-check-period-seconds` ([#95895](https://github.com/kubernetes/kubernetes/pull/95895), [@roycaihw](https://github.com/roycaihw)) [SIG API Machinery, Apps, Auth and Testing]
- Kube-controller-manager: volume plugins can be restricted from contacting local and loopback addresses by setting `--volume-host-allow-local-loopback=false`, or from contacting specific CIDR ranges by setting `--volume-host-cidr-denylist` (for example, `--volume-host-cidr-denylist=127.0.0.1/28,feed::/16`) ([#91785](https://github.com/kubernetes/kubernetes/pull/91785), [@mattcary](https://github.com/mattcary)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Migrate scheduler, controller-manager and cloud-controller-manager to use LeaseLock ([#94603](https://github.com/kubernetes/kubernetes/pull/94603), [@wojtek-t](https://github.com/wojtek-t)) [SIG API Machinery, Apps, Cloud Provider and Scheduling]
- Modify DNS-1123 error messages to indicate that RFC 1123 is not followed exactly ([#94182](https://github.com/kubernetes/kubernetes/pull/94182), [@mattfenwick](https://github.com/mattfenwick)) [SIG API Machinery, Apps, Auth, Network and Node]
- Move configurable fsgroup change policy for pods to beta ([#96376](https://github.com/kubernetes/kubernetes/pull/96376), [@gnufied](https://github.com/gnufied)) [SIG Apps and Storage]
- New flag is introduced, i.e. --topology-manager-scope=container|pod.
  The default value is the "container" scope. ([#92967](https://github.com/kubernetes/kubernetes/pull/92967), [@cezaryzukowski](https://github.com/cezaryzukowski)) [SIG Instrumentation, Node and Testing]
- New parameter `defaultingType` for `PodTopologySpread` plugin allows to use k8s defined or user provided default constraints ([#95048](https://github.com/kubernetes/kubernetes/pull/95048), [@alculquicondor](https://github.com/alculquicondor)) [SIG Scheduling]
- NodeAffinity plugin can be configured with AddedAffinity. ([#96202](https://github.com/kubernetes/kubernetes/pull/96202), [@alculquicondor](https://github.com/alculquicondor)) [SIG Node, Scheduling and Testing]
- Promote RuntimeClass feature to GA.
  Promote node.k8s.io API groups from v1beta1 to v1. ([#95718](https://github.com/kubernetes/kubernetes/pull/95718), [@SergeyKanzhelev](https://github.com/SergeyKanzhelev)) [SIG Apps, Auth, Node, Scheduling and Testing]
- Reminder: The labels "failure-domain.beta.kubernetes.io/zone" and "failure-domain.beta.kubernetes.io/region" are deprecated in favor of "topology.kubernetes.io/zone" and "topology.kubernetes.io/region" respectively. All users of the "failure-domain.beta..." labels should switch to the "topology..." equivalents. ([#96033](https://github.com/kubernetes/kubernetes/pull/96033), [@thockin](https://github.com/thockin)) [SIG API Machinery, Apps, CLI, Cloud Provider, Network, Node, Scheduling, Storage and Testing]
- Server Side Apply now treats LabelSelector fields as atomic (meaning the entire selector is managed by a single writer and updated together), since they contain interrelated and inseparable fields that do not merge in intuitive ways. ([#93901](https://github.com/kubernetes/kubernetes/pull/93901), [@jpbetz](https://github.com/jpbetz)) [SIG API Machinery, Auth, CLI, Cloud Provider, Cluster Lifecycle, Instrumentation, Network, Node, Storage and Testing]
- Services will now have a `clusterIPs` field to go with `clusterIP`. `clusterIPs[0]` is a synonym for `clusterIP` and will be syncronized on create and update operations. ([#95894](https://github.com/kubernetes/kubernetes/pull/95894), [@thockin](https://github.com/thockin)) [SIG Network]
- The ServiceAccountIssuerDiscovery feature gate is now Beta and enabled by default. ([#91921](https://github.com/kubernetes/kubernetes/pull/91921), [@mtaufen](https://github.com/mtaufen)) [SIG Auth]
- The status of v1beta1 CRDs without "preserveUnknownFields:false" now shows a violation, "spec.preserveUnknownFields: Invalid value: true: must be false". ([#93078](https://github.com/kubernetes/kubernetes/pull/93078), [@vareti](https://github.com/vareti))
- The usage of mixed protocol values in the same LoadBalancer Service is possible if the new feature gate MixedProtocolLBService is enabled. The feature gate is disabled by default. The user has to enable it for the API Server. ([#94028](https://github.com/kubernetes/kubernetes/pull/94028), [@janosi](https://github.com/janosi)) [SIG API Machinery and Apps]
- This PR will introduce a feature gate CSIServiceAccountToken with two additional fields in `CSIDriverSpec`. ([#93130](https://github.com/kubernetes/kubernetes/pull/93130), [@zshihang](https://github.com/zshihang)) [SIG API Machinery, Apps, Auth, CLI, Network, Node, Storage and Testing]
- Users can try the cronjob controller v2 using the feature gate. This will be the default controller in future releases. ([#93370](https://github.com/kubernetes/kubernetes/pull/93370), [@alaypatel07](https://github.com/alaypatel07)) [SIG API Machinery, Apps, Auth and Testing]
- VolumeSnapshotDataSource moves to GA in 1.20 release ([#95282](https://github.com/kubernetes/kubernetes/pull/95282), [@xing-yang](https://github.com/xing-yang)) [SIG Apps]
- WinOverlay feature graduated to beta ([#94807](https://github.com/kubernetes/kubernetes/pull/94807), [@ksubrmnn](https://github.com/ksubrmnn)) [SIG Windows]
```

### New page

````markdown
---
title: Consuming EndpointSlice conditions
content_type: concept
weight: 47
---

<!-- overview -->
Components that route traffic to Pods read the conditions on each endpoint in an EndpointSlice. This page
describes practical patterns for consuming those conditions and the pitfalls that clients run into. It
complements [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).

<!-- body -->
## Where conditions appear

Each endpoint in the `endpoints` list of an EndpointSlice has a `conditions` object:

```yaml
apiVersion: discovery.k8s.io/v1beta1
kind: EndpointSlice
metadata:
  name: example-abc
  labels:
    kubernetes.io/service-name: example
addressType: IPv4
ports:
  - name: http
    protocol: TCP
    port: 80
endpoints:
  - addresses:
      - "10.1.2.3"
    conditions:
      ready: true
    topology:
      kubernetes.io/hostname: node-1
```

The conditions are optional. A producer might leave a field unset, and a consumer has to decide what an
unset value means.

## Treat an unset condition as true

The API documents the `ready` condition as nullable, and states that a nil value should be interpreted as `true`.
A consumer that checks `conditions.ready == true` and treats everything else as unready will drop endpoints that
a producer chose not to annotate. Write the check as "not explicitly false".

```go
func isReady(ep discovery.Endpoint) bool {
    return ep.Conditions.Ready == nil || *ep.Conditions.Ready
}
```

## Choosing between conditions

A load balancer needs a different answer from a client that tracks drain progress:

* To decide whether to send *new* connections to an endpoint, use `ready`.
* To keep serving existing flows while a Pod shuts down, use `serving` together with `terminating`.
* To discover which endpoints are going away, use `terminating`.

As stated in the main EndpointSlice page, `ready` is NEVER `true` when a Pod is terminating.

## Working across several slices

A Service with many endpoints is split across several EndpointSlices. Consumers should:

1. List slices with the label `kubernetes.io/service-name=<service>` rather than by name.
2. Merge the endpoints of all slices before making a decision.
3. Tolerate the same endpoint appearing in two slices for a short time while the controller rebalances.

Handling duplicates by address and port avoids sending double weight to one backend.

## Watching efficiently

Watch EndpointSlices rather than polling them. A watch gives you each change as it happens, and the
resulting events are smaller than the full Endpoints object of a large Service. When a watch connection
breaks, resume from the last resource version, and fall back to a fresh list if the server reports the
version as too old.

## Debugging conditions

To inspect the conditions of a Service's endpoints:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=example -o yaml
```

To extract only the addresses and their `ready` values:

```shell
kubectl get endpointslices -l kubernetes.io/service-name=example \
  -o jsonpath='{range .items[*].endpoints[*]}{.addresses[0]}{"\t"}{.conditions.ready}{"\n"}{end}'
```

If an endpoint is missing from every slice, check that the Pod matches the Service selector and that it is in a
Running phase with an IP address assigned.

## Publishing not-ready addresses

Services with `spec.publishNotReadyAddresses` set to `true` request that endpoints are published whether or not
their Pods are ready. Headless Services used for peer discovery in stateful systems commonly set it, so that
members can find each other before any of them is ready.

## {{% heading "whatsnext" %}}

* [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/)
* [Service](/docs/concepts/services-networking/service/)
* [Connecting Applications with Services](/docs/concepts/services-networking/connect-applications-service/)

````

## Item 6b173ac0c3

### Existing text (from `concepts/configuration/organize-cluster-access-kubeconfig.md`)

```markdown
By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kubeconfig`](/docs/reference/generated/kubectl/kubectl/) flag.
```

### New page

````markdown
---
title: Protecting and Inspecting kubeconfig Files
content_type: concept
weight: 25
---

<!-- overview -->

A kubeconfig file holds the endpoints and credentials that let a client talk to
one or more clusters. Because it often contains client certificates, tokens or
references to credential plugins, you should treat it with the same care as a
password file. This page describes practices for protecting kubeconfig files and
for checking which settings `kubectl` is actually using.

<!-- body -->

## Restrict file permissions

By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
Wherever the file lives, anyone who can read it may be able to act as the user
it describes. On Linux and macOS, restrict access to the owner:

```shell
chmod 600 $HOME/.kube/config
```

`kubectl` does not enforce these permissions itself, so it is worth checking them
as part of regular host hygiene. A directory that is writable by other users is
also a risk, because another user could replace the file.

## Prefer short-lived credentials

A kubeconfig file can store credentials in several ways:

- embedded certificate and key data (`client-certificate-data`, `client-key-data`)
- a static bearer token
- an `exec` credential plugin that fetches a token on demand

Embedded data is convenient but long-lived. When your cluster supports it, an
`exec` plugin keeps secrets out of the file and limits the damage if the file is
copied. A file that only holds a plugin command and arguments is much less
sensitive than one that holds a private key.

## Inspect the effective configuration

When several kubeconfig files are merged, it can be hard to tell which setting
wins. Use `kubectl config view` to print the merged result:

```shell
kubectl config view
```

By default, secrets such as certificate data and tokens are redacted in this
output. To see only the cluster, user and namespace for the active context, add
`--minify`:

```shell
kubectl config view --minify
```

To print the name of the active context on its own:

```shell
kubectl config current-context
```

Do not add `--raw` when you paste output into a bug report or chat, because it
disables redaction and prints credentials in clear text.

## Use one file per environment

A common pattern is to keep a separate kubeconfig file for each environment, for
example one for development and one for production, and select the file for a
single command with the `--kubeconfig` flag:

```shell
kubectl --kubeconfig=./dev.yaml get nodes
```

This has two advantages. A command run in the wrong terminal cannot reach the
production cluster by accident, and you can hand a limited file to a colleague
or a CI job without sharing your other credentials.

When you need several files at once, list them in the `KUBECONFIG` environment
variable. Keep the list short, and remember that the order matters when the
same context name appears in more than one file.

## Avoid committing kubeconfig files

Never commit a kubeconfig file to a source repository, even a private one.
Add the file name to your ignore list, and store files for automation in your
secret management system. If a file is exposed, rotate the credentials it
contains, and revoke the matching client certificate or token on the cluster
side, because removing the file from history is not enough.

## Namespaces and contexts

A context can name a default namespace. Setting it avoids repeating `--namespace`
on every command:

```shell
kubectl config set-context --current --namespace=my-team
```

This edits the file that `kubectl` selected, so check which file that is before
you run it. A surprising namespace is a frequent cause of "resource not found"
errors, so when a command behaves unexpectedly, run `kubectl config view --minify`
and read the `namespace` field.

## Troubleshooting

If `kubectl` reports that it cannot connect to `localhost:8080`, it has found no
usable cluster configuration. Check, in this order:

1. Whether the `KUBECONFIG` environment variable is set to a path that exists.
1. Whether a `--kubeconfig` flag is in a shell alias or wrapper script.
1. Whether the file is readable by your user.
1. Whether the file contains a `current-context` that matches an entry in `contexts`.

An unreadable or empty file produces the same symptom as a missing one, so
verifying permissions and contents is usually faster than reinstalling tools.

## {{% heading "whatsnext" %}}

* Read [Organizing Cluster Access Using kubeconfig Files](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
* Read [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)

````

## Item a53a8836b8

### Existing text (from `concepts/workloads/controllers/job.md`)

```markdown
There are situations where you want to fail a Job after some amount of retries
due to a logical error in configuration etc.
To do so, set `.spec.backoffLimit` to specify the number of retries before
considering a Job as failed. The back-off limit is set by default to 6. Failed
Pods associated with the Job are recreated by the Job controller with an
exponential back-off delay (10s, 20s, 40s ...) capped at six minutes. The
back-off count is reset when a Job's Pod is deleted or successful without any
other Pods for the Job failing around that time.
```

### New page

````markdown
---
title: Pod Lifecycle
content_type: concept
weight: 30
---

<!-- overview -->

This page describes the lifecycle of a Pod. Pods follow a defined lifecycle, starting
in the `Pending` [phase](#pod-phase), moving through `Running` if at least one
of its primary containers starts OK, and then through either the `Succeeded` or
`Failed` phases depending on whether any container in the Pod terminated in failure.

Whilst a Pod is running, the kubelet is able to restart containers to handle some
kind of faults. Within a Pod, Kubernetes tracks different container
[states](#container-states) and determines what action to take to make the Pod
healthy again.

In the Kubernetes API, Pods have both a specification and an actual status. The
status for a Pod object consists of a set of [Pod conditions](#pod-conditions).
You can also inject [custom readiness information](#pod-readiness-gate) into the
condition data for a Pod, if that is useful to your application.

Pods are only [scheduled](/docs/concepts/scheduling-eviction/) once in their lifetime.
Once a Pod is scheduled (assigned) to a Node, the Pod runs on that Node until it stops
or is [terminated](#pod-termination).

<!-- body -->

## Pod lifetime

Like individual application containers, Pods are considered to be relatively
ephemeral (rather than durable) entities. Pods are created, assigned a unique
ID ([UID](/docs/concepts/overview/working-with-objects/names/#uids)), and scheduled
to nodes where they remain until termination (according to restart policy) or
deletion.
If a {{< glossary_tooltip term_id="node" >}} dies, the Pods scheduled to that node
are [scheduled for deletion](#pod-garbage-collection) after a timeout period.

Pods do not, by themselves, self-heal. If a Pod is scheduled to a
{{< glossary_tooltip text="node" term_id="node" >}} that then fails,
or if the scheduling operation itself fails, the Pod is deleted; likewise, a Pod won't
survive an eviction due to a lack of resources or Node maintenance. Kubernetes uses a
higher-level abstraction, called a
{{< glossary_tooltip term_id="controller" text="controller" >}}, that handles the work of
managing the relatively disposable Pod instances.

A given Pod (as defined by a UID) is never "rescheduled" to a different node; instead,
that Pod can be replaced by a new, near-identical Pod, with even the same name if
desired, but with a different UID.

When something is said to have the same lifetime as a Pod, such as a
{{< glossary_tooltip term_id="volume" text="volume" >}},
that means that the thing exists as long as that specific Pod (with that exact UID)
exists. If that Pod is deleted for any reason, and even if an identical replacement
is created, the related thing (a volume, in this example) is also destroyed and
created anew.

{{< figure src="/images/docs/pod.svg" title="Pod diagram" width="50%" >}}

*A multi-container Pod that contains a file puller and a
web server that uses a persistent volume for shared storage between the containers.*

## Pod phase

A Pod's `status` field is a
[PodStatus](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#podstatus-v1-core)
object, which has a `phase` field.

The phase of a Pod is a simple, high-level summary of where the Pod is in its
lifecycle. The phase is not intended to be a comprehensive rollup of observations
of container or Pod state, nor is it intended to be a comprehensive state machine.

The number and meanings of Pod phase values are tightly guarded.
Other than what is documented here, nothing should be assumed about Pods that
have a given `phase` value.

Here are the possible values for `phase`:

Value       | Description
:-----------|:-----------
`Pending`   | The Pod has been accepted by the Kubernetes cluster, but one or more of the containers has not been set up and made ready to run. This includes time a Pod spends waiting to be scheduled as well as the time spent downloading container images over the network.
`Running`   | The Pod has been bound to a node, and all of the containers have been created. At least one container is still running, or is in the process of starting or restarting.
`Succeeded` | All containers in the Pod have terminated in success, and will not be restarted.
`Failed`    | All containers in the Pod have terminated, and at least one container has terminated in failure. That is, the container either exited with non-zero status or was terminated by the system.
`Unknown`   | For some reason the state of the Pod could not be obtained. This phase typically occurs due to an error in communicating with the node where the Pod should be running.

If a node dies or is disconnected from the rest of the cluster, Kubernetes
applies a policy for setting the `phase` of all Pods on the lost node to Failed.

## Container states

As well as the [phase](#pod-phase) of the Pod overall, Kubernetes tracks the state of
each container inside a Pod. You can use
[container lifecycle hooks](/docs/concepts/containers/container-lifecycle-hooks/) to
trigger events to run at certain points in a container's lifecycle.

Once the {{< glossary_tooltip text="scheduler" term_id="kube-scheduler" >}}
assigns a Pod to a Node, the kubelet starts creating containers for that Pod
using a {{< glossary_tooltip text="container runtime" term_id="container-runtime" >}}.
There are three possible container states: `Waiting`, `Running`, and `Terminated`.

To check the state of a Pod's containers, you can use
`kubectl describe pod <name-of-pod>`. The output shows the state for each container
within that Pod.

Each state has a specific meaning:

### `Waiting` {#container-state-waiting}

If a container is not in either the `Running` or `Terminated` state, it is `Waiting`.
A container in the `Waiting` state is still running the operations it requires in
order to complete start up: for example, pulling the container image from a container
image registry, or applying {{< glossary_tooltip text="Secret" term_id="secret" >}}
data.
When you use `kubectl` to query a Pod with a container that is `Waiting`, you also see
a Reason field to summarize why the container is in that state.

### `Running` {#container-state-running}

The `Running` status indicates that a container is executing without issues. If there
was a `postStart` hook configured, it has already executed and finished. When you use
`kubectl` to query a Pod with a container that is `Running`, you also see information
about when the container entered the `Running` state.

### `Terminated` {#container-state-terminated}

A container in the `Terminated` state began execution and then either ran to
completion or failed for some reason. When you use `kubectl` to query a Pod with
a container that is `Terminated`, you see a reason, an exit code, and the start and
finish time for that container's period of execution.

If a container has a `preStop` hook configured, that runs before the container enters
the `Terminated` state.

## Container restart policy {#restart-policy}

The `spec` of a Pod has a `restartPolicy` field with possible values Always, OnFailure,
and Never. The default value is Always.

The `restartPolicy` applies to all containers in the Pod. `restartPolicy` only
refers to restarts of the containers by the kubelet on the same node. After containers
in a Pod exit, the kubelet restarts them with an exponential back-off delay (5s, 10s,
20s, …), that is capped at five minutes. Starting with Kubernetes v1.21, the
back-off sequence begins at 5s instead of 10s; the earlier sequence of 10s, 20s, 40s
is no longer used. Once a container has executed for 10 minutes
without any problems, the kubelet resets the restart backoff timer for that container.

## Pod conditions

A Pod has a PodStatus, which has an array of
[PodConditions](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#podcondition-v1-core)
through which the Pod has or has not passed:

* `PodScheduled`: the Pod has been scheduled to a node.
* `ContainersReady`: all containers in the Pod are ready.
* `Initialized`: all [init containers](/docs/concepts/workloads/pods/init-containers/)
  have started successfully.
* `Ready`: the Pod is able to serve requests and should be added to the load
  balancing pools of all matching Services.

Field name           | Description
:--------------------|:-----------
`type`               | Name of this Pod condition.
`status`             | Indicates whether that condition is applicable, with possible values "`True`", "`False`", or "`Unknown`".
`lastProbeTime`      | Timestamp of when the Pod condition was last probed.
`lastTransitionTime` | Timestamp for when the Pod last transitioned from one status to another.
`reason`             | Machine-readable, UpperCamelCase text indicating the reason for the condition's last transition.
`message`            | Human-readable message indicating details about the last status transition.


### Pod readiness {#pod-readiness-gate}

{{< feature-state for_k8s_version="v1.14" state="stable" >}}

Your application can inject extra feedback or signals into PodStatus:
_Pod readiness_. To use this, set `readinessGates` in the Pod's `spec` to
specify a list of additional conditions that the kubelet evaluates for Pod readiness.

Readiness gates are determined by the current state of `status.condition`
fields for the Pod. If Kubernetes cannot find such a condition in the
`status.conditions` field of a Pod, the status of the condition
is defaulted to "`False`".

Here is an example:

```yaml
kind: Pod
...
spec:
  readinessGates:
    - conditionType: "www.example.com/feature-1"
status:
  conditions:
    - type: Ready                              # a built in PodCondition
      status: "False"
      lastProbeTime: null
      lastTransitionTime: 2018-01-01T00:00:00Z
    - type: "www.example.com/feature-1"        # an extra PodCondition
      status: "False"
      lastProbeTime: null
      lastTransitionTime: 2018-01-01T00:00:00Z
  containerStatuses:
    - containerID: docker://abcd...
      ready: true
...
```

The Pod conditions you add must have names that meet the Kubernetes [label key format](/docs/concepts/overview/working-with-objects/labels/#syntax-and-character-set).


### Status for Pod readiness {#pod-readiness-status}

The `kubectl patch` command does not support patching object status.
To set these `status.conditions` for the pod, applications and
{{< glossary_tooltip term_id="operator-pattern" text="operators">}} should use
the `PATCH` action.
You can use a [Kubernetes client library](/docs/reference/using-api/client-libraries/) to
write code that sets custom Pod conditions for Pod readiness.

For a Pod that uses custom conditions, that Pod is evaluated to be ready **only**
when both the following statements apply:

* All containers in the Pod are ready.
* All conditions specified in `readinessGates` are `True`.

When a Pod's containers are Ready but at least one custom condition is missing or
`False`, the kubelet sets the Pod's [condition](#pod-condition) to `ContainersReady`.

## Container probes

A [Probe](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#probe-v1-core) is a diagnostic
performed periodically by the
[kubelet](/docs/reference/command-line-tools-reference/kubelet/)
on a Container. To perform a diagnostic,
the kubelet calls a
[Handler](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#handler-v1-core) implemented by
the container. There are three types of handlers:

* [ExecAction](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#execaction-v1-core):
  Executes a specified command inside the container. The diagnostic
  is considered successful if the command exits with a status code of 0.

* [TCPSocketAction](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#tcpsocketaction-v1-core):
  Performs a TCP check against the Pod's IP address on
  a specified port. The diagnostic is considered successful if the port is open.

* [HTTPGetAction](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#httpgetaction-v1-core):
  Performs an HTTP `GET` request against the Pod's IP
  address on a specified port and path. The diagnostic is considered successful
  if the response has a status code greater than or equal to 200 and less than 400.

Each probe has one of three results:

* `Success`: The container passed the diagnostic.
* `Failure`: The container failed the diagnostic.
* `Unknown`: The diagnostic failed, so no action should be taken.

The kubelet can optionally perform and react to three kinds of probes on running
containers:

* `livenessProbe`: Indicates whether the container is running. If
   the liveness probe fails, the kubelet kills the container, and the container
   is subjected to its [restart policy](#restart-policy). If a Container does not
   provide a liveness probe, the default state is `Success`.

* `readinessProbe`: Indicates whether the container is ready to respond to requests.
   If the readiness probe fails, the endpoints controller removes the Pod's IP
   address from the endpoints of all Services that match the Pod. The default
   state of readiness before the initial delay is `Failure`. If a Container does
   not provide a readiness probe, the default state is `Success`.

* `startupProbe`: Indicates whether the application within the container is started.
   All other probes are disabled if a startup probe is provided, until it succeeds.
   If the startup probe fails, the kubelet kills the container, and the container
   is subjected to its [restart policy](#restart-policy). If a Container does not
   provide a startup probe, the default state is `Success`.

For more information about how to set up a liveness, readiness, or startup probe,
see [Configure Liveness, Readiness and Startup Probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).

### When should you use a liveness probe?

{{< feature-state for_k8s_version="v1.0" state="stable" >}}

If the process in your container is able to crash on its own whenever it
encounters an issue or becomes unhealthy, you do not necessarily need a liveness
probe; the kubelet will automatically perform the correct action in accordance
with the Pod's `restartPolicy`.

If you'd like your container to be killed and restarted if a probe fails, then
specify a liveness probe, and specify a `restartPolicy` of Always or OnFailure.

### When should you use a readiness probe?

{{< feature-state for_k8s_version="v1.0" state="stable" >}}

If you'd like to start sending traffic to a Pod only when a probe succeeds,
specify a readiness probe. In this case, the readiness probe might be the same
as the liveness probe, but the existence of the readiness probe in the spec means
that the Pod will start without receiving any traffic and only start receiving
traffic after the probe starts succeeding.
If your container needs to work on loading large data, configuration files, or
migrations during startup, specify a readiness probe.

If you want your container to be able to take itself down for maintenance, you
can specify a readiness probe that checks an endpoint specific to readiness that
is different from the liveness probe.

{{< note >}}
If you just want to be able to drain requests when the Pod is deleted, you do not
necessarily need a readiness probe; on deletion, the Pod automatically puts itself
into an unready state regardless of whether the readiness probe exists.
The Pod remains in the unready state while it waits for the containers in the Pod
to stop.
{{< /note >}}

### When should you use a startup probe?

{{< feature-state for_k8s_version="v1.20" state="stable" >}}

Startup probes are useful for Pods that have containers that take a long time to
come into service. Rather than set a long liveness interval, you can configure
a separate configuration for probing the container as it starts up, allowing
a time longer than the liveness interval would allow.

If your container usually starts in more than
`initialDelaySeconds + failureThreshold × periodSeconds`, you should specify a
startup probe that checks the same endpoint as the liveness probe. The default for
`periodSeconds` is 30s. You should then set its `failureThreshold` high enough to
allow the container to start, without changing the default values of the liveness
probe. This helps to protect against deadlocks.

## Termination of Pods {#pod-termination}

Because Pods represent processes running on nodes in the cluster, it is important to
allow those processes to gracefully terminate when they are no longer needed (rather
than being abruptly stopped with a `KILL` signal and having no chance to clean up).

The design aim is for you to be able to request deletion and know when processes
terminate, but also be able to ensure that deletes eventually complete.
When you request deletion of a Pod, the cluster records and tracks the intended grace period
before the Pod is allowed to be forcefully killed. With that forceful shutdown tracking in
place, the {{< glossary_tooltip text="kubelet" term_id="kubelet" >}} attempts graceful
shutdown.

Typically, the container runtime sends a TERM signal to the main process in each
container. Many container runtimes respect the `STOPSIGNAL` value defined in the container
image and send this instead of TERM.
Once the grace period has expired, the KILL signal is sent to any remaining
processes, and the Pod is then deleted from the
{{< glossary_tooltip text="API Server" term_id="kube-apiserver" >}}. If the kubelet or the
container runtime's management service is restarted while waiting for processes to terminate, the
cluster retries from the start including the full original grace period.

An example flow:

1. You use the `kubectl` tool to manually delete a specific Pod, with the default grace period
   (30 seconds).
1. The Pod in the API server is updated with the time beyond which the Pod is considered "dead"
   along with the grace period.
   If you use `kubectl describe` to check on the Pod you're deleting, that Pod shows up as
   "Terminating".
   On the node where the Pod is running: as soon as the kubelet sees that a Pod has been marked
   as terminating (a graceful shutdown duration has been set), the kubelet begins the local Pod
   shutdown process.
   1. If one of the Pod's containers has defined a `preStop`
      [hook](/docs/concepts/containers/container-lifecycle-hooks/#hook-details), the kubelet
      runs that hook inside of the container. If the `preStop` hook is still running after the
      grace period expires, the kubelet requests a small, one-off grace period extension of 2
      seconds.
      {{< note >}}
      If the `preStop` hook needs longer to complete than the default grace period allows,
      you must modify `terminationGracePeriodSeconds` to suit this.
      {{< /note >}}
   1. The kubelet triggers the container runtime to send a TERM signal to process 1 inside each
      container.
      {{< note >}}
      The containers in the Pod receive the TERM signal at different times and in an arbitrary
      order. If the order of shutdowns matters, consider using a `preStop` hook to synchronize.
      {{< /note >}}
1. At the same time as the kubelet is starting graceful shutdown, the control plane removes that
   shutting-down Pod from Endpoints (and, if enabled, EndpointSlice) objects where these represent
   a {{< glossary_tooltip term_id="service" text="Service" >}} with a configured
   {{< glossary_tooltip text="selector" term_id="selector" >}}.
   {{< glossary_tooltip text="ReplicaSets" term_id="replica-set" >}} and other workload resources
   no longer treat the shutting-down Pod as a valid, in-service replica. Pods that shut down slowly
   cannot continue to serve traffic as load balancers (like the service proxy) remove the Pod from
   the list of endpoints as soon as the termination grace period _begins_.
1. When the grace period expires, the kubelet triggers forcible shutdown. The container runtime sends
   `SIGKILL` to any processes still running in any container in the Pod.
   The kubelet also cleans up a hidden `pause` container if that container runtime uses one.
1. The kubelet triggers forcible removal of Pod object from the API server, by setting grace period
   to 0 (immediate deletion).
1. The API server deletes the Pod's API object, which is then no longer visible from any client.

### Forced Pod termination {#pod-termination-forced}

{{< caution >}}
Forced deletions can be potentially disruptive for some workloads and their Pods.
{{< /caution >}}

By default, all deletes are graceful within 30 seconds. The `kubectl delete` command supports
the `--grace-period=<seconds>` option which allows you to override the default and specify your
own value.

Setting the grace period to `0` forcibly and immediately deletes the Pod from the API
server. If the pod was still running on a node, that forcible deletion triggers the kubelet to
begin immediate cleanup.

{{< note >}}
You must specify an additional flag `--force` along with `--grace-period=0` in order to perform force deletions.
{{< /note >}}

When a force deletion is performed, the API server does not wait for confirmation
from the kubelet that the Pod has been terminated on the node it was running on. It
removes the Pod in the API immediately so a new Pod can be created with the same
name. On the node, Pods that are set to terminate immediately will still be given
a small grace period before being force killed.

If you need to force-delete Pods that are part of a StatefulSet, refer to the task
documentation for
[deleting Pods from a StatefulSet](/docs/tasks/run-application/force-delete-stateful-set-pod/).

### Garbage collection of failed Pods {#pod-garbage-collection}

For failed Pods, the API objects remain in the cluster's API until a human or
{{< glossary_tooltip term_id="controller" text="controller" >}} process
explicitly removes them.

The control plane cleans up terminated Pods (with a phase of `Succeeded` or
`Failed`), when the number of Pods exceeds the configured threshold
(determined by `terminated-pod-gc-threshold` in the kube-controller-manager).
This avoids a resource leak as Pods are created and terminated over time.


## {{% heading "whatsnext" %}}

* Get hands-on experience
  [attaching handlers to Container lifecycle events](/docs/tasks/configure-pod-container/attach-handler-lifecycle-event/).

* Get hands-on experience
  [configuring Liveness, Readiness and Startup Probes](/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/).

* Learn more about [container lifecycle hooks](/docs/concepts/containers/container-lifecycle-hooks/).

* For detailed information about Pod / Container status in the API, see [PodStatus](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#podstatus-v1-core)
and
[ContainerStatus](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/#containerstatus-v1-core).

````

## Item 7364297012

### Existing text (from `contribute/review/for-approvers.md`)

```markdown
Prow Command | Role Restrictions | Description
:------------|:------------------|:-----------
`/lgtm` | Anyone, but triggers automation if a Reviewer or Approver uses it | Signals that you've finished reviewing a PR and are satisfied with the changes.
`/approve` | Approvers | Approves a PR for merging.
`/assign` | Reviewers or Approvers | Assigns a person to review or approve a PR
`/close` | Reviewers or Approvers | Closes an issue or PR.
`/hold` | Anyone | Adds the `do-not-merge/hold` label, indicating the PR cannot be automatically merged.
`/hold cancel` | Anyone | Removes the `do-not-merge/hold` label.
```

### New page

````markdown
---
title: Pull Request Review Workflow for SIG Docs
content_type: concept
weight: 40
---

<!-- overview -->

This page walks through the life of a documentation pull request from the first review
to the merge. It describes who does what, which comments drive the automation, and how
to keep the queue moving.

<!-- body -->

## Roles in a review

* **Authors** write the change and respond to feedback.
* **Reviewers** read the change for accuracy and clarity.
* **Approvers** decide that the change fits the content guidelines and is ready for the site.
* **PR wranglers** are approvers on a weekly rotation who watch the whole queue.

Anyone can comment on a pull request. Only people with the matching role can apply
the commands described below.

## Comment commands

The review automation reads commands from pull request comments. Write each command at the
start of its own line.

| Command | Run by | Effect |
|---------|--------|--------|
| `/lgtm` | Reviewers | Records that the change is technically accurate |
| `/merge` | Approvers | Approves a PR for merging |
| `/hold` | Reviewers and approvers | Blocks merging until released |
| `/assign` | Anyone | Asks a specific person to review |
| `/close` | Authors and approvers | Closes the pull request |

The pull request merges once it has both the reviewer's `/lgtm` and the approver's `/merge`.
If an approver also holds reviewer rights, one person may leave both commands.

## Step by step

1. **Open the PR.** Fill in the description and link the related issue.
2. **Wait for checks.** The preview build and the link checker must pass.
3. **Review.** A reviewer leaves comments. The author replies or pushes fixes.
4. **Reviewer sign-off.** When the change is accurate, the reviewer comments `/lgtm`.
5. **Approver sign-off.** An approver reads the change against the content guide and comments `/merge`.
6. **Merge.** The automation merges the pull request without further action.

## What approvers check

Before commenting, an approver verifies that:

* the preview build passes and the rendered page looks right,
* the change follows the [style guide](/docs/contribute/style/style-guide/),
* headings, front matter and links are well formed,
* the PR does not mix unrelated edits,
* any open review thread has been resolved.

## Feedback etiquette

Good review comments are specific and kind. Prefer suggestions the author can accept
in one click over long descriptions. Label minor points as optional, for example with a
`nit:` prefix, so that authors can tell what must change and what may.

```
nit: "setup" is a noun here; the verb is "set up".
```

## Handling stalled pull requests

A PR that gets no response for several weeks is a burden for the queue. The wrangler
on rotation may:

1. Ping the author with a friendly reminder.
2. Offer to finish the change if the author is unavailable.
3. Close the PR with an explanation if it cannot be pursued, inviting the
   author to reopen it later.

## Tips for first-time contributors

* Start with small fixes, such as typos or broken links, to learn the flow.
* Run the site locally to check your change before you open the PR.
* Keep commits focused and write clear commit messages.
* Ask for help in the SIG Docs channel when a step is unclear.

## {{% heading "whatsnext" %}}

* Read about [PR wranglers](/docs/contribute/participate/pr-wranglers/).
* Read about [reviewing pull requests](/docs/contribute/review/reviewing-prs/).

````

## Item c919b7b7f3

### Existing text (from `reference/access-authn-authz/service-accounts-admin.md`)

```markdown
1. If the pod does not have a `serviceAccountName` set, it sets the
   `serviceAccountName` to `default`.
1. It ensures that the `serviceAccountName` referenced by the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.
```

### New page

````markdown
---
title: Service Account Credentials in Pods
content_type: concept
weight: 57
---

<!-- overview -->
Every Pod in a cluster runs with a service account. The credentials of that
account can be placed inside the containers of the Pod so that applications can
call the Kubernetes API. This page explains how credentials reach a container, how
to control whether they do, and how to review what they allow.

<!-- body -->
## How credentials reach a container

When a Pod is created, the service account admission controller selects a service
account for it, using `default` when the Pod does not name one. Unless token
mounting is turned off, it adds a volume that contains the credentials and mounts
it in every container at the following path:

```
/var/run/secrets/kubernetes.io/serviceaccount
```

The directory holds three files: `token`, `ca.crt` and `namespace`. A client
library reads them to find the API server certificate authority, the namespace of
the Pod and a bearer token.

## Controlling token mounting

The field `automountApiToken` controls whether the credentials are mounted. It can
be set on a ServiceAccount, so that it applies to every Pod that uses the account:

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: web-frontend
automountApiToken: false
```

It can also be set in the Pod spec, for a single Pod:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: metrics-sidecar-demo
spec:
  serviceAccountName: web-frontend
  automountApiToken: true
  containers:
  - name: app
    image: registry.example/app:1.0
```

When both are specified, the value in the Pod spec takes precedence over the value
on the ServiceAccount. If neither is set, the credentials are mounted.

## Choosing which workloads receive credentials

Most application containers never call the API. For these workloads, mounted
credentials only add risk, because anyone who can run a command in the container
can read them.

A reasonable policy is:

* Turn off token mounting on the service account of every workload that does not
  use the API.
* Keep it on for controllers, operators and other API clients.
* Give each API client its own service account with the smallest set of
  permissions it needs.

## Reviewing permissions

Use `kubectl auth can-i` with impersonation to list what a service account is
allowed to do:

```shell
kubectl auth can-i --list \
  --as=system:serviceaccount:my-namespace:web-frontend \
  --namespace=my-namespace
```

Every permission in the list is available to any container that mounts the token.
Remove rules that the workload does not use.

## Finding Pods that run as the default account

List the service account of every Pod to find workloads that share the `default`
account:

```shell
kubectl get pods --all-namespaces \
  -o custom-columns=NS:.metadata.namespace,POD:.metadata.name,SA:.spec.serviceAccountName
```

To check a single container for credentials, list the mount directory:

```shell
kubectl exec <pod-name> -- ls /var/run/secrets/kubernetes.io/serviceaccount
```

When token mounting is turned off for the Pod, the directory does not exist.

## Tokens with a limited lifetime

A projected volume can provide a token with a limited lifetime and a specific
audience:

```yaml
volumes:
- name: api-token
  projected:
    sources:
    - serviceAccountToken:
        path: token
        expirationSeconds: 3600
        audience: my-service
```

A token that expires after an hour limits how long a leaked credential is useful.

## Caveats

* Turning off token mounting does not remove the permissions of the service
  account. It only keeps the credentials out of the container.
* A running Pod keeps the volume it was created with. Edits to a ServiceAccount
  affect only Pods that are created afterward.
* Some add-ons expect credentials to be present. Test them in a staging cluster
  before you turn off mounting for their namespace.

## {{% heading "whatsnext" %}}

* Read about [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/).
* Learn how to [configure service accounts for Pods](/docs/tasks/configure-pod-container/configure-service-account/).
* See [RBAC authorization](/docs/reference/access-authn-authz/rbac/).

````

## Item d431db993c

### Existing text (from `reference/access-authn-authz/authentication.md`)

```markdown
* `--service-account-key-file` A file containing a PEM encoded key for signing bearer tokens.
If unspecified, the API server's TLS private key will be used.
* `--service-account-lookup` If enabled, tokens which are deleted from the API will be revoked.
```

### New page

````markdown
---
title: Managing Service Account Token Keys
content_type: concept
weight: 55
---

<!-- overview -->

Service account tokens are signed credentials that let Pods authenticate to the API server. Behind every token is a key pair: a private key that signs tokens and a public key that verifies them. This page explains how to manage those keys in a cluster you operate yourself, including rotation, key sets and a checklist for troubleshooting rejected tokens.

<!-- body -->

## Signing and verification are separate duties

Two components take part when a service account token is used:

* The controller manager creates and signs tokens. It needs the private key, which it reads from the file named by its `--service-account-private-key-file` flag.
* The API server verifies tokens on every request. It needs only public keys.

Keeping these duties apart lets you limit where the private key is stored. Only the nodes that run the controller manager need it. The API server can be given the public half alone.

## Generating a key pair

You can generate an RSA key pair with `openssl`:

```shell
openssl genrsa -out sa.key 2048
openssl rsa -in sa.key -pubout -out sa.pub
```

Store `sa.key` with restricted file permissions and distribute `sa.pub` to every API server. Tools that bootstrap clusters usually create this pair for you and place the files under the cluster's PKI directory.

## Running several API servers

In a highly available control plane, every API server must be able to verify every token, regardless of which API server issued the request. Distribute the same public key set to all of them. If one API server holds a different key set, clients see tokens that are accepted by one replica and rejected by another, and the symptom appears intermittent.

## Rotating keys without downtime

Rotation is safest when old tokens keep working while new ones are issued with the replacement key. The usual sequence is:

1. Generate a second key pair.
2. Add the second public key to the verification key files on every API server, so that tokens signed by either key are accepted. Restart the API servers one at a time.
3. Switch the controller manager to sign with the second private key and restart it.
4. Wait until all tokens signed with the first key have expired or been replaced. Bound tokens issued through the TokenRequest API have a limited lifetime, so this step usually takes hours rather than weeks.
5. Remove the first public key from the API servers.

A key file may contain more than one public key, which makes step 2 a single file edit.

## Checking what a token was signed with

A token is a JSON Web Token with three dot-separated parts. The first part is a header, and it can include a key identifier. You can decode the header to see which key signed a token:

```shell
echo "<token-header-part>" | base64 -d
```

Decode only the header and claims. Never paste a real token into an external website, because anyone who holds a valid token can act as the service account.

## Troubleshooting rejected tokens

If requests fail with an authentication error, check these items:

* The public key on the API server matches the private key used by the controller manager.
* The issuer in the token claims matches the issuer configured on the API server.
* The token has not expired, and the Secret or projected volume that holds it still exists.
* The system clock on the API server is correct, because validity is judged against the clock.
* The key file is readable by the API server process.

The API server logs an authentication failure with a short reason. Raise log verbosity temporarily if the reason is not clear, and lower it again afterwards.

## Protecting the keys

Treat the private key like the root of trust for in-cluster identity. Anyone who holds it can mint a token for any service account, including highly privileged ones. Keep it out of container images and version control, restrict access to control plane hosts, and back it up in an encrypted store.

## {{% heading "whatsnext" %}}

* Read about [authenticating](/docs/reference/access-authn-authz/authentication/)
* Read about [managing service accounts](/docs/reference/access-authn-authz/service-accounts-admin/)

````

## Item 67b42cd633

### Existing text (from `concepts/storage/volume-snapshot-classes.md`)

```markdown
If the deletionPolicy is `Delete`, then the underlying storage snapshot will be deleted along with the VolumeSnapshotContent object. If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.
```

### New page

````markdown
---
title: Working with Snapshot Contents
content_type: concept
weight: 42
---

<!-- overview -->

Volume snapshots in Kubernetes are made of two API objects that work as a pair: the
namespaced VolumeSnapshot that users create, and the cluster-scoped VolumeSnapshotContent
that represents the real snapshot in the storage system. This page explains how
to inspect these objects, how their deletion behavior is decided, and how to
reuse an existing snapshot in a different namespace.

It assumes that you are familiar with [volume snapshots](/docs/concepts/storage/volume-snapshots/)
and [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).

<!-- body -->

## Finding the content behind a snapshot

A VolumeSnapshot reports the name of the VolumeSnapshotContent that it is bound to in its
status. To read it:

```shell
kubectl get volumesnapshot my-snapshot -n my-namespace \
  -o jsonpath='{.status.boundVolumeSnapshotContentName}'
```

You can then look at the content object, which shows the driver, the handle of the snapshot
in the storage system, and the deletion policy:

```shell
kubectl get volumesnapshotcontent <content-name> -o yaml
```

The `status.snapshotHandle` field holds the identifier that the storage system uses.
Keep this value if you need to find the snapshot outside of Kubernetes, for example in the
console of a storage provider.

## Where the deletion policy comes from

For a dynamically provisioned snapshot, the VolumeSnapshotContent copies its
`deletionPolicy` from the VolumeSnapshotClass at the time of creation. This
has two consequences:

- Editing the class afterwards does not alter the contents that already exist.
- To alter the behavior for an existing snapshot, edit the `spec.deletionPolicy` of its
  VolumeSnapshotContent directly.

If the deletionPolicy is `Retain`, then both the underlying snapshot and VolumeSnapshotContent remain.

For snapshots that an administrator creates by hand (pre-provisioned snapshots), the
administrator writes the VolumeSnapshotContent, so the policy is whatever the
administrator specifies.

## Listing contents that have no snapshot

Over time, a cluster can accumulate VolumeSnapshotContent objects whose VolumeSnapshot
no longer exists. You can find them with a query like this:

```shell
kubectl get volumesnapshotcontent \
  -o custom-columns=NAME:.metadata.name,POLICY:.spec.deletionPolicy,SNAPSHOT:.spec.volumeSnapshotRef.name,NAMESPACE:.spec.volumeSnapshotRef.namespace
```

Compare the `SNAPSHOT` and `NAMESPACE` columns with the VolumeSnapshot objects that exist.
A content object that refers to a snapshot that is gone is a candidate for review, because
the storage behind it may still consume capacity and cost money.

## Reusing a snapshot in another namespace

A VolumeSnapshot cannot be shared across namespaces, but the data can be. An
administrator can bind a new VolumeSnapshot to an existing VolumeSnapshotContent
in these steps:

1. Note the `snapshotHandle` and the driver name of the content you want to reuse.
1. Create a pre-provisioned VolumeSnapshotContent that refers to that handle and names
   the target VolumeSnapshot and namespace in `spec.volumeSnapshotRef`.
1. Create the VolumeSnapshot in the target namespace and set
   `spec.source.volumeSnapshotContentName` to the name of the content.

```yaml
apiVersion: snapshot.storage.k8s.io/v1beta1
kind: VolumeSnapshotContent
metadata:
  name: reused-content
spec:
  deletionPolicy: Delete
  driver: example.csi.vendor.com
  source:
    snapshotHandle: snap-0123456789
  volumeSnapshotRef:
    name: reused-snapshot
    namespace: team-b
```

Choose the deletion policy of the copy carefully. If two content objects point to the
same snapshot handle and both use `Delete`, removing one of them can delete the data
that the other relies on.

## Restoring from a snapshot

Once the VolumeSnapshot is ready, you create a PersistentVolumeClaim whose `dataSource`
refers to it:

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: restored-claim
spec:
  storageClassName: example-sc
  dataSource:
    name: reused-snapshot
    kind: VolumeSnapshot
    apiGroup: snapshot.storage.k8s.io
  accessModes:
  - ReadWriteOnce
  resources:
    requests:
      storage: 10Gi
```

The requested size must be at least the size of the original volume.

## Good practices

- Record the owner and purpose of manually created contents in labels or annotations.
- Review contents that have no matching snapshot on a regular schedule.
- Test a restore before you rely on a snapshot as a backup.
- Remember that a snapshot stored in the same system as the volume does not protect you
  from a failure of that whole system.

## {{% heading "whatsnext" %}}

* Read about [volume snapshots](/docs/concepts/storage/volume-snapshots/).
* Read about [volume snapshot classes](/docs/concepts/storage/volume-snapshot-classes/).
* Read about [dynamic provisioning](/docs/concepts/storage/dynamic-provisioning/).

````

## Item 19ad5a0acf

### Existing text (from `contribute/participate/roles-and-responsibilities.md`)

```markdown
A `/lgtm` comment from reviewer is binding and triggers automation that adds the `lgtm` label.
```

### New page

````markdown
---
title: Managing Review Labels on a Pull Request
content_type: concept
weight: 35
---

<!-- overview -->
SIG Docs uses labels and chat-style comments to track the state of a pull request. This page describes how review labels behave over the life of a pull request, how to withdraw an approval, and how to read the labels when you triage work.

<!-- body -->

## Labels and comments

Automation watches the comments on every pull request in the `kubernetes/website` repository. A comment that starts with a slash, such as `/lgtm`, is a command. The automation reads the command, checks whether the commenter is allowed to use it, and then changes the labels on the pull request.

Commands have these properties:

* A command must be on a line of its own, at the start of the line.
* A comment can contain more than one command, each on a separate line.
* Text on other lines is ignored by the automation and is read only by people.
* The automation replies with a short comment when it accepts or rejects a command.

## Withdraw a review with `/lgtm cancel`

Sometimes you leave `/lgtm` on a pull request and later find a problem. You can withdraw the label by commenting:

```
/lgtm cancel
```

The automation removes the `lgtm` label and leaves the rest of the pull request unchanged. The command is available to the person who added the label and to other reviewers and approvers. After you withdraw a review, explain the reason in the same comment so that the author knows what to fix:

```
/lgtm cancel
The command in the second code block is missing the namespace flag.
```

## The label is cleared when the branch changes

The `lgtm` label describes the state of the pull request at the moment of review. When the author pushes more commits to the branch, the automation removes the label, because the reviewed content is no longer the content that will be merged. The author or another reviewer must then comment `/lgtm` again after reading the changes.

This has a few practical consequences:

1. Ask the author to finish pushing commits before you leave `/lgtm`.
2. If you only fix a typo for the author, expect to add the comment again.
3. Rebasing a branch also pushes commits, so it clears the label.

Squashing commits before the review reduces the number of times the label is cleared.

## Reading the labels when you triage

When you look at the list of open pull requests, the labels tell you what is left to do:

| Labels present | Meaning |
|---|---|
| `lgtm` only | A reviewer is satisfied, an approver still needs to act |
| `approved` only | An approver is satisfied, a reviewer has not yet commented |
| `lgtm` and `approved` | The pull request is ready to merge |
| Neither label | The pull request is waiting for a review |
| `do-not-merge/hold` | The pull request is blocked until the hold is lifted |

A pull request with both labels merges automatically, unless a hold, a failing check or a merge conflict prevents it.

## Holds

A hold stops the merge even when the pull request has both labels. You can add a hold by commenting:

```
/hold
```

and remove it by commenting:

```
/hold cancel
```

Use a hold when a pull request must wait for another change, for example a release date or the merge of a related pull request. Add a comment that says why the pull request is on hold and what must happen before the hold is lifted.

## Good practice for reviewers

* Read the whole diff before you leave a command.
* Leave `/lgtm` only on a change that you have reviewed for technical accuracy and language.
* Use `/lgtm cancel` as soon as you find that you gave a review too early.
* Give the reason for every hold.
* Check the preview site for the changed pages before you approve.

## {{% heading "whatsnext" %}}

* Read about [roles and responsibilities](/docs/contribute/participate/roles-and-responsibilities/).
* Learn how to [review pull requests](/docs/contribute/review/reviewing-prs/).
* Read about [PR wranglers](/docs/contribute/participate/pr-wranglers/).

````

## Item d185762922

### Existing text (from `reference/setup-tools/kubeadm/kubeadm-config.md`)

```markdown
In Kubernetes v1.13.0 and later to list/pull kube-dns images instead of the CoreDNS image
the `--config` method described [here](/docs/reference/setup-tools/kubeadm/kubeadm-init-phase/#cmd-phase-addon)
has to be used.
```

### New page

````markdown
---
title: Cluster DNS Add-on Behavior in kubeadm
content_type: concept
weight: 56
---

<!-- overview -->

Service discovery in a cluster depends on a DNS add-on. This page describes how
kubeadm deploys the add-on, which add-on it selects for different releases, and
how to inspect the result.

<!-- body -->

## What the DNS add-on does

The DNS add-on watches the Kubernetes API for Services and Endpoints and
answers queries for names such as `my-service.my-namespace.svc.cluster.local`.
Pods are configured by the kubelet to send DNS queries to the Service that
fronts the add-on.

## Which add-on kubeadm installs

On clusters running Kubernetes v1.15.0 or higher, kubeadm installs CoreDNS as the
default DNS add-on. Using kube-dns in these clusters requires explicit handling
in the kubeadm configuration file and during an upgrade, as the default path
deploys CoreDNS.

To see which add-on a cluster runs, list the Deployments in the `kube-system`
namespace:

```shell
kubectl -n kube-system get deployments
```

A CoreDNS cluster shows a Deployment named `coredns`. Both add-ons label their
Pods with `k8s-app=kube-dns`, and both are reached through a Service named
`kube-dns`, so the Service name alone does not tell you which one answers.

## Choosing the add-on in the configuration file

The `dns` section of `ClusterConfiguration` selects the add-on:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
dns:
  type: CoreDNS
```

Leave the section out to take the default. To pull or list the images for the
other add-on, supply the configuration file with the `--config` flag so that
kubeadm knows which add-on to resolve images for:

```shell
kubeadm config images list --config kubeadm-config.yaml
kubeadm config images pull --config kubeadm-config.yaml
```

## Upgrades

During `kubeadm upgrade apply`, kubeadm swaps the DNS add-on Deployment for
the version that matches the target release. If your cluster runs a customized
Corefile, kubeadm carries the customizations over when it can parse them. If it
cannot, the upgrade stops with a message so that you can resolve the conflict
before continuing.

Run the plan step first to see which actions kubeadm will take:

```shell
kubeadm upgrade plan
```

## Inspecting the add-on

Check that the Pods are running and that they have an address in the Pod network:

```shell
kubectl -n kube-system get pods -l k8s-app=kube-dns -o wide
```

Look at the logs of one Pod when lookups fail:

```shell
kubectl -n kube-system logs deployment/coredns
```

## Quick troubleshooting

| Symptom | What to check |
|---------|---------------|
| Pods cannot resolve Service names | DNS Pods are running and the Service has endpoints |
| External names fail but Service names work | The upstream resolvers that the add-on forwards to |
| DNS Pods crash in a loop | The Corefile syntax and a forwarding loop to the node resolver |

## {{% heading "whatsnext" %}}

* Read [kubeadm config](/docs/reference/setup-tools/kubeadm/kubeadm-config/).
* Read [kubeadm upgrade](/docs/reference/setup-tools/kubeadm/kubeadm-upgrade/).
* Read [Debugging DNS Resolution](/docs/tasks/administer-cluster/dns-debugging-resolution/).

````

## Item d3dd3dbc69

### Existing text (from `reference/access-authn-authz/rbac.md`)

```markdown
1. Grant them a role that allows them to create/update Role or ClusterRole objects, as desired.
2. Grant them permission to include specific permissions in the roles they create/update:
    * implicitly, by giving them those permissions (if they attempt to create or modify a Role or ClusterRole with permissions they themselves have not been granted, the API request will be forbidden)
    * or explicitly allow specifying any permission in a `Role` or `ClusterRole` by giving them permission to perform the `escalate` verb on `roles` or `clusterroles` resources in the `rbac.authorization.k8s.io` API group
```

### New page

````markdown
---
title: Inspecting RBAC Objects with kubectl
content_type: concept
weight: 25
---

<!-- overview -->
`kubectl` includes several subcommands that help you inspect and test role-based access
control (RBAC) objects. This page collects usage patterns for listing, describing and
checking roles, and for finding out what a given subject is allowed to do.

<!-- body -->

## Listing RBAC objects

RBAC objects are ordinary API resources, so the usual `kubectl get` commands apply.
`ClusterRole` and `ClusterRoleBinding` objects are cluster-scoped, while `Role` and
`RoleBinding` objects live in a namespace.

```shell
kubectl get clusterroles
kubectl get clusterrolebindings
kubectl get roles,rolebindings --namespace=default
```

To see all four kinds across every namespace, add `--all-namespaces`:

```shell
kubectl get roles,rolebindings --all-namespaces
```

## Finding the API group of a resource

To find out which API group a resource belongs to, use `kubectl api-resources`.
It prints the group in the `APIGROUP` column. You can filter by group with `--api-group`:

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io
```

The `-o wide` option adds the list of supported verbs for each resource, which is
useful when you write a rule for a role.

```shell
kubectl api-resources --api-group=rbac.authorization.k8s.io -o wide
```

## Describing a role

`kubectl describe` prints the rules of a role in a table, one row per rule:

```shell
kubectl describe clusterrole view
```

The columns show the resources, the non-resource URLs, the resource names and the verbs
of each rule. This is easier to read than the full YAML when you want a quick summary.

To see the complete object, use `-o yaml`:

```shell
kubectl get clusterrole view -o yaml
```

## Checking permissions with auth can-i

The `kubectl auth can-i` subcommand asks the API server whether an action is allowed.
Use it to check your own access:

```shell
kubectl auth can-i create deployments --namespace=dev
```

An administrator can check the access of another user or service account with `--as`:

```shell
kubectl auth can-i list secrets --namespace=dev --as=jane-doe
kubectl auth can-i get pods --as=system:serviceaccount:dev:build-bot
```

The command prints `yes` or `no`. The exit status is zero for `yes` and non-zero for `no`,
which makes the command usable in scripts.

### Listing everything you can do

Use the `--list` option to print all the actions that are allowed in a namespace:

```shell
kubectl auth can-i --list --namespace=dev
```

## Creating roles from the command line

For quick experiments, `kubectl` can create roles and bindings without a manifest:

```shell
kubectl create role pod-reader --verb=get,list,watch --resource=pods
kubectl create rolebinding read-pods --role=pod-reader --user=jane-doe
```

Add `--dry-run=client -o yaml` to print the generated manifest without creating anything.
This is a convenient way to produce a starting point that you then keep in version control.

```shell
kubectl create clusterrole node-reader --verb=get,list,watch --resource=nodes \
  --dry-run=client -o yaml > node-reader.yaml
```

## Caveats

* `kubectl auth can-i` reflects the decision of the configured authorizers at the time of the
  call. It does not show admission control decisions.
* Roles that use aggregation labels can change when other roles are added, so a described
  role may list rules that were not written into it directly.
* The `--as` option requires permission to impersonate the named user.

## Good practices

* Keep role manifests in version control and apply them with `kubectl apply`.
* Check access with `auth can-i` after creating or editing a role.
* Prefer namespaced roles when the access is limited to a single namespace.

## {{% heading "whatsnext" %}}

* Read [Overview of kubectl](/docs/reference/kubectl/overview/).
* Read [Using RBAC Authorization](/docs/reference/access-authn-authz/rbac/).

````

## Item c84a70a8e8

### Existing text (from `concepts/services-networking/endpoint-slices.md`)

```markdown
* `kubernetes.io/hostname` - The name of the Node this endpoint is on.
* `topology.kubernetes.io/zone` - The zone this endpoint is in.
* `topology.kubernetes.io/region` - The region this endpoint is in.
```

### New page

````markdown
---
title: Well-Known Labels for Service Routing
content_type: concept
weight: 60
---

<!-- overview -->

This page lists the node labels that Kubernetes components use to describe
where a machine is located, and explains how Services and EndpointSlices use
them. Knowing the labels helps you prepare nodes on bare metal and verify
the setup in a cloud cluster.

<!-- body -->

## Location labels on Nodes

A Node can carry labels that describe its place in the infrastructure. Three
labels are used to route and to schedule:

* `kubernetes.io/hostname` identifies the individual machine.
* `topology.kubernetes.io/availability-zone` identifies the zone in which the
  machine runs. This is the well-known zone label.
* `topology.kubernetes.io/region` identifies the region that contains the zone.

In a cloud cluster, the cloud provider integration sets the zone and region
labels when it registers the Node. On bare metal, an administrator adds them.

## Inspect the labels

Show the location labels of every Node as columns:

```shell
kubectl get nodes -L topology.kubernetes.io/availability-zone -L topology.kubernetes.io/region
```

To show all labels of one Node:

```shell
kubectl get node my-node --show-labels
```

## Label a Node by hand

Use `kubectl label` to set a value:

```shell
kubectl label node my-node topology.kubernetes.io/availability-zone=zone-a
```

Values are compared as exact strings, so use the same spelling on every Node
of the same zone.

## How EndpointSlices use the zone label

An EndpointSlice records the location of each endpoint. For an endpoint
that runs on a Node with location labels, the slice carries a `topology`
map. This map includes the following entries:

* `kubernetes.io/hostname` is the name of the Node that hosts the endpoint.
* `topology.kubernetes.io/availability-zone` is the zone that the endpoint is in.
* `topology.kubernetes.io/region` is the region that the endpoint is in.

A client such as a proxy can compare these entries with its own location to
prefer nearby endpoints.

## Use the labels in scheduling

The same label can serve as a topology key in Pod scheduling rules. This
example asks the scheduler to keep replicas of an application out of the
same zone:

```yaml
spec:
  affinity:
    podAntiAffinity:
      preferredDuringSchedulingIgnoredDuringExecution:
      - weight: 100
        podAffinityTerm:
          labelSelector:
            matchLabels:
              app: my-app
          topologyKey: topology.kubernetes.io/availability-zone
```

Because the rule is a preference, the scheduler places a Pod in a zone that
already has a replica when no empty zone has room.

## Use the labels with volumes

Zonal storage can only be attached to Nodes in the same zone as the disk.
When a StorageClass uses delayed binding, the volume is created in the zone
of the Node that the scheduler picks for the Pod. The scheduler reads the
zone from the label described above, so a missing label may prevent a Pod
from being placed.

## Troubleshooting

* If a column of the node listing is empty, add the label to that Node.
* If two Nodes of one zone show different spellings, correct them so that
  the strings match exactly.
* If the endpoints of a Service all report the same zone, check that Pods
  are spread out by a scheduling constraint.

## {{% heading "whatsnext" %}}

* Read about [EndpointSlices](/docs/concepts/services-networking/endpoint-slices/).
* Learn about [Service topology](/docs/concepts/services-networking/service-topology/).
* See [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).

````

## Item 7afbed931b

### Existing text (from `reference/access-authn-authz/extensible-admission-controllers.md`)

```markdown
Kube-apiserver exposes Prometheus metrics from the `/metrics` endpoint, which can be used for monitoring and
diagnosing API server status. The following metrics record status related to admission webhooks.
```

### New page

````markdown
---
title: Monitoring Cluster Components
content_type: concept
weight: 66
---

<!-- overview -->

Monitoring tells you whether the parts of a cluster are healthy and how much capacity they have left. This page describes how to collect measurements from Kubernetes components, which components to watch first, and how to organize alerts so that the right people are notified.

<!-- body -->

## Where component metrics are served

Component metrics are exposed on the `/stats/prometheus` endpoint of the HTTP server. The output is plain text in the Prometheus exposition format, so any scraper that understands that format can read it.

You can check a component by hand from a machine that can reach it:

```shell
curl -s https://<component-address>:<port>/stats/prometheus | head
```

Each line contains a metric name, optional labels and a value. Lines that start with a hash sign carry help text and type information.

The kubelet also serves resource-oriented data on separate paths under the same server. Those paths are documented in the kubelet reference.

## Components to watch first

Start with the components whose failure affects the whole cluster:

* the kube-apiserver, because every client talks to it
* etcd, because it stores all cluster state
* the kube-scheduler, because pods stay pending when it stops
* the kube-controller-manager, because desired state stops being reconciled when it fails
* the kubelet, because a node with a failed kubelet cannot run pods

For each of these, record request rates, error rates and latency. These three signals answer most questions about whether a component is healthy.

## Building dashboards

A useful dashboard answers a single question. Group panels by that question rather than by component:

1. Is the control plane responding? Show request rate, error ratio and the 99th percentile latency for the API server.
2. Are workloads being placed? Show the number of pending pods and the scheduling latency.
3. Are nodes healthy? Show node readiness and the share of nodes under memory or disk pressure.
4. Is storage keeping up? Show etcd commit latency and database size.

Keep the number of panels small. A dashboard with dozens of graphs is rarely read during an incident.

## Writing alerts

Alert on symptoms that users or operators can act on. Good examples include a sustained high error ratio on the API server, a growing backlog of pending pods, or a node that stays unready for several minutes.

Avoid alerts on every internal counter. Internal counters are better suited to dashboards used for investigation after an alert has fired.

Give every alert:

* a short name that describes the symptom
* a threshold and duration that avoid flapping
* a link to a runbook that lists the first checks to perform
* a severity that decides whether someone is paged or a ticket is opened

## Access control for monitoring

If your cluster uses RBAC, create a ServiceAccount for the monitoring system. Grant it a ClusterRole that allows the `get` verb on the metrics path of each component, and nothing more. Review these bindings when you add components to the cluster.

Serve metrics over TLS where the component supports it, and restrict network access to the monitoring system with a NetworkPolicy or a firewall rule.

## Capacity planning

Long-term trends help you plan growth. Keep aggregated data for several months so that you can compare the same week across periods. Useful series for planning include:

* the number of nodes and pods over time
* the peak CPU and memory requests as a share of allocatable capacity
* the growth of etcd database size

Review these figures on a schedule, for example monthly, and adjust node pools or control plane sizing before limits are reached.

## Keeping monitoring reliable

The monitoring system is itself a workload and can fail. Run it with more than one replica where possible, place it on nodes that are not shared with noisy workloads, and alert when it stops receiving data. Test your alerts regularly by simulating the conditions they describe in a non-production cluster.

## {{% heading "whatsnext" %}}

* Read about [logging architecture](/docs/concepts/cluster-administration/logging/)
* Read about [garbage collection](/docs/concepts/cluster-administration/kubelet-garbage-collection/)

````

## Item a14eeea02e

### Existing text (from `concepts/workloads/controllers/statefulset.md`)

```markdown
The `OnDelete` update strategy implements the legacy (1.6 and prior) behavior. When a StatefulSet's
`.spec.updateStrategy.type` is set to `OnDelete`, the StatefulSet controller will not automatically
update the Pods in a StatefulSet. Users must manually delete Pods to cause the controller to
create new Pods that reflect modifications made to a StatefulSet's `.spec.template`.
```

### New page

````markdown
---
title: StatefulSet Update Behavior
content_type: concept
weight: 36
---

<!-- overview -->

A StatefulSet can roll out changes to its Pods in more than one way. This page
describes the update strategies, how to stage a rollout, and how to recover when
a rollout stops.

<!-- body -->

## The two strategies

The `.spec.updateStrategy.type` field accepts `RollingUpdate` or `OnDelete`.
`RollingUpdate` lets the controller replace Pods automatically. The `OnDelete`
update strategy implements the legacy (1.4 and prior) behavior: the controller
waits for you to delete each Pod before it creates a replacement.

Choose `OnDelete` when you must control the exact moment each replica restarts,
for example because a person has to verify each member of a cluster before the
next one restarts.

## Staging a rollout with a partition

With `RollingUpdate`, the `partition` field lets you update part of the set.
Pods with an ordinal greater than or equal to the partition value are replaced;
the rest stay on the old template.

```yaml
spec:
  updateStrategy:
    type: RollingUpdate
    rollingUpdate:
      partition: 2
```

For a StatefulSet with five replicas, only `web-2`, `web-3` and `web-4` receive
the change. Lower the partition step by step to widen the rollout:

```shell
kubectl patch statefulset web -p '{"spec":{"updateStrategy":{"type":"RollingUpdate","rollingUpdate":{"partition":0}}}}'
```

This gives you a canary: Pods with the highest ordinals restart first, and you
can watch them before you continue.

## Order of operations

Pods are replaced in reverse ordinal order, from the highest to the lowest, and
the controller waits for each Pod to be Running and Ready before it moves on to
its predecessor. If a Pod never becomes Ready, the rollout stops at that Pod.

## Recovering from a stuck rollout

If the template you applied is broken, a Pod may crash-loop and block the
rollout. Reverting the template alone is not always enough, because a Pod that
runs the broken revision is not replaced while it is not Ready. To recover:

1. Revert the StatefulSet template to the last good version.
2. Delete the Pod that is stuck.
3. The controller creates it again from the reverted template.

```shell
kubectl delete pod web-4
kubectl rollout status statefulset/web
```

## Checking revisions

Each template modification creates a revision. Compare the revision a Pod uses
with the one the StatefulSet wants:

```shell
kubectl get statefulset web -o jsonpath='{.status.currentRevision} {.status.updateRevision}'
kubectl get pod web-0 -L controller-revision-hash
```

When the two revision values in the first command are equal, the rollout is
complete.

## Choosing between strategies

| Need | Strategy |
|------|----------|
| Fully automatic upgrades | `RollingUpdate` |
| Canary on the highest ordinals | `RollingUpdate` with `partition` |
| Manual, per-Pod control | `OnDelete` |

## Related considerations

Storage is not touched by an update. Each Pod keeps its PersistentVolumeClaim,
so data survives the restart of a replica. Plan application-level compatibility
between the old and the upgraded versions, because during a rollout both run at
the same time.

## {{% heading "whatsnext" %}}

* Read about [StatefulSets](/docs/concepts/workloads/controllers/statefulset/).
* Follow the [StatefulSet basics](/docs/tutorials/stateful-application/basic-stateful-set/) tutorial.

````

## Item c87e752dd2

### Existing text (from `concepts/workloads/pods/pod-lifecycle.md`)

```markdown
The `restartPolicy` applies to all containers in the Pod. `restartPolicy` only
refers to restarts of the containers by the kubelet on the same node. After containers
in a Pod exit, the kubelet restarts them with an exponential back-off delay (10s, 20s,
40s, …), that is capped at five minutes. Once a container has executed for 10 minutes
without any problems, the kubelet resets the restart backoff timer for that container.
```

### New page

````markdown
---
title: Container Restart Behavior in Pods
content_type: concept
weight: 36
---

<!-- overview -->

Containers in a Pod are restarted by the kubelet when they exit or fail a health check.
This page describes the rules that govern those restarts, how to observe them, and how
to design workloads that cope with them.

<!-- body -->

## Restart policy

The `spec` of a Pod has a `restartPolicy` field with the possible values `Always`,
`OnFailure` and `Never`. The default is `Always`. The policy applies to every container in
the Pod, and it concerns restarts by the kubelet on the same node.

| Policy | Restarts after success | Restarts after failure |
| --- | --- | --- |
| `Always` | Yes | Yes |
| `OnFailure` | No | Yes |
| `Never` | No | No |

## Back-off between restarts

After containers in a Pod exit, the kubelet restarts them with an exponential back-off
delay (10s, 20s, 30s, …), capped at five minutes. A container that has run without problems
for ten minutes has its back-off timer reset.

While the kubelet waits, the container is shown in a `Waiting` state with the reason
`CrashLoopBackOff`. This status tells you that the container keeps terminating; it is not a
cause by itself.

## Observing restarts

Watch a Pod while it cycles:

```shell
kubectl get pod my-app -w
```

The `RESTARTS` column grows with every restart. For detail on the last termination, describe the Pod:

```shell
kubectl describe pod my-app
```

The `Last State` section shows the reason, the exit code, and the start and finish
times of the previous run. The `Events` section lists the kubelet's messages.

To read the log of the failed run, use:

```shell
kubectl logs my-app --previous
```

## Exit codes

| Exit code | Typical meaning |
| --- | --- |
| 0 | The process finished normally |
| 1 | The application reported a general error |
| 137 | The process was killed, often by the out-of-memory killer |
| 143 | The process received SIGTERM |

When the reason is `OOMKilled`, raise the memory limit or reduce the memory use of the
application.

## Probes and restarts

A failed liveness probe makes the kubelet kill the container, and the restart policy then
applies. Tune probes so they do not fail without cause:

1. Use a startup probe for applications that are slow to start.
1. Set `timeoutSeconds` to suit the endpoint under load.
1. Use a `failureThreshold` above one.
1. Probe the application, not its remote dependencies.

## Designing for restarts

- Keep start-up work small so that restarts finish quickly.
- Store state outside the container's writable layer.
- Run the workload under a controller such as a Deployment, which recreates Pods that cannot recover.
- Set resource requests and limits close to the real use of the application.

## Restarts in Jobs

A Job requires a `restartPolicy` of `OnFailure` or `Never`. With `OnFailure`, the container
is restarted in place. With `Never`, a failed Pod is replaced by a fresh one, and the
Job's `backoffLimit` bounds the number of failures that the Job tolerates.

## Checklist

1. Read the exit code and reason in `kubectl describe pod`.
1. Read `kubectl logs --previous`.
1. Review probes, limits and mounted configuration.
1. Reproduce the failure by running the image locally.

## {{% heading "whatsnext" %}}

* Read about the [Pod lifecycle](/docs/concepts/workloads/pods/pod-lifecycle/)
* Read about [Jobs](/docs/concepts/workloads/controllers/job/)

````

## Item d5e8d6e9e5

### Existing text (from `reference/kubectl/overview.md`)

```markdown
The kubectl command line tool lets you control Kubernetes clusters.
For configuration, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other [kubeconfig](/docs/concepts/configuration/organize-cluster-access-kubeconfig/)
files by setting the KUBECONFIG environment variable or by setting the
[`--kubeconfig`](/docs/concepts/configuration/organize-cluster-access-kubeconfig/) flag.
```

### New page

````markdown
---
title: Organizing Cluster Access Using kubeconfig Files
content_type: concept
weight: 60
---

<!-- overview -->

Use kubeconfig files to organize information about clusters, users, namespaces, and
authentication mechanisms. The `kubectl` command-line tool uses kubeconfig files to
find the information it needs to choose a cluster and communicate with the API server
of a cluster.

{{< note >}}
A file that is used to configure access to clusters is called
a *kubeconfig file*. This is a generic way of referring to configuration files.
It does not mean that there is a file named `kubeconfig`.
{{< /note >}}

By default, `kubectl` looks for a file named `config` in the `$HOME/.kube` directory.
You can specify other kubeconfig files by setting the `KUBECONFIG` environment
variable or by setting the
[`--kube-config-file`](/docs/reference/generated/kubectl/kubectl/) flag.
Starting with Kubernetes v1.21, the `--kube-config-file` flag replaces `--kubeconfig`;
the `--kubeconfig` flag is no longer supported.

For step-by-step instructions on creating and specifying kubeconfig files, see
[Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters).




<!-- body -->

## Supporting multiple clusters, users, and authentication mechanisms

Suppose you have several clusters, and your users and components authenticate
in a variety of ways. For example:

- A running kubelet might authenticate using certificates.
- A user might authenticate using tokens.
- Administrators might have sets of certificates that they provide to individual users.

With kubeconfig files, you can organize your clusters, users, and namespaces.
You can also define contexts to quickly and easily switch between
clusters and namespaces.

## Context

A *context* element in a kubeconfig file is used to group access parameters
under a convenient name. Each context has three parameters: cluster, namespace, and user.
By default, the `kubectl` command-line tool uses parameters from
the *current context* to communicate with the cluster. 

To choose the current context:
```
kubectl config use-context
```

## The KUBECONFIG environment variable

The `KUBECONFIG` environment variable holds a list of kubeconfig files.
For Linux and Mac, the list is colon-delimited. For Windows, the list
is semicolon-delimited. The `KUBECONFIG` environment variable is not
required. If the `KUBECONFIG` environment variable doesn't exist,
`kubectl` uses the default kubeconfig file, `$HOME/.kube/config`.

If the `KUBECONFIG` environment variable does exist, `kubectl` uses
an effective configuration that is the result of merging the files
listed in the `KUBECONFIG` environment variable.

## Merging kubeconfig files

To see your configuration, enter this command:

```shell
kubectl config view
```

As described previously, the output might be from a single kubeconfig file,
or it might be the result of merging several kubeconfig files.

Here are the rules that `kubectl` uses when it merges kubeconfig files:

1. If the `--kube-config-file` flag is set, use only the specified file. Do not merge.
   Only one instance of this flag is allowed.

   Otherwise, if the `KUBECONFIG` environment variable is set, use it as a
   list of files that should be merged.
   Merge the files listed in the `KUBECONFIG` environment variable
   according to these rules:

   * Ignore empty filenames.
   * Produce errors for files with content that cannot be deserialized.
   * The first file to set a particular value or map key wins.
   * Never change the value or map key.
     Example: Preserve the context of the first file to set `current-context`.
     Example: If two files specify a `red-user`, use only values from the first file's `red-user`.
     Even if the second file has non-conflicting entries under `red-user`, discard them.

   For an example of setting the `KUBECONFIG` environment variable, see
   [Setting the KUBECONFIG environment variable](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/#set-the-kubeconfig-environment-variable).

   Otherwise, use the default kubeconfig file, `$HOME/.kube/config`, with no merging.

1. Determine the context to use based on the first hit in this chain:

    1. Use the `--context` command-line flag if it exists.
    1. Use the `current-context` from the merged kubeconfig files.

   An empty context is allowed at this point.

1. Determine the cluster and user. At this point, there might or might not be a context.
   Determine the cluster and user based on the first hit in this chain,
   which is run twice: once for user and once for cluster:

   1. Use a command-line flag if it exists: `--user` or `--cluster`.
   1. If the context is non-empty, take the user or cluster from the context.

   The user and cluster can be empty at this point.

1. Determine the actual cluster information to use. At this point, there might or
   might not be cluster information.
   Build each piece of the cluster information based on this chain; the first hit wins:

   1. Use command line flags if they exist: `--server`, `--certificate-authority`, `--insecure-skip-tls-verify`.
   1. If any cluster information attributes exist from the merged kubeconfig files, use them.
   1. If there is no server location, fail.

1. Determine the actual user information to use. Build user information using the same
   rules as cluster information, except allow only one authentication
   technique per user:

   1. Use command line flags if they exist: `--client-certificate`, `--client-key`, `--username`, `--password`, `--token`.
   1. Use the `user` fields from the merged kubeconfig files.
   1. If there are two conflicting techniques, fail.

1. For any information still missing, use default values and potentially
   prompt for authentication information.

## File references

File and path references in a kubeconfig file are relative to the location of the kubeconfig file.
File references on the command line are relative to the current working directory.
In `$HOME/.kube/config`, relative paths are stored relatively, and absolute paths
are stored absolutely.




## {{% heading "whatsnext" %}}


* [Configure Access to Multiple Clusters](/docs/tasks/access-application-cluster/configure-access-multiple-clusters/)
* [`kubectl config`](/docs/reference/generated/kubectl/kubectl-commands#config)





````

## Item 320f6ca69e

### Existing text (from `concepts/workloads/controllers/deployment.md`)

```markdown
* A Deployment named `nginx-deployment` is created, indicated by the `.metadata.name` field.
* The Deployment creates three replicated Pods, indicated by the `.spec.replicas` field.
* The `.spec.selector` field defines how the Deployment finds which Pods to manage.
  In this case, you simply select a label that is defined in the Pod template (`app: nginx`).
  However, more sophisticated selection rules are possible,
  as long as the Pod template itself satisfies the rule.

  Note:
  The `.spec.selector.matchLabels` field is a map of {key,value} pairs.
  A single {key,value} in the `matchLabels` map is equivalent to an element of `matchExpressions`,
  whose key field is "key" the operator is "In", and the values array contains only "value".
  All of the requirements, from both `matchLabels` and `matchExpressions`, must be satisfied in order to match.

* The `template` field contains the following sub-fields:
  * The Pods are labeled `app: nginx`using the `.metadata.labels` field.
  * The Pod template's specification, or `.template.spec` field, indicates that
  the Pods run one container, `nginx`, which runs the `nginx`
  [Docker Hub](https://hub.docker.com/) image at version 1.14.2.
  * Create one container and name it `nginx` using the `.spec.template.spec.containers[0].name` field.
```

### New page

````markdown
---
title: Selecting Objects in a Cluster
content_type: concept
weight: 36
---

<!-- overview -->

Many Kubernetes objects refer to other objects through selectors. A Service picks its
backends with one, a Deployment finds its Pods with one, and a PersistentVolumeClaim can
use one to choose a volume. This page explains the structure of a selector and the rules
for evaluating it.

<!-- body -->

## Two kinds of selector

Selectors come in two forms.

An equality-based selector compares label values directly. It is written as a plain
map in many resources:

```yaml
selector:
  app: checkout
  tier: frontend
```

A set-based selector uses the `matchLabels` and `matchExpressions` fields, and is the
form used by API groups such as `apps/v1`.

## Structure of a set-based selector

```yaml
selector:
  matchLabels:
    app: checkout
  matchExpressions:
    - {key: tier, operator: In, values: [frontend, edge]}
    - {key: environment, operator: NotIn, values: [dev]}
```

`matchLabels` is a map of `{key,value}` pairs. Each pair is equivalent to a
`matchExpressions` entry with the `In` operator and a single value.

`matchExpressions` is a list of requirements. Each requirement has a `key`, an
`operator`, and, for some operators, a list of `values`. The valid operators are `In`,
`NotIn`, `Exists`, and `DoesNotExist`. The `values` list must be non-empty for `In` and
`NotIn`, and must be empty for `Exists` and `DoesNotExist`.

## How requirements are combined

The requirements from both `matchLabels` and `matchExpressions` are ORed together. An
object matches the selector when at least one of the requirements is satisfied.

For the selector shown above, an object labeled `app: checkout` matches, an object labeled
`tier: edge` matches, and an object that carries neither label does not match.

Keep this rule in mind when you write a selector. Adding a requirement widens the set of
objects that match, because every added requirement offers one more way to qualify.

## Choosing between the two forms

Use `matchLabels` when you can describe the target group with a few fixed key and
value pairs. Use `matchExpressions` when you need set membership or the presence of a
key. A typical pattern is to list a stable identity in `matchLabels` and the broader
membership rules in `matchExpressions`.

## Examples with kubectl

The command line accepts the same operators in a compact form:

```shell
kubectl get pods -l 'tier in (frontend,edge)'
kubectl get pods -l 'environment notin (dev)'
kubectl get pods -l 'canary'
kubectl get pods -l '!canary'
```

The first two lines express set membership. The last two test for the presence or absence
of the `canary` key.

## Selectors on nodes

Node affinity uses a close relative of this structure. A `nodeSelectorTerm` holds
`matchExpressions` with the operators `In`, `NotIn`, `Exists`, `DoesNotExist`, `Gt`, and
`Lt`. The `Gt` and `Lt` operators compare the label value as an integer, which makes them
useful for labels that hold a count, such as the number of GPUs on a node.

## Practical advice

* Review each selector together with the labels on the objects it should reach.
* Test a selector with `kubectl get -l` before placing it in a manifest.
* Keep selectors short enough that a reader can tell at a glance which objects they
  reach.
* Remember that a selector with no requirements behaves differently in different APIs.
  Read the reference for the resource you are configuring.

## {{% heading "whatsnext" %}}

* Read about [labels and selectors](/docs/concepts/overview/working-with-objects/labels/).
* Learn about [field selectors](/docs/concepts/overview/working-with-objects/field-selectors/).
* Learn about [assigning Pods to nodes](/docs/concepts/scheduling-eviction/assign-pod-node/).

````

## Item 28edf4d056

### Existing text (from `tasks/access-application-cluster/web-ui-dashboard.md`)

````markdown
- **Description**: The text you enter here will be added as an
  [annotation](/docs/concepts/overview/working-with-objects/annotations/)
  to the Deployment and displayed in the application's details.

- **Labels**: Default [labels](/docs/concepts/overview/working-with-objects/labels/) to be used
  for your application are application name and version.
  You can specify additional labels to be applied to the Deployment, Service (if any), and Pods,
  such as release, environment, tier, partition, and release track.

  Example:

  ```conf
  release=1.0
  tier=frontend
  environment=pod
  track=stable
  ```

- **Namespace**: Kubernetes supports multiple virtual clusters backed by the same physical cluster.
  These virtual clusters are called [namespaces](/docs/tasks/administer-cluster/namespaces/).
  They let you partition resources into logically named groups.

  Dashboard offers all available namespaces in a dropdown list, and allows you to create a new namespace.
  The namespace name may contain a maximum of 63 alphanumeric characters and dashes (-) but can not contain capital letters.
  Namespace names should not consist of only numbers.
  If the name is set as a number, such as 10, the pod will be put in the default namespace.

  In case the creation of the namespace is successful, it is selected by default.
  If the creation fails, the first namespace is selected.

- **Image Pull Secret**:
  In case the specified Docker container image is private, it may require
  [pull secret](/docs/concepts/configuration/secret/) credentials.

  Dashboard offers all available secrets in a dropdown list, and allows you to create a new secret.
  The secret name must follow the DNS domain name syntax, for example `new.image-pull.secret`.
  The content of a secret must be base64-encoded and specified in a
  [`.dockercfg`](/docs/concepts/containers/images/#specifying-imagepullsecrets-on-a-pod) file.
  The secret name may consist of a maximum of 253 characters.

  In case the creation of the image pull secret is successful, it is selected by default. If the creation fails, no secret is applied.

- **CPU requirement (cores)** and **Memory requirement (MiB)**:
  You can specify the minimum [resource limits](/docs/tasks/administer-cluster/manage-resources/memory-default-namespace/)
  for the container. By default, Pods run with unbounded CPU and memory limits.

- **Run command** and **Run command arguments**:
  By default, your containers run the specified Docker image's default
  [entrypoint command](/docs/tasks/inject-data-application/define-command-argument-container/).
  You can use the command options and arguments to override the default.

- **Run as privileged**: This setting determines whether processes in
  [privileged containers](/docs/concepts/workloads/pods/#privileged-mode-for-containers)
  are equivalent to processes running as root on the host.
  Privileged containers can make use of capabilities like manipulating the network stack and accessing devices.

- **Environment variables**: Kubernetes exposes Services through
  [environment variables](/docs/tasks/inject-data-application/environment-variable-expose-pod-information/).
  You can compose environment variable or pass arguments to your commands using the values of environment variables.
  They can be used in applications to find a Service.
  Values can reference other variables using the `$(VAR_NAME)` syntax.
````

### New page

````markdown
---
title: Composing Environment Variables for Dashboard Deployments
content_type: concept
weight: 16
---

<!-- overview -->

When you deploy a containerized application from the Dashboard, or from a
manifest, you often have to supply environment variables. This page describes
how to define them, compose them from each other, and check the result.

<!-- body -->

## Defining variables in the deployment form

The Dashboard deployment form has an environment variables section. Each entry
is a name and a value. The Dashboard writes the entries into the `env` list of
the container in the resulting Deployment.

## Composing values from other variables

Values can reference other variables using the `$[VAR_NAME]` syntax. The
reference is resolved when the container starts, using variables that are
defined earlier in the same `env` list.

```yaml
env:
- name: SERVICE_HOST
  value: "db.internal"
- name: SERVICE_PORT
  value: "5432"
- name: DATABASE_URL
  value: "postgres://$[SERVICE_HOST]:$[SERVICE_PORT]/app"
```

The order matters. A reference to a variable that is defined later in the list
is not resolved, and the text is passed to the container unchanged. Keep the
building blocks first and the composed values last.

## Using variables in commands and arguments

The same notation works in the `command` and `args` fields of a container:

```yaml
command: ["/bin/app"]
args: ["--listen=$[SERVICE_HOST]:$[SERVICE_PORT]"]
```

In these fields the reference is expanded by Kubernetes, not by a shell. If you
start a shell in the container, a shell expression is a different thing and is
expanded by the shell at run time.

## Variables injected for Services

Kubernetes adds variables for Services that exist in the namespace when the Pod
is created. For a Service named `redis-primary`, the container receives
`REDIS_PRIMARY_SERVICE_HOST` and `REDIS_PRIMARY_SERVICE_PORT`. Because they are
created at Pod start, a Service created after the Pod does not appear in its
environment. You can reference these variables when you compose a value,
provided the Service existed first.

## Verifying the result

Print the environment of a running container to confirm the values:

```shell
kubectl exec deploy/my-app -- printenv DATABASE_URL
```

If the output contains an unresolved reference, check the order of the entries
and the spelling of the names, which are case-sensitive.

## Practical tips

* Keep secrets out of the `value` field. Use `valueFrom` with a Secret instead,
  and compose only non-sensitive values.
* Use short, upper-case names without spaces or dashes, so that they work in
  every shell.
* Avoid defining the same name twice in one list. When a name repeats, the later
  entry takes precedence, which can be confusing to readers.

## Reviewing a Deployment in the Dashboard

Open the Deployment in the Dashboard and select a Pod. The Pod detail view lists
the container environment, including composed values. Compare it with the
manifest to catch typing mistakes early, and use the logs view to see whether the
application accepted the values.

## {{% heading "whatsnext" %}}

* Read about the [Web UI (Dashboard)](/docs/tasks/access-application-cluster/web-ui-dashboard/).
* Learn how to [define environment variables for a container](/docs/tasks/inject-data-application/define-environment-variable-container/).

````

## Item 1fb092cb1f

### Existing text (from `contribute/generate-ref-docs/kubectl.md`)

```markdown
* Set `K8S_ROOT` to `<k8s-base>`.
* Set `K8S_WEBROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.17, set `K8S_RELEASE` to 1.17.
```

### New page

````markdown
---
title: Generating Reference Documentation for the Kubernetes API
content_type: task
weight: 50
---

<!-- overview -->

This page shows how to update the Kubernetes API reference documentation.

The Kubernetes API reference documentation is built from the
[Kubernetes OpenAPI spec](https://github.com/kubernetes/kubernetes/blob/master/api/openapi-spec/swagger.json)
using the [kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs) generation code.

If you find bugs in the generated documentation, you need to
[fix them upstream](/docs/contribute/generate-ref-docs/contribute-upstream/).

If you need only to regenerate the reference documentation from the [OpenAPI](https://github.com/OAI/OpenAPI-Specification)
spec, continue reading this page.



## {{% heading "prerequisites" %}}


{{< include "prerequisites-ref-docs.md" >}}



<!-- steps -->

## Setting up the local repositories

Create a local workspace and set your `GOPATH`.

```shell
mkdir -p $HOME/<workspace>

export GOPATH=$HOME/<workspace>
```

Get a local clone of the following repositories:

```shell
go get -u github.com/kubernetes-sigs/reference-docs

go get -u github.com/go-openapi/loads
go get -u github.com/go-openapi/spec
```

If you don't already have the kubernetes/website repository, get it now:

```shell
git clone https://github.com/<your-username>/website $GOPATH/src/github.com/<your-username>/website
```

Get a clone of the kubernetes/kubernetes repository as k8s.io/kubernetes:

```shell
git clone https://github.com/kubernetes/kubernetes $GOPATH/src/k8s.io/kubernetes
```

* The base directory of your clone of the
[kubernetes/kubernetes](https://github.com/kubernetes/kubernetes) repository is
`$GOPATH/src/k8s.io/kubernetes.`
The remaining steps refer to your base directory as `<k8s-base>`.

* The base directory of your clone of the
[kubernetes/website](https://github.com/kubernetes/website) repository is
`$GOPATH/src/github.com/<your username>/website.`
The remaining steps refer to your base directory as `<web-base>`.

* The base directory of your clone of the
[kubernetes-sigs/reference-docs](https://github.com/kubernetes-sigs/reference-docs)
repository is `$GOPATH/src/github.com/kubernetes-sigs/reference-docs.`
The remaining steps refer to your base directory as `<rdocs-base>`.

## Generating the API reference docs

This section shows how to generate the
[published Kubernetes API reference documentation](/docs/reference/generated/kubernetes-api/{{< param "version" >}}/).

### Setting build variables

* Set `K8S_ROOT` to `<k8s-base>`.
* Set `WEB_ROOT` to `<web-base>`.
* Set `K8S_RELEASE` to the version of the docs you want to build.
  For example, if you want to build docs for Kubernetes 1.21, set `K8S_RELEASE` to 1.21.
  As of Kubernetes v1.21, the examples on this page use 1.21; 1.17 is no longer the example release.

For example:

```shell
export WEB_ROOT=$(GOPATH)/src/github.com/<your-username>/website
export K8S_ROOT=$(GOPATH)/src/k8s.io/kubernetes
export K8S_RELEASE=1.21
```

### Creating versioned directory and fetching Open API spec

The `updateapispec` build target creates the versioned  build directory.
After the directory is created, the Open API spec is fetched from the
`<k8s-base>` repository. These steps ensure that the version
of the configuration files and Kubernetes Open API spec match the release version.
The versioned directory name follows the pattern of `v<major>_<minor>`.

In the `<rdocs-base>` directory, run the following build target:

```shell
cd <rdocs-base>
make updateapispec
```

### Building the API reference docs

The `copyapi` target builds the API reference and
copies the generated files to directories in `<web-base>`.
Run the following command in `<rdocs-base>`:

```shell
cd <rdocs-base>
make copyapi
```

Verify that these two files have been generated:

```shell
[ -e "<rdocs-base>/gen-apidocs/generators/build/index.html" ] && echo "index.html built" || echo "no index.html"
[ -e "<rdocs-base>/gen-apidocs/generators/build/navData.js" ] && echo "navData.js built" || echo "no navData.js"
```

Go to the base of your local `<web-base>`, and
view which files have been modified:

```shell
cd <web-base>
git status
```

The output is similar to:

```
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/bootstrap.min.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/font-awesome.min.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/css/stylesheet.css
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/FontAwesome.otf
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.eot
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.svg
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.ttf
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.woff
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/fonts/fontawesome-webfont.woff2
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/index.html
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/jquery.scrollTo.min.js
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/navData.js
static/docs/reference/generated/kubernetes-api/{{< param "version" >}}/js/scroll.js
```

## Updating the API reference index pages

When generating reference documentation for a new release, update the file,
`<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` with the new
version number.

* Open `<web-base>/content/en/docs/reference/kubernetes-api/api-index.md` for editing,
  and update the API reference version number. For example:

    ```
    ---
    title: v1.21
    ---

    [Kubernetes API v1.21](/docs/reference/generated/kubernetes-api/v1.21/)
    ```

* Open `<web-base>/content/en/docs/reference/_index.md` for editing, and add a
  new link for the latest API reference. Remove the oldest API reference version.
  There should be five links to the most recent API references.

## Locally test the API reference

Publish a local version of the API reference.
Verify the [local preview](http://localhost:1313/docs/reference/generated/kubernetes-api/{{< param "version">}}/).

```shell
cd <web-base>
git submodule update --init --recursive --depth 1 # if not already done
make container-serve
```

## Commit the changes

In `<web-base>` run `git add` and `git commit` to commit the change.

Submit your changes as a
[pull request](/docs/contribute/new-content/open-a-pr/) to the
[kubernetes/website](https://github.com/kubernetes/website) repository.
Monitor your pull request, and respond to reviewer comments as needed. Continue
to monitor your pull request until it has been merged.


## {{% heading "whatsnext" %}}

* [Generating Reference Documentation Quickstart](/docs/contribute/generate-ref-docs/quickstart/)
* [Generating Reference Docs for Kubernetes Components and Tools](/docs/contribute/generate-ref-docs/kubernetes-components/)
* [Generating Reference Documentation for kubectl Commands](/docs/contribute/generate-ref-docs/kubectl/)



````

