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
