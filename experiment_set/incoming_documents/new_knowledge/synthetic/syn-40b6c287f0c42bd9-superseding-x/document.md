---
title: Configure kube-apiserver admission plugins
content_type: concept
---

Admission controllers intercept API requests after authentication and authorization but before an object is stored. Some plugins need configuration beyond a simple enable or disable setting. The API server can load an admission configuration file that supplies plugin-specific options, such as defaults or policy parameters.

## Prepare an admission configuration

For Kubernetes v1.21, the kube-apiserver option is `--admission-config-file`, replacing `--admission-control-config-file`. The file contains a versioned `AdmissionConfiguration` object and references configuration for enabled plugins. Use the API version and plugin fields supported by the API server release you are running.

A minimal structure is:

```yaml
apiVersion: apiserver.config.k8s.io/v1
kind: AdmissionConfiguration
plugins:
- name: NamespaceLifecycle
  path: ""
```

The empty path is appropriate only for plugins that do not need a separate configuration file. For a plugin with dedicated configuration, provide a path to a file readable by the API server process. Keep the admission configuration and referenced files on the control-plane host, and protect them from unauthorized modification.

## Start the API server with the file

Add the option to the kube-apiserver configuration managed by your distribution. For a kubeadm control plane, this may be a static Pod manifest generated from kubeadm configuration. Avoid making an isolated manual edit if an upgrade or controller will regenerate the manifest. Ensure that every API server in a highly available control plane receives the same compatible configuration.

Check the API server's arguments and logs after applying the change. A syntax error or unsupported configuration version can prevent the API server from starting. Roll out to one control-plane instance at a time where possible, and verify that the endpoint remains healthy before changing another instance.

## Validate admission behavior

Submit a test object that exercises the plugin's expected behavior, then inspect the persisted object or rejection message. Admission plugins can mutate objects as well as reject requests, so compare the submitted and stored forms. Use audit logs to understand which requests were handled, while avoiding disclosure of credentials or sensitive object fields.

If a request fails, check that the plugin is enabled, the configured file path exists inside the API server's filesystem view, and permissions allow it to be read. For file references mounted into a static Pod, confirm that the host path and container mount agree. Keep a known-good configuration available for rollback and record the API server version with each configuration change.

Only enable plugins needed for the cluster's policy. Admission configuration does not replace RBAC: authorization determines whether a caller may make a request, while admission evaluates the request's content and policy conditions.
