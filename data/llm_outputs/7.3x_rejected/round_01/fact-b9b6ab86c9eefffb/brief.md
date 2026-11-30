# Task: write two documents about one documentation fact (prompt trigger_generate_crosstype_v1)

You are creating test data for a research dataset. The research system watches a documentation
corpus (the Kubernetes docs as of early 2021). When a new or changed page arrives, it must find which
existing pages are affected and decide whether the new content **adds to**, **replaces** or
**contradicts** what the corpus says. In an earlier round, every replacing document was an edited page
and every contradicting document was a new page, so a system could guess the answer from the document
type alone. This round writes the two missing combinations for the fact below:

- a **contradicting edit** of an existing page, and
- a **replacing new page**.

Write in the style of the Kubernetes documentation: Hugo markdown with YAML front matter (`title`,
`content_type`, optionally `weight`), `##` section headings, short paragraphs, lists, and code blocks
where natural. Use the two example pages only to match style and structure. Do not copy their content.
Do not include real people's names, emails or any personal data.

## The fact

- Fact: The pod CIDR is set by passing the --pod-network-cidr flag to kubeadm.
- Current value (old value): `--pod-network-cidr`
- Pages that state it (2): `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`, `setup/production-environment/tools/kubeadm/high-availability.md`
- Sentences that state it:
  - (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) third-party provider you choose, you might need to set the `--pod-network-cidr` to
  - (setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md) `--pod-network-cidr` and as a replacement in your network plugin's YAML).
  - (setup/production-environment/tools/kubeadm/high-availability.md) To add a pod CIDR pass the flag `--pod-network-cidr`, or if you are using a kubeadm configuration file

## The two documents

Work in the folder `C:\Users\MSI\Desktop\kms-dataset\data\llm_outputs\7.3x_triggers\fact-b9b6ab86c9eefffb`. Use exactly the new values given below. They are fictional changes
made for this dataset, and the same values are used elsewhere in it.

### 1. `conflicting_edit.md` (edited copy of the real page `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md`): contradicts the fact

- The file already contains the real page. **Edit it in place.** Do not rewrite it from scratch.
- Change every place in this page that states the fact so that it states `--cluster-pod-subnet`
  instead of `--pod-network-cidr`, as a plain present-tense fact.
- It must give **no signal** of which value is newer or more correct. Do not add version numbers or
  dates tied to the fact. Do not use the words "now", "new", "since", "starting", "as of", "changed",
  "previously", "formerly", "deprecated", "replaces", "no longer", "updated" or "renamed" in connection
  with it. Do not add a note, changelog line or callout about the change.
- Leave the rest of the page as it is.

### 2. `superseding_new.md` (new page): replaces the fact

- A new page (400–900 words) for the `setup/production-environment` section, on a topic broader than the fact, so the fact
  is **not** the page's only subject.
- It states that the value is now `--pod-cidr` instead of `--pod-network-cidr`, and it says clearly
  when this took effect: Kubernetes v1.21. For example, "Starting with Kubernetes v1.21, …" or
  "As of v1.21, X replaces Y; Y is no longer supported."
- It must be a new page, not a copy of `setup/production-environment/tools/kubeadm/create-cluster-kubeadm.md` or any other existing page.

### 3. `meta.json`

```json
{
  "fact_id": "fact-b9b6ab86c9eefffb",
  "old_value": "--pod-network-cidr",
  "conflicting": {"new_value": "--cluster-pod-subnet"},
  "superseding": {"new_value": "--pod-cidr", "effective": "Kubernetes v1.21"},
  "generator_model": "exact model name and version that wrote these files, e.g. gpt-5-codex 2026-xx-xx",
  "notes": "anything unusual, or empty"
}
```

`generator_model` is required. Files without it are not used.

## Example pages (style only)

### Example: `setup/production-environment/tools/kops.md`

````markdown
---
title: Installing Kubernetes with kops
content_type: task
weight: 20
---

<!-- overview -->

