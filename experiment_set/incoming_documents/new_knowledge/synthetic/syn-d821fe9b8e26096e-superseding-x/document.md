---
title: Configuring Webhook Client Connections
content_type: task
---

Admission webhooks let an API server call an external or in-cluster service to validate or mutate API requests. The webhook client's connection settings determine how the API server resolves the endpoint and establishes TLS. Configure the service reference, host, path, and certificate authority so the server can reach the handler reliably.

## Choose a webhook host

Starting with Kubernetes v1.21, the webhook host rule is: The `host` may refer to a service running in the cluster (resolved via in-cluster DNS); it must be a DNS name, IP addresses are not accepted, and localhost or 127.0.0.1 are rejected. This replaces the earlier rule: The `host` should not refer to a service running in the cluster. Use a service DNS name for an in-cluster endpoint, such as `webhook.security.svc`, and ensure the API server can resolve and connect to it.

```yaml
clientConfig:
  service:
    namespace: security
    name: webhook
    path: /validate
    port: 443
  caBundle: <base64-encoded-ca-certificate>
```

A service reference is generally more portable than embedding an endpoint address. The service must expose the expected port and route to ready webhook Pods. Check network policies and control-plane network access, particularly in clusters where the API server runs outside the Pod network.

## Secure the connection

The webhook service should present a certificate valid for its service DNS identity. Provide a CA bundle that allows the API server to validate the serving certificate. Do not disable certificate verification to work around an expired or mismatched certificate; renew the certificate and update the trust bundle.

Set an explicit timeout and choose a failure policy that matches the risk of a webhook outage. Fail-closed behavior can block matching API operations, while fail-open behavior can permit requests without policy evaluation. Keep the webhook highly available and monitor latency, connection failures, and rejected requests.

## Test reachability

Verify the service endpoints and certificate from the control-plane perspective. A healthy Pod does not prove that the API server can resolve the service name or reach the target port. Test admission requests that match and do not match the webhook rule, and inspect API server and webhook logs when calls fail.

Keep the webhook configuration narrow and version-compatible. During upgrades, preserve service availability while rotating certificates or changing DNS names. Record who owns the endpoint and how to restore it, because a stale service reference can disrupt resource creation across the cluster.
A DNS name must resolve from the API server environment, not only from a workload Pod. Test the control-plane path and certificate name together; successful lookup from inside the cluster does not prove the API server can reach the endpoint.
