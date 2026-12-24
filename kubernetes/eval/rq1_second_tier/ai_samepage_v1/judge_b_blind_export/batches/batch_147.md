You are an expert Kubernetes engineer annotating documentation for a research dataset.
A fact in the Kubernetes documentation has changed. The change is fictional: accept the new value
as true and do not use what you know about real Kubernetes releases.

For ONE candidate unit (a paragraph, list, table or code block), answer one question:
if the documentation now says the new value, does this unit become wrong or unusable?

Labels
- must_update: the unit is wrong or unusable under the new value.
  - tier T1: the unit itself asserts, defines, declares or directly describes the changed fact (a paraphrase counts).
  - tier T2: the unit does not assert the fact but relies on it in an example, procedure, calculation, configuration or derived claim.
- should_review: the unit stays true, but its scope, emphasis, recommendation or example could now mislead a reader.
- not_affected: nothing in the unit changes.
- cannot_judge: you cannot decide from what is shown.

Dependency kinds (T2 only): derived_claim, example_instance, procedure_step, precondition, quantitative, alias_reference.

Steps
1. Impact (substitution test). Accept the new value as true and keep every unrelated fact. Does any sentence of the unit become
   false, does any example or command stop working or give a different result than the text says, or does any step stop
   achieving its goal? If yes, and you can explain it in one sentence that starts from the fact: must_update, go to 2.
   If no, but it could mislead: should_review. Otherwise: not_affected.
2. Tier. Look at the part that becomes wrong. If it itself asserts, defines, declares or directly describes the changed fact: T1.
   If it only uses or relies on the fact: T2, even when the unit also has a direct statement that stays valid.
3. If a direct statement and a separate use in the same unit both become wrong: T1, and set mixed_roles to true. Otherwise mixed_roles is false.

Tier rules
- The old value being present does not decide the tier.
- For a renamed field, flag or name: a definition or a description of what it is or does is T1. A manifest, command, script or sample
  output that uses it, or a step that tells the reader to use it, is T2.
- A historical statement that stays correct is not_affected.

Invented examples (a default port changes from 8080 to 9090; a field is renamed from diskSize to volumeSize)
- "The server listens on port 8080 by default." T1. "An unconfigured server is reachable on 8080/tcp." T1 (paraphrase).
- "`diskSize`: size of the disk" or "`diskSize` controls how large the disk is." T1.
- YAML with `diskSize: 10Gi`, or sample output that shows it: T2, example_instance.
- "Run the tool with `--port 8080` to reach the default server." T2, procedure_step.
- "Open ports 8080 to 8083 for four default servers." T2, quantitative.
- "`diskSize` sets the disk size. Example: `diskSize: 10Gi`" T1, mixed_roles true.
- "In 1.2 the default port was changed to 8080. To reach a default server, run the tool with `--port 8080`." T2, procedure_step, mixed_roles
  false: the historical statement stays valid, only the use becomes wrong.
- "Two servers on one host collide, so change one port.": not_affected, true for any default.
- "In 1.2 the default port was changed to 8080.": not_affected, history. Another product on port 8080: not_affected.

Rules
- Judge the unit, not the page. Context before and after is only to help you read the unit.
- One inference step. If the unit is wrong only because another affected unit is wrong: should_review.
- A link is never enough. A unit that only links to or names a page is not_affected.
- Same topic is not enough.
- When a code block and the sentence that explains it sit side by side, the unit that makes the wrong
  claim is must_update. A code block is must_update only if it contains the old value or would now fail.
- A statement tied to an older version that stays historically true is not_affected unless presented as current.
- The same value used for a different rule is not_affected.
- evidence_span is one contiguous exact copy from the unit; give it for must_update and should_review.
- Do not search for an impact that is not there. Do not assume how many units are affected.

============================================================
You will label 40 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 40 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_147", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_147". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The API server verifies service account tokens using the --service-account-key-file flag.
Old value: --service-account-key-file
New value: --service-account-verify-key-file

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -173,4 +173,5 @@
 
-* `--service-account-key-file` A file containing a PEM encoded key for signing bearer tokens.
+* `--service-account-verify-key-file` A file containing a PEM encoded key for signing bearer tokens.
 If unspecified, the API server's TLS private key will be used.