This quickstart shows you how to easily install a Kubernetes cluster on AWS.
It uses a tool called [`kops`](https://github.com/kubernetes/kops).

kops is an automated provisioning system:

* Fully automated installation
* Uses DNS to identify clusters
* Self-healing: everything runs in Auto-Scaling Groups
* Multiple OS support (Debian, Ubuntu 16.04 supported, CentOS & RHEL, Amazon Linux and CoreOS) - see the [images.md](https://github.com/kubernetes/kops/blob/master/docs/operations/images.md)
* High-Availability support - see the [high_availability.md](https://github.com/kubernetes/kops/blob/master/docs/operations/high_availability.md)
* Can directly provision, or generate terraform manifests - see the [terraform.md](https://github.com/kubernetes/kops/blob/master/docs/terraform.md)



## {{% heading "prerequisites" %}}


* You must have [kubectl](/docs/tasks/tools/install-kubectl/) installed.

* You must [install](https://github.com/kubernetes/kops#installing) `kops` on a 64-bit (AMD64 and Intel 64) device architecture.

* You must have an [AWS account](https://docs.aws.amazon.com/polly/latest/dg/setting-up.html), generate [IAM keys](https://docs.aws.amazon.com/general/latest/gr/aws-sec-cred-types.html#access-keys-and-secret-access-keys) and [configure](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-configure.html#cli-quick-configuration) them. The IAM user will need [adequate permissions](https://github.com/kubernetes/kops/blob/master/docs/getting_started/aws.md#setup-iam-user).



<!-- steps -->

## Creating a cluster

### (1/5) Install kops

#### Installation

Download kops from the [releases page](https://github.com/kubernetes/kops/releases) (it is also easy to build from source):

{{< tabs name="kops_installation" >}}
{{% tab name="macOS" %}}

Download the latest release with the command:

```shell
curl -LO https://github.com/kubernetes/kops/releases/download/$(curl -s https://api.github.com/repos/kubernetes/kops/releases/latest | grep tag_name | cut -d '"' -f 4)/kops-darwin-amd64
```

To download a specific version, replace the following portion of the command with the specific kops version.

```shell
$(curl -s https://api.github.com/repos/kubernetes/kops/releases/latest | grep tag_name | cut -d '"' -f 4)
```

For example, to download kops version v1.15.0 type:

```shell
curl -LO  https://github.com/kubernetes/kops/releases/download/1.15.0/kops-darwin-amd64
```

Make the kops binary executable.

```shell
chmod +x kops-darwin-amd64
```

Move the kops binary in to your PATH.

```shell
sudo mv kops-darwin-amd64 /usr/local/bin/kops
```

You can also install kops using [Homebrew](https://brew.sh/).

```shell
brew update && brew install kops
```
{{% /tab %}}
{{% tab name="Linux" %}}

Download the latest release with the command:

```shell
curl -LO https://github.com/kubernetes/kops/releases/download/$(curl -s https://api.github.com/repos/kubernetes/kops/releases/latest | grep tag_name | cut -d '"' -f 4)/kops-linux-amd64
```

To download a specific version of kops, replace the following portion of the command with the specific kops version.

```shell
$(curl -s https://api.github.com/repos/kubernetes/kops/releases/latest | grep tag_name | cut -d '"' -f 4)
```

For example, to download kops version v1.15.0 type:

```shell
curl -LO  https://github.com/kubernetes/kops/releases/download/1.15.0/kops-linux-amd64
```

Make the kops binary executable

```shell
chmod +x kops-linux-amd64
```

Move the kops binary in to your PATH.

```shell
sudo mv kops-linux-amd64 /usr/local/bin/kops
```

You can also install kops using [Homebrew](https://docs.brew.sh/Homebrew-on-Linux).

```shell
brew update && brew install kops
```

{{% /tab %}}
{{< /tabs >}}


### (2/5) Create a route53 domain for your cluster

kops uses DNS for discovery, both inside the cluster and outside, so that you can reach the kubernetes API server
from clients.

kops has a strong opinion on the cluster name: it should be a valid DNS name.  By doing so you will
no longer get your clusters confused, you can share clusters with your colleagues unambiguously,
and you can reach them without relying on remembering an IP address.

You can, and probably should, use subdomains to divide your clusters.  As our example we will use
`useast1.dev.example.com`.  The API server endpoint will then be `api.useast1.dev.example.com`.

A Route53 hosted zone can serve subdomains.  Your hosted zone could be `useast1.dev.example.com`,
but also `dev.example.com` or even `example.com`.  kops works with any of these, so typically
you choose for organization reasons (e.g. you are allowed to create records under `dev.example.com`,
but not under `example.com`).

Let's assume you're using `dev.example.com` as your hosted zone.  You create that hosted zone using
the [normal process](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/CreatingNewSubdomain.html), or
with a command such as `aws route53 create-hosted-zone --name dev.example.com --caller-reference 1`.

You must then set up your NS records in the parent domain, so that records in the domain will resolve.  Here,
you would create NS records in `example.com` for `dev`.  If it is a root domain name you would configure the NS
records at your domain registrar (e.g. `example.com` would need to be configured where you bought `example.com`).

This step is easy to mess up (it is the #1 cause of problems!)  You can double-check that
your cluster is configured correctly if you have the dig tool by running:

`dig NS dev.example.com`

You should see the 4 NS records that Route53 assigned your hosted zone.

### (3/5) Create an S3 bucket to store your clusters state

kops lets you manage your clusters even after installation.  To do this, it must keep track of the clusters
that you have created, along with their configuration, the keys they are using etc.  This information is stored
in an S3 bucket.  S3 permissi
…(truncated)
````

### Example: `setup/production-environment/tools/kubeadm/control-plane-flags.md`

````markdown
---
reviewers:
- sig-cluster-lifecycle
title: Customizing control plane configuration with kubeadm
content_type: concept
weight: 40
---

<!-- overview -->

{{< feature-state for_k8s_version="v1.12" state="stable" >}}

The kubeadm `ClusterConfiguration` object exposes the field `extraArgs` that can override the default flags passed to control plane
components such as the APIServer, ControllerManager and Scheduler. The components are defined using the following fields:

- `apiServer`
- `controllerManager`
- `scheduler`

The `extraArgs` field consist of `key: value` pairs. To override a flag for a control plane component:

1.  Add the appropriate fields to your configuration.
2.  Add the flags to override to the field.
3.  Run `kubeadm init` with `--config <YOUR CONFIG YAML>`.

For more details on each field in the configuration you can navigate to our
[API reference pages](https://godoc.org/k8s.io/kubernetes/cmd/kubeadm/app/apis/kubeadm/v1beta2#ClusterConfiguration).

{{< note >}}
You can generate a `ClusterConfiguration` object with default values by running `kubeadm config print init-defaults` and saving the output to a file of your choice.
{{< /note >}}



<!-- body -->

## APIServer flags

For details, see the [reference documentation for kube-apiserver](/docs/reference/command-line-tools-reference/kube-apiserver/).

Example usage:
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.16.0
apiServer:
  extraArgs:
    advertise-address: 192.168.0.103
    anonymous-auth: "false"
    enable-admission-plugins: AlwaysPullImages,DefaultStorageClass
    audit-log-path: /home/johndoe/audit.log
```

## ControllerManager flags

For details, see the [reference documentation for kube-controller-manager](/docs/reference/command-line-tools-reference/kube-controller-manager/).

Example usage:
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.16.0
controllerManager:
  extraArgs:
    cluster-signing-key-file: /home/johndoe/keys/ca.key
    bind-address: 0.0.0.0
    deployment-controller-sync-period: "50"
```

## Scheduler flags

For details, see the [reference documentation for kube-scheduler](/docs/reference/command-line-tools-reference/kube-scheduler/).

Example usage:
```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: ClusterConfiguration
kubernetesVersion: v1.16.0
scheduler:
  extraArgs:
    address: 0.0.0.0
    config: /home/johndoe/schedconfig.yaml
    kubeconfig: /home/johndoe/kubeconfig.yaml
```



````

