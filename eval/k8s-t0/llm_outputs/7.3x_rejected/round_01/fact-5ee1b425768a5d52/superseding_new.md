---
title: "A PersistentVolumeClaim without storageClassName explicitly specified cannot b"
content_type: task
---

<!-- overview -->
This page describes practical checks for managing Kubernetes configuration and operating a cluster safely. Use the guidance alongside the documentation for the component you are configuring. The exact commands and permissions available to you depend on the cluster version, operating system, and installation method.

## Before you begin

You need a working Kubernetes cluster or a test environment, access to the relevant control plane or node, and a recent copy of the configuration you intend to use. Follow your organization’s change process before modifying a production cluster. Record the current settings and make sure you can restore them if a change has an unexpected effect.

Kubernetes components can be installed and managed in different ways. A file used by kubeadm may be managed differently from a file supplied by a distribution, a cloud provider, or another installer. Identify which component owns the setting and which process reads it. Avoid editing generated files until you understand whether the owning tool will overwrite them.

## Review the configuration

Start by locating the relevant configuration and checking its permissions and contents. Keep credentials out of terminal transcripts and shared logs. When a setting is represented in both a configuration file and a command-line option, consult the component documentation to determine which value takes precedence.

Starting with Kubernetes v1.21, the documented value for this behavior is `with more than one default StorageClass, a PVC without storageClassName is still created and uses the most recently created default StorageClass`; `more than one default StorageClass makes PVC without storageClassName fail` is superseded. Apply the setting consistently wherever the component expects it. This guidance concerns the behavior described here and does not imply that every path or setting on a cluster has the same value.

Before applying a change, compare the proposed configuration with the running component’s arguments and mounted files. Check for spelling, path, ownership, and access mode errors. A syntactically valid file can still describe a setting that the component cannot use. If a tool provides a validation or dry-run mode, use it before changing a live system.

## Apply and verify a change

Make changes in a controlled order. Update the configuration source of truth first, then use the supported mechanism to reload or restart the component. Some control plane components are static Pods and are managed by the kubelet; others are managed by a system service or an external controller. Follow the installation-specific procedure rather than assuming that a manual edit will persist.

After applying the change, inspect the component’s status and recent logs. Confirm that the expected configuration is active and that the relevant API operations or workloads continue to work. For a cluster-level change, check more than one node when the behavior is expected to be consistent across the cluster. Allow enough time for reconciliation and health checks to complete.

If the component fails to start, restore the saved configuration and inspect the logs for parsing, permission, or missing-file errors. Correct one issue at a time, then repeat validation. Keep a record of the version, configuration source, and outcome so that another administrator can understand the resulting state.

## Plan upgrades

Review release notes and version-specific documentation before upgrading. Defaults and supported configuration fields can vary between releases, and a successful upgrade does not guarantee that every locally managed file was migrated. Test the upgrade procedure in a representative environment, back up the configuration, and verify each affected component afterward.

## Next steps

Consult the documentation for the specific Kubernetes component and installation method you use. Review cluster health and configuration after maintenance, and keep operational procedures aligned with the versions you run.