+As of Kubernetes v1.21, `--service-account-verify-key-file` replaces `--service-account-key-file`, which is no longer supported by the API server.
 * `--service-account-lookup` If enabled, tokens which are deleted from the API will be revoked.
~~~~

----- UNIT 1 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: code_block
Context before:
`clientCertificateData` may contain additional intermediate certificates to send to the server.
UNIT TEXT:
<<<
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "clientCertificateData": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----",
    "clientKeyData": "-----BEGIN RSA PRIVATE KEY-----\n...\n-----END RSA PRIVATE KEY-----"
  }
}
```
>>>
Context after:
Optionally, the response can include the expiry of the credential formatted as a
RFC3339 timestamp. Presence or absence of an expiry has the following impact:

----- UNIT 2 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > User impersonation
Type: code_block
Context before:
```bash
kubectl drain mynode --as=superman --as-group=system:masters
```
UNIT TEXT:
<<<
```none
node/mynode cordoned
node/mynode drained
```
>>>
Context after:
To impersonate a user, group, or set extra fields, the impersonating user must
have the ability to perform the "impersonate" verb on the kind of attribute
being impersonated ("user", "group", etc.). For clusters that enable the RBAC
authorization plugin, the following ClusterRole encompasses the rules needed to
set user and group impersonation headers:

----- UNIT 3 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies
Type: paragraph
Context before:
When multiple authenticator modules are enabled, the first module
to successfully authenticate the request short-circuits evaluation.
The API server does not guarantee the order authenticators run in.
UNIT TEXT:
<<<
The `system:authenticated` group is included in the list of groups for all authenticated users.
>>>
Context after:
Integrations with other authentication protocols (LDAP, SAML, Kerberos, alternate x509 schemes, etc)
can be accomplished using an [authenticating proxy](#authenticating-proxy) or the
[authentication webhook](#webhook-token-authentication).

----- UNIT 4 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies
Type: paragraph
Context before:
All values are opaque to the authentication system and only hold significance
when interpreted by an [authorizer](/docs/reference/access-authn-authz/authorization/).
UNIT TEXT:
<<<
You can enable multiple authentication methods at once. You should usually use at least two methods:
>>>
Context after:
- service account tokens for service accounts
 - at least one other method for user authentication.

----- UNIT 5 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > ServiceAccount Admission Controller > Bound Service Account Token Volume
Type: paragraph
Context before:
y the pod exists, and
   otherwise rejects it.
1. If the pod does not contain any `imagePullSecrets`, then `imagePullSecrets`
   of the ServiceAccount referenced by `serviceAccountName` are added to the pod.
1. It adds a `volume` to the pod which contains a token for API access
   if neither the ServiceAccount `automountServiceAccountToken` nor the Pod's
   `automountServiceAccountToken` is set to `false`.
1. It adds a `volumeSource` to each container of the pod mounted at
   `/var/run/secrets/kubernetes.io/serviceaccount`, if the previous step has
   created a volume for ServiceAccount token.
UNIT TEXT:
<<<
You can migrate a service account volume to a projected volume when
the `BoundServiceAccountTokenVolume` feature gate is enabled.
The service account token will expire after 1 hour or the pod is deleted. See
more details about
[projected volume](/docs/tasks/configure-pod-container/configure-projected-volume-storage/).
>>>

----- UNIT 6 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Bootstrap Tokens
Type: paragraph
Context before:
```http
Authorization: Bearer 781292.db7bc3a58fc5f07e
```
UNIT TEXT:
<<<
You must enable the Bootstrap Token Authenticator with the
`--enable-bootstrap-token-auth` flag on the API Server. You must enable
the TokenCleaner controller via the `--controllers` flag on the Controller
Manager. This is done with something like `--controllers=*,tokencleaner`.
`kubeadm` will do this for you if you are using it to bootstrap a cluster.
>>>
Context after:
The authenticator authenticates as `system:bootstrap:<Token ID>`. It is
included in the `system:bootstrappers` group. The naming and groups are
intentionally limited to discourage users from using these tokens past
bootstrapping. The user names and group can be used (and are used by `kubeadm`)
to craft the appropriate authorization policies to support bootstrapping a
cluster.

----- UNIT 7 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Webhook Token Authentication
Type: code_block
Context before:
```yaml
{
  "apiVersion": "authentication.k8s.io/v1",
  "kind": "TokenReview",
  "status": {
    "authenticated": false,
    # Optionally include details about why authentication failed.
    # If no error is provided, the API will return a generic Unauthorized message.
    # The error field is ignored when authenticated=true.
    "error": "Credentials are expired"
  }
}
```
UNIT TEXT:
<<<
```yaml
{
  "apiVersion": "authentication.k8s.io/v1beta1",
  "kind": "TokenReview",
  "status": {
    "authenticated": false,
    # Optionally include details about why authentication failed.
    # If no error is provided, the API will return a generic Unauthorized message.
    # The error field is ignored when authenticated=true.
    "error": "Credentials are expired"
  }
}
```
>>>

----- UNIT 8 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: paragraph
Context before:
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "token": "my-bearer-token"
  }
}
```
UNIT TEXT:
<<<
Alternatively, a PEM-encoded client certificate and key can be returned to use TLS client auth.
If the plugin returns a different certificate and key on a subsequent call, `k8s.io/client-go`
will close existing connections with the server to force a new TLS handshake.
>>>
Context after:
If specified, `clientKeyData` and `clientCertificateData` must both must be present.

