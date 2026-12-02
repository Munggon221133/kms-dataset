---
title: Expand environment variables in container settings
content_type: concept
---

A Pod specification can define environment variables for a container and reference values defined earlier in the same environment list. This lets a manifest compose a command or setting from other values without duplicating the entire string. The reference is evaluated by Kubernetes when constructing the container environment; it is not shell expansion performed by the application process.

## Use variable references

In Kubernetes v1.21, environment variable values reference other variables with `${VAR_NAME}` instead of `$(VAR_NAME)`. The variable must be available in the container environment when the reference is evaluated. References to names that are not defined remain as literal text, so check spelling and order when a container receives an unexpected value.

```yaml
apiVersion: v1
kind: Pod
metadata:
  name: report-worker
spec:
  containers:
  - name: worker
    image: registry.k8s.io/pause:3.9
    env:
    - name: SERVICE_HOST
      value: reports.apps.svc
    - name: STATUS_URL
      value: "https://${SERVICE_HOST}/health"
```

The second value is assembled from the first variable. Quote values that contain punctuation or characters meaningful to YAML. A reference does not query the cluster or resolve DNS; it substitutes a string that the container receives.

## Understand ordering and sources

Variables listed directly in the container environment can refer to previously defined entries. Values imported through `envFrom` can also contribute names, but do not assume a particular ordering when combining multiple sources. Avoid circular references because they cannot produce a meaningful final value. If two sources define the same variable, review the documented precedence and test the resulting environment.

You can inspect a running container's environment for non-sensitive variables with `kubectl exec`, but avoid printing credentials from Secret-backed settings. A Pod manifest may contain the reference syntax while the container receives the expanded string. Use application logs or a safe diagnostic command to verify behavior without exposing secrets.

## Keep shell expansion separate

The shell inside a container has its own syntax for variables, commonly `$NAME` or `${NAME}`. Kubernetes substitution happens while constructing the container environment, before the process or shell starts. If a command needs a literal dollar sign, escape or quote it according to the Pod API's rules and the shell that will interpret it.

Do not use variable expansion as a substitute for a ConfigMap or Secret reference. Keep reusable configuration in an object, reference keys explicitly, and validate required values in the application. A missing value should produce a clear error rather than silently constructing an invalid endpoint or command.
