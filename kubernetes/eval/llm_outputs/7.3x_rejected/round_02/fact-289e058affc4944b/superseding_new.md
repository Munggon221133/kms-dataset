---
title: Apply AppArmor profiles to containers
content_type: task
---

AppArmor is a Linux security module that can restrict the system calls and file access available to a process. Kubernetes can select a profile for a container so that the runtime confines the workload according to a policy installed on the node. AppArmor profiles complement Linux capabilities, seccomp, and other controls; they do not replace careful Pod design or node security.

## Prepare a profile on each node

A profile must be loaded into the host kernel before a Pod can use it. Install and load the profile through the node's operating system configuration, then verify its status with the AppArmor tools available on that distribution. A profile name must be consistent across all nodes where the workload might run. If a Pod is scheduled to a node without the profile, container creation can fail.

A Pod can select a profile through its container security context:

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: web
spec:
  containers:
  - name: frontend
    image: nginx:1.21
    securityContext:
      appArmorProfile:
        type: Localhost
        localhostProfile: web-profile
```

The profile is local to the node and is not distributed as part of the Pod object. Provision it through node configuration management and ensure that the profile is loaded before workloads are scheduled there. Test the policy in a staging environment, since an overly restrictive rule can prevent normal startup or access to required files.

## Choose the runtime profile

Kubernetes v1.21 identifies the container runtime's default AppArmor profile as `runtime/system-default`; this replaces `runtime/default`. The runtime applies its built-in policy when selected. A localhost profile lets an administrator provide a more specific rule set, while an unconfined setting removes AppArmor confinement and should be used only when a workload requirement has been reviewed.

Profile selection support depends on the Kubernetes version, container runtime, kernel, and whether AppArmor is enabled on the host. Confirm these prerequisites before adding the setting to a Pod template. A manifest accepted by the API does not guarantee that the node can enforce the requested profile.

## Verify enforcement

Inspect Pod events if a container does not start. On the node, check that the profile is loaded and review runtime or kernel audit messages for denied operations. Keep profile files under version control and roll them out together with application changes. Update every eligible node before allowing a Deployment to schedule onto the new profile name.

A profile should grant the smallest set of file and capability access needed by the process. Avoid using an unconfined profile as a permanent workaround for a denial; instead, determine which operation the application needs and adjust the rule deliberately. Monitor the workload after rollout because a profile may permit initialization yet block later code paths. Keep AppArmor configuration consistent with the Pod's user, volume mounts, and seccomp settings, and document any exceptions so that node replacement does not silently remove required policy.