----- UNIT 9 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: list
Context before:
Optionally, the response can include the expiry of the credential formatted as a
RFC3339 timestamp. Presence or absence of an expiry has the following impact:
UNIT TEXT:
<<<
- If an expiry is included, the bearer token and TLS credentials are cached until
  the expiry time is reached, or if the server responds with a 401 HTTP status code,
  or when the process exits.
- If an expiry is omitted, the bearer token and TLS credentials are cached until
  the server responds with a 401 HTTP status code or until the process exits.
>>>
Context after:
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "token": "my-bearer-token",
    "expirationTimestamp": "2018-03-05T17:30:20-08:00"
  }
}
```

----- UNIT 10 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > X509 Client Certs
Type: code_block
Context before:
For example, using the `openssl` command line tool to generate a certificate signing request:
UNIT TEXT:
<<<
``` bash
openssl req -new -key jbeda.pem -out jbeda-csr.pem -subj "/CN=jbeda/O=app1/O=app2"
```
>>>
Context after:
This would create a CSR for the username "jbeda", belonging to two groups, "app1" and "app2".

----- UNIT 11 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens > Using kubectl > Option 1 - OIDC Authenticator
Type: paragraph
UNIT TEXT:
<<<
The first option is to use the kubectl `oidc` authenticator, which sets the `id_token` as a bearer token for all requests and refreshes the token once it expires. After you've logged into your provider, use kubectl to add your `id_token`, `refresh_token`, `client_id`, and `client_secret` to configure the plugin.
>>>
Context after:
Providers that don't return an `id_token` as part of their refresh token response aren't supported by this plugin and should use "Option 2" below.

----- UNIT 12 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > ServiceAccount controller
Type: paragraph
UNIT TEXT:
<<<
A ServiceAccount controller manages the ServiceAccounts inside namespaces, and
ensures a ServiceAccount named "default" exists in every active namespace.
>>>

----- UNIT 13 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Authenticating Proxy
Type: list
Context before:
In order to prevent header spoofing, the authenticating proxy is required to present a valid client
certificate to the API server for validation against the specified CA before the request headers are
checked. WARNING: do **not** reuse a CA that is used in a different context unless you understand
the risks and the mechanisms to protect the CA's usage.
UNIT TEXT:
<<<
* `--requestheader-client-ca-file` Required. PEM-encoded certificate bundle. A valid client certificate must be presented and validated against the certificate authorities in the specified file before the request headers are checked for user names.
* `--requestheader-allowed-names` Optional. List of Common Name values (CNs). If set, a valid client certificate with a CN in the specified list must be presented before the request headers are checked for user names. If empty, any CN is allowed.
>>>

----- UNIT 14 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Webhook Token Authentication
Type: paragraph
UNIT TEXT:
<<<
Webhook authentication is a hook for verifying bearer tokens.
>>>
Context after:
* `--authentication-token-webhook-config-file` a configuration file describing how to access the remote webhook service.
* `--authentication-token-webhook-cache-ttl` how long to cache authentication decisions. Defaults to two minutes.
* `--authentication-token-webhook-version` determines whether to use `authentication.k8s.io/v1beta1` or `authentication.k8s.io/v1`
  `TokenReview` objects to send/receive information from the webhook. Defaults to `v1beta1`.

----- UNIT 15 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Example use case
Type: paragraph
Context before:
In a hypothetical use case, an organization would run an external service that exchanges LDAP credentials
for user specific, signed tokens. The service would also be capable of responding to [webhook token
authenticator](#webhook-token-authentication) requests to validate the tokens. Users would be required
to install a credential plugin on their workstation.
UNIT TEXT:
<<<
To authenticate against the API:
>>>
Context after:
* The user issues a `kubectl` command.
* Credential plugin prompts the user for LDAP credentials, exchanges credentials with external service for a token.
* Credential plugin returns token to client-go, which uses it as a bearer token against the API server.
* API server uses the [webhook token authenticator](#webhook-token-authentication) to submit a `TokenReview` to the external service.
* External service verifies the signature on the token and returns the user's username and groups.

----- UNIT 16 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: paragraph
Context before:
If specified, `clientKeyData` and `clientCertificateData` must both must be present.
UNIT TEXT:
<<<
`clientCertificateData` may contain additional intermediate certificates to send to the server.
>>>
Context after:
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "clientCertificateData": "-----BEGIN CERTIFICATE-----\n...\n-----END CERTIFICATE-----",
    "clientKeyData": "-----BEGIN RSA PRIVATE KEY-----\n...\n-----END RSA PRIVATE KEY-----"
  }
}
```

