---
title: Pass kubeadm configuration to join
content_type: concept
---

Kubeadm commands accept configuration files for cluster settings and node-specific options. A configuration file is useful when a join operation needs values beyond the command-line arguments, such as discovery settings, control-plane behavior, or local node configuration. Keeping those values in a file also makes provisioning repeatable across machines.

## Specify a configuration file

In Kubernetes v1.21, pass a kubeadm configuration file with `--config-file` instead of `--config`. Use the flag supported by the installed kubeadm version and provide a path readable by the command. The file can contain multiple kubeadm configuration documents separated by YAML document markers, but each document must use an API version recognized by that release.

```bash
sudo kubeadm join --config-file=/etc/kubernetes/join.yaml
```

A join configuration can describe discovery and node registration settings. For example:

```yaml
apiVersion: kubeadm.k8s.io/v1beta2
kind: JoinConfiguration
discovery:
  bootstrapToken:
    apiServerEndpoint: api.cluster.example:6443
    token: abcdef.0123456789abcdef
    caCertHashes:
    - sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
nodeRegistration:
  name: worker-7
```

This sample token and hash are placeholders. Generate real values using the cluster's secure bootstrap process. Protect the file if it contains credentials, and delete temporary copies after enrollment when they are no longer needed.

## Validate the configuration

Before joining a production node, inspect the kubeadm version and run the documented configuration validation or migration commands for that release. Confirm the API endpoint, CA pin, token lifetime, node name, CRI socket, and any local patches. The configuration API evolves over time; migrate older files rather than assuming a document written for one kubeadm release is accepted unchanged by another.

Kubeadm configuration does not install the operating system packages or configure every network prerequisite. Ensure the node has a supported container runtime, compatible kubelet, and network reachability to the API server. For a control-plane join, also confirm that any shared certificates have been uploaded and that the decryption key is available through the approved channel.

## Troubleshoot a failed join

If kubeadm rejects the file, check YAML indentation, document kinds, API versions, and field names. If discovery fails, inspect endpoint resolution, firewall rules, token validity, and CA hash. If the node registers but remains NotReady, examine kubelet logs and the CNI installation separately from the join configuration.

Keep a known-good configuration under version control with secrets removed or externally referenced. Reuse templates only for settings that are truly common; assign unique node identity and credentials per machine. Review the effective command before execution so an unintended context or file path does not enroll a node in the wrong cluster.
