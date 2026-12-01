---
title: Skipping kubeadm Initialization Phases
content_type: task
---

`kubeadm init` runs a sequence of phases to create control-plane configuration, certificates, manifests, and bootstrap resources. Inspecting the phase list helps operators understand what the command will do and identify a step that must be performed separately in a customized installation.

## Review the phase sequence

Use kubeadm's phase listing command to see the available work:

```shell
kubeadm init phase --help
kubeadm init --help
```

The exact phases depend on the kubeadm release and configuration. Before skipping any phase, determine which files and cluster objects it creates and whether a later phase depends on them. A missing certificate or static Pod manifest can leave the control plane unable to start.

## Omit selected phases

Starting with Kubernetes v1.21, the kubeadm flag for skipping phases is `--omit-phases`; it replaces `--skip-phases`. Supply phase names as a comma-separated list. For example, to create the control plane while handling a certificate phase separately:

```shell
kubeadm init --config kubeadm-config.yaml --omit-phases=certs
```

The example is illustrative: omitting a phase is safe only when an alternate process creates every required artifact with compatible settings. Confirm the accepted phase names against the installed kubeadm binary rather than copying a list from another release. For nested phases, use the exact name shown by kubeadm.

## Make customized runs reproducible

Store the kubeadm configuration and the command used for initialization with the cluster's operational records. Validate configuration before running the command, and take a backup of relevant PKI material before making manual changes. Avoid running initialization repeatedly against a partially configured host without understanding which resources already exist.

If a phase is omitted, record the responsible operator or automation and verify its output before continuing. Compare generated manifests and certificates with the expected configuration. When troubleshooting, inspect kubeadm output and the state under the kubeadm configuration directories; do not solve a failure by omitting additional phases without tracing dependencies.

For an established cluster, use the kubeadm commands intended for upgrades or node configuration rather than replaying `kubeadm init`. A phase omission changes the initialization procedure; it does not remove existing resources or reverse an earlier phase. Test a custom sequence in a disposable environment and document recovery steps before applying it to production.

When a phase is run manually, use the same configuration file, certificates directory, and Kubernetes version that the other phases use. Mixing defaults from different kubeadm invocations can produce manifests with incompatible endpoints or certificate authorities. Capture command output and review the generated artifact before allowing kubelet or the API server to consume it.