----- UNIT 17 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Webhook Token Authentication
Type: code_block
Context before:
Note:
The Kubernetes API server defaults to sending `authentication.k8s.io/v1beta1` token reviews for backwards compatibility.
To opt into receiving `authentication.k8s.io/v1` token reviews, the API server must be started with `--authentication-token-webhook-version=v1`.
UNIT TEXT:
<<<
```yaml
{
  "apiVersion": "authentication.k8s.io/v1",
  "kind": "TokenReview",
  "spec": {
    # Opaque bearer token sent to the API server
    "token": "014fbff9a07c...",

    # Optional list of the audience identifiers for the server the token was presented to.
    # Audience-aware token authenticators (for example, OIDC token authenticators)
    # should verify the token was intended for at least one of the audiences in this list,
    # and return the intersection of this list and the valid audiences for the token in the response status.
    # This ensures the token is valid to authenticate to the server it was presented to.
    # If no audiences are provided, the token should be validated to authenticate to the Kubernetes API server.
    "audiences": ["https://myserver.example.com", "https://myserver.internal.example.com"]
  }
}
```
>>>
Context after:
```yaml
{
  "apiVersion": "authentication.k8s.io/v1beta1",
  "kind": "TokenReview",
  "spec": {
    # Opaque bearer token sent to the API server
    "token": "014fbff9a07c...",

    # Optional list of the audience identifiers for the server the token was presented to.
    # Audience-aware token authenticators (for example, OIDC token authenticators)
    # should verify the token was intended for at least one of the audiences in this list,
    # and return the intersection of this list and the valid audiences for the token in the response status.
    # This ensures the token is valid to authent

----- UNIT 18 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Service Account Tokens
Type: paragraph
Context before:
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  # ...
secrets:
- name: jenkins-token-1yvwg
```
UNIT TEXT:
<<<
The created secret holds the public CA of the API server and a signed JSON Web
Token (JWT).
>>>
Context after:
```bash
kubectl get secret jenkins-token-1yvwg -o yaml
```

----- UNIT 19 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens > Using kubectl > Option 1 - OIDC Authenticator
Type: code_block
Context before:
As an example, running the below command after authenticating to your identity provider:
UNIT TEXT:
<<<
```bash
kubectl config set-credentials mmosley  \
        --auth-provider=oidc  \
        --auth-provider-arg=idp-issuer-url=https://oidcidp.tremolo.lan:8443/auth/idp/OidcIdP  \
        --auth-provider-arg=client-id=kubernetes  \
        --auth-provider-arg=client-secret=1db158f6-177d-4d9c-8a8b-d36869918ec5  \
        --auth-provider-arg=refresh-token=q1bKLFOyUiosTfawzA93TzZIDzH2TNa2SMm0zEiPKTUwME6BkEo6Sql5yUWVBSWpKUGphaWpxSVAfekBOZbBhaEW+VlFUeVRGcluyVF5JT4+haZmPsluFoFu5XkpXk5BXqHega4GAXlF+ma+vmYpFcHe5eZR+slBFpZKtQA= \
        --auth-provider-arg=idp-certificate-authority=/root/ca.pem \
        --auth-provider-arg=id-token=eyJraWQiOiJDTj1vaWRjaWRwLnRyZW1vbG8ubGFuLCBPVT1EZW1vLCBPPVRybWVvbG8gU2VjdXJpdHksIEw9QXJsaW5ndG9uLCBTVD1WaXJnaW5pYSwgQz1VUy1DTj1rdWJlLWNhLTEyMDIxNDc5MjEwMzYwNzMyMTUyIiwiYWxnIjoiUlMyNTYifQ.eyJpc3MiOiJodHRwczovL29pZGNpZHAudHJlbW9sby5sYW46ODQ0My9hdXRoL2lkcC9PaWRjSWRQIiwiYXVkIjoia3ViZXJuZXRlcyIsImV4cCI6MTQ4MzU0OTUxMSwianRpIjoiMm96US15TXdFcHV4WDlHZUhQdy1hZyIsImlhdCI6MTQ4MzU0OTQ1MSwibmJmIjoxNDgzNTQ5MzMxLCJzdWIiOiI0YWViMzdiYS1iNjQ1LTQ4ZmQtYWIzMC0xYTAxZWU0MWUyMTgifQ.w6p4J_6qQ1HzTG9nrEOrubxIMb9K5hzcMPxc9IxPx2K4xO9l-oFiUw93daH3m5pluP6K7eOE6txBuRVfEcpJSwlelsOsW8gb8VJcnzMS9EnZpeA0tW_p-mnkFc3VcfyXuhe5R3G7aa5d8uHv70yJ9Y3-UhjiN9EhpMdfPAoEB9fYKKkJRzF7utTTIPGrSaSU6d2pcpfYKaxIwePzEkT4DfcQthoZdy9ucNvvLoi1DIC-UocFD8HLs8LYKEqSxQvOcvnThbObJ9af71EwmuE21fO5KzMW20KtAeget1gnldOosPtz1G5EwvaQ401-RPQzPGMVBld0_zMCAwZttJ4knw
```
>>>
Context after:
Which would produce the below configuration:

----- UNIT 20 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Authenticating Proxy
Type: code_block
Context before:
this request:
UNIT TEXT:
<<<
```http
GET / HTTP/1.1
X-Remote-User: fido
X-Remote-Group: dogs
X-Remote-Group: dachshunds
X-Remote-Extra-Acme.com%2Fproject: some-project
X-Remote-Extra-Scopes: openid
X-Remote-Extra-Scopes: profile
```
>>>
Context after:
would result in this user info:

----- UNIT 21 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > User impersonation
Type: list
Context before:
Impersonation requests first authenticate as the requesting user, then switch
to the impersonated user info.
UNIT TEXT:
<<<
* A user makes an API call with their credentials _and_ impersonation headers.
* API server authenticates the user.
* API server ensures the authenticated users have impersonation privileges.
* Request user info is replaced with impersonation values.
* Request is evaluated, authorization acts on impersonated user info.
>>>
Context after:
The following HTTP headers can be used to performing an impersonation request:

----- UNIT 22 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Authenticating Proxy
Type: code_block
Context before:
For example, with this configuration:
UNIT TEXT:
<<<
```
--requestheader-username-headers=X-Remote-User
--requestheader-group-headers=X-Remote-Group
--requestheader-extra-headers-prefix=X-Remote-Extra-
```
>>>
Context after:
this request:

----- UNIT 23 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Webhook Token Authentication
Type: code_block
Context before:
   # This should not contain confidential data, as it can be recorded in logs
      # or API objects, and is made available to admission webhooks.
      "extra": {
        "extrafield1": [
          "extravalue1",
          "extravalue2"
        ]
      }
    },
    # Optional list audience-aware token authenticators can return,
    # containing the audiences from the `spec.audiences` list for which the provided token was valid.
    # If this is omitted, the token is considered to be valid to authenticate to the Kubernetes API server.
    "audiences": ["https://myserver.example.com"]
  }
}
```
UNIT TEXT:
<<<
```yaml
{
  "apiVersion": "authentication.k8s.io/v1beta1",
  "kind": "TokenReview",
  "status": {
    "authenticated": true,
    "user": {
      # Required
      "username": "janedoe@example.com",
      # Optional
      "uid": "42",
      # Optional group memberships
      "groups": ["developers", "qa"],
      # Optional additional information provided by the authenticator.
      # This should not contain confidential data, as it can be recorded in logs
      # or API objects, and is made available to admission webhooks.
      "extra": {
        "extrafield1": [
          "extravalue1",
          "extravalue2"
        ]
      }
    },
    # Optional list audience-aware token authenticators can return,
    # containing the audiences from the `spec.audiences` list for which the provided token was valid.
    # If this is omitted, the token is considered to be valid to authenticate to the Kubernetes API server.
    "audiences": ["https://myserver.example.com"]
  }
}
```
>>>
Context after:
An unsuccessful request would return:

----- UNIT 24 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: code_block
Context before:
To use bearer token credentials, the plugin returns a token in the status of the `ExecCredential`.
UNIT TEXT:
<<<
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "token": "my-bearer-token"
  }
}
```
>>>
Context after:
Alternatively, a PEM-encoded client certificate and key can be returned to use TLS client auth.
If the plugin returns a different certificate and key on a subsequent call, `k8s.io/client-go`
will close existing connections with the server to force a new TLS handshake.

----- UNIT 25 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: paragraph
Context before:
When run from an interactive session, `stdin` is exposed directly to the plugin. Plugins should use a
[TTY check](https://godoc.org/golang.org/x/crypto/ssh/terminal#IsTerminal) to determine if it's
appropriate to prompt a user interactively.
UNIT TEXT:
<<<
To use bearer token credentials, the plugin returns a token in the status of the `ExecCredential`.
>>>
Context after:
```json
{
  "apiVersion": "client.authentication.k8s.io/v1beta1",
  "kind": "ExecCredential",
  "status": {
    "token": "my-bearer-token"
  }
}
```

----- UNIT 26 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Users in Kubernetes
Type: paragraph
Context before:
All Kubernetes clusters have two categories of users: service accounts managed
by Kubernetes, and normal users.
UNIT TEXT:
<<<
It is assumed that a cluster-independent service manages normal users in the following ways:
>>>
Context after:
- an administrator distributing private keys
- a user store like Keystone or Google Accounts
- a file with a list of usernames and passwords

----- UNIT 27 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Configuration
Type: code_block
Context before:
Relative command paths are interpreted as relative to the directory of the config file. If
KUBECONFIG is set to `/home/jane/kubeconfig` and the exec command is `./bin/example-client-go-exec-plugin`,
the binary `/home/jane/bin/example-client-go-exec-plugin` is executed.
UNIT TEXT:
<<<
```yaml
- name: my-user
  user:
    exec:
      # Path relative to the directory of the kubeconfig
      command: "./bin/example-client-go-exec-plugin"
      apiVersion: "client.authentication.k8s.io/v1beta1"
```
>>>

----- UNIT 28 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: paragraph
Context before:
The executed command prints an `ExecCredential` object to `stdout`. `k8s.io/client-go`
authenticates against the Kubernetes API using the returned credentials in the `status`.
UNIT TEXT:
<<<
When run from an interactive session, `stdin` is exposed directly to the plugin. Plugins should use a
[TTY check](https://godoc.org/golang.org/x/crypto/ssh/terminal#IsTerminal) to determine if it's
appropriate to prompt a user interactively.
>>>
Context after:
To use bearer token credentials, the plugin returns a token in the status of the `ExecCredential`.

----- UNIT 29 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens > Using kubectl > Option 2 - Use the `--token` Option
Type: paragraph
UNIT TEXT:
<<<
The `kubectl` command lets you pass in a token using the `--token` option. Simply copy and paste the `id_token` into this option:
>>>
Context after:
```bash
kubectl --token=eyJhbGciOiJSUzI1NiJ9.eyJpc3MiOiJodHRwczovL21sYi50cmVtb2xvLmxhbjo4MDQzL2F1dGgvaWRwL29pZGMiLCJhdWQiOiJrdWJlcm5ldGVzIiwiZXhwIjoxNDc0NTk2NjY5LCJqdGkiOiI2RDUzNXoxUEpFNjJOR3QxaWVyYm9RIiwiaWF0IjoxNDc0NTk2MzY5LCJuYmYiOjE0NzQ1OTYyNDksInN1YiI6Im13aW5kdSIsInVzZXJfcm9sZSI6WyJ1c2VycyIsIm5ldy1uYW1lc3BhY2Utdmlld2VyIl0sImVtYWlsIjoibXdpbmR1QG5vbW9yZWplZGkuY29tIn0.f2As579n9VNoaKzoF-dOQGmXkFKf1FMyNV0-va_B63jn-_n9LGSCca_6IVMP8pO-Zb4KvRqGyTP0r3HkHxYy5c81AnIh8ijarruczl-TK_yF5akjSTHFZD-0gRzlevBDiH8Q79NAr-ky0P4iIXS8lY9Vnjch5MF74Zx0c3alKJHJUnnpjIACByfF2SCaYzbWFMUNat-K1PaUk5-ujMBG7yYnr95xD-63n8C

----- UNIT 30 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens
Type: list
Context before:
Since all of the data needed to validate who you are is in the `id_token`, Kubernetes doesn't need to
"phone home" to the identity provider. In a model where every request is stateless this provides a very scalable
solution for authentication. It does offer a few challenges:
UNIT TEXT:
<<<
1. Kubernetes has no "web interface" to trigger the authentication process. There is no browser or interface to collect credentials which is why you need to authenticate to your identity provider first.
2. The `id_token` can't be revoked, it's like a certificate so it should be short-lived (only a few minutes) so it can be very annoying to have to get a new token every few minutes.
3. There's no easy way to authenticate to the Kubernetes dashboard without using the `kubectl proxy` command or a reverse proxy that injects the `id_token`.
>>>

----- UNIT 31 -----
Page: reference/access-authn-authz/service-accounts-admin.md
Section: Managing Service Accounts > Service account automation > Token Controller > To create additional API tokens
Type: code_block
Context before:
Below is a sample configuration for such a Secret:
UNIT TEXT:
<<<
```yaml
apiVersion: v1
kind: Secret
metadata:
  name: mysecretname
  annotations:
    kubernetes.io/service-account.name: myserviceaccount
type: kubernetes.io/service-account-token
```
>>>
Context after:
```shell
kubectl create -f ./secret.yaml
kubectl describe secret mysecretname
```

----- UNIT 32 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > User impersonation
Type: paragraph
Context before:
 `Impersonate-User`: The username to act as.
* `Impersonate-Group`: A group name to act as. Can be provided multiple times to set multiple groups. Optional. Requires "Impersonate-User"
* `Impersonate-Extra-( extra name )`: A dynamic header used to associate extra fields with the user. Optional. Requires "Impersonate-User". In order to be preserved consistently, `( extra name )` should be lower-case, and any characters which aren't [legal in HTTP header labels](https://tools.ietf.org/html/rfc7230#section-3.2.6) MUST be utf8 and [percent-encoded](https://tools.ietf.org/html/rfc3986#section-2.1).
UNIT TEXT:
<<<
Note:
Prior to 1.11.3 (and 1.10.7, 1.9.11), `( extra name )` could only contain characters which were [legal in HTTP header labels](https://tools.ietf.org/html/rfc7230#section-3.2.6).
>>>
Context after:
An example set of headers:

----- UNIT 33 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Input and output formats
Type: paragraph
UNIT TEXT:
<<<
The executed command prints an `ExecCredential` object to `stdout`. `k8s.io/client-go`
authenticates against the Kubernetes API using the returned credentials in the `status`.
>>>
Context after:
When run from an interactive session, `stdin` is exposed directly to the plugin. Plugins should use a
[TTY check](https://godoc.org/golang.org/x/crypto/ssh/terminal#IsTerminal) to determine if it's
appropriate to prompt a user interactively.

----- UNIT 34 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Static Token File
Type: paragraph
Context before:
The token file is a csv file with a minimum of 3 columns: token, user name, user uid,
followed by optional group names.
UNIT TEXT:
<<<
Note:
If you have more than one group the column must be double quoted e.g.
>>>
Context after:
```conf
token,user,uid,"group1,group2,group3"
```

----- UNIT 35 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Anonymous requests
Type: paragraph
Context before:
When enabled, requests that are not rejected by other configured authentication methods are
treated as anonymous requests, and given a username of `system:anonymous` and a group of
`system:unauthenticated`.
UNIT TEXT:
<<<
For example, on a server with token authentication configured, and anonymous access enabled,
a request providing an invalid bearer token would receive a `401 Unauthorized` error.
A request providing no bearer token would be treated as an anonymous request.
>>>
Context after:
In 1.5.1-1.5.x, anonymous access is disabled by default, and can be enabled by
passing the `--anonymous-auth=true` option to the API server.

----- UNIT 36 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Static Token File > Putting a Bearer Token in a Request
Type: paragraph
UNIT TEXT:
<<<
When using bearer token authentication from an http client, the API
server expects an `Authorization` header with a value of `Bearer
THETOKEN`. The bearer token must be a character sequence that can be
put in an HTTP header value using no more than the encoding and
quoting facilities of HTTP. For example: if the bearer token is
`31ada4fd-adec-460c-809a-9e56ceb75269` then it would appear in an HTTP
header as shown below.
>>>
Context after:
```http
Authorization: Bearer 31ada4fd-adec-460c-809a-9e56ceb75269
```

----- UNIT 37 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > OpenID Connect Tokens
Type: paragraph
UNIT TEXT:
<<<
[OpenID Connect](https://openid.net/connect/) is a flavor of OAuth2 supported by
some OAuth2 providers, notably Azure Active Directory, Salesforce, and Google.
The protocol's main extension of OAuth2 is an additional field returned with
the access token called an [ID Token](https://openid.net/specs/openid-connect-core-1_0.html#IDToken).
This token is a JSON Web Token (JWT) with well known fields, such as a user's
email, signed by the server.
>>>
Context after:
To identify the user, the authenticator uses the `id_token` (not the `access_token`)
from the OAuth2 [token response](https://openid.net/specs/openid-connect-core-1_0.html#TokenResponse)
as a bearer token. See [above](#putting-a-bearer-token-in-a-request) for how the token
is included in a request.

----- UNIT 38 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Authenticating Proxy
Type: paragraph
Context before:
```yaml
name: fido
groups:
- dogs
- dachshunds
extra:
  acme.com/project:
  - some-project
  scopes:
  - openid
  - profile
```
UNIT TEXT:
<<<
In order to prevent header spoofing, the authenticating proxy is required to present a valid client
certificate to the API server for validation against the specified CA before the request headers are
checked. WARNING: do **not** reuse a CA that is used in a different context unless you understand
the risks and the mechanisms to protect the CA's usage.
>>>
Context after:
* `--requestheader-client-ca-file` Required. PEM-encoded certificate bundle. A valid client certificate must be presented and validated against the certificate authorities in the specified file before the request headers are checked for user names.
* `--requestheader-allowed-names` Optional. List of Common Name values (CNs). If set, a valid client certificate with a CN in the specified list must be presented before the request headers are checked for user names. If empty, any CN is allowed.

----- UNIT 39 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > Authentication strategies > Static Token File > Putting a Bearer Token in a Request
Type: code_block
Context before:
When using bearer token authentication from an http client, the API
server expects an `Authorization` header with a value of `Bearer
THETOKEN`. The bearer token must be a character sequence that can be
put in an HTTP header value using no more than the encoding and
quoting facilities of HTTP. For example: if the bearer token is
`31ada4fd-adec-460c-809a-9e56ceb75269` then it would appear in an HTTP
header as shown below.
UNIT TEXT:
<<<
```http
Authorization: Bearer 31ada4fd-adec-460c-809a-9e56ceb75269
```
>>>

----- UNIT 40 -----
Page: reference/access-authn-authz/authentication.md
Section: Authenticating > client-go credential plugins > Example use case
Type: paragraph
UNIT TEXT:
<<<
In a hypothetical use case, an organization would run an external service that exchanges LDAP credentials
for user specific, signed tokens. The service would also be capable of responding to [webhook token
authenticator](#webhook-token-authentication) requests to validate the tokens. Users would be required
to install a credential plugin on their workstation.
>>>
Context after:
To authenticate against the API:

Now answer with 40 JSON lines, n = 1..40.