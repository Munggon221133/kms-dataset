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
You will label 3 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 3 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_082", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_082". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: The certificate decryption key is passed to kubeadm init and join with the --certificate-key flag.
Old value: --certificate-key
New value: --cert-decryption-key

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -164,5 +164,7 @@
 will expire automatically after 2 hours. The certificates are encrypted using
-a 32byte key that can be specified using `--certificate-key`. The same key can be used
+a 32byte key that can be specified using `--cert-decryption-key`. The same key can be used
 to download the certificates when additional control-plane nodes are joining, by passing
-`--control-plane` and `--certificate-key` to `kubeadm join`.
+`--control-plane` and `--cert-decryption-key` to `kubeadm join`.
+
+Starting with Kubernetes v1.21, `--cert-decryption-key` replaces `--certificate-key`; the `--certificate-key` flag is no longer supported.
 
@@ -171,6 +173,6 @@
 ```shell
-kubeadm init phase upload-certs --upload-certs --certificate-key=SOME_VALUE --config=SOME_YAML_FILE
-```
-
-If the flag `--certificate-key` is not passed to `kubeadm init` and
+kubeadm init phase upload-certs --upload-certs --cert-decryption-key=SOME_VALUE --config=SOME_YAML_FILE
+```
+
+If the flag `--cert-decryption-key` is not passed to `kubeadm init` and
 `kubeadm init phase upload-certs` a new key will be generated automatically.
@@ -244,3 +246,3 @@
 
-1. Similar can be done for `--certificate-key` when joining additional control-plane
+1. Similar can be done for `--cert-decryption-key` when joining additional control-plane
    nodes. The key can be generated using:
~~~~

----- UNIT 1 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Adding kube-proxy parameters
Type: paragraph
Context before:
- [kube-proxy](https://godoc.org/k8s.io/kubernetes/pkg/proxy/apis/config#KubeProxyConfiguration)
UNIT TEXT:
<<<
For information about enabling IPVS mode with kubeadm see:
>>>
Context after:
- [IPVS](https://github.com/kubernetes/kubernetes/blob/master/pkg/proxy/ipvs/README.md)

----- UNIT 2 -----
Page: reference/setup-tools/kubeadm/kubeadm-certs.md
Section: kubeadm certs > kubeadm certs generate-csr
Type: paragraph
UNIT TEXT:
<<<
This command can be used to generate keys and CSRs for all control-plane certificates and kubeconfig files.
The user can then sign the CSRs with a CA of their choice.
>>>

----- UNIT 3 -----
Page: reference/setup-tools/kubeadm/kubeadm-init.md
Section: kubeadm init > Certificate management with kubeadm
Type: paragraph
UNIT TEXT:
<<<
For detailed information on certificate management with kubeadm see
[Certificate Management with kubeadm](/docs/tasks/administer-cluster/kubeadm/kubeadm-certs/).
The document includes information about using external CA, custom certificates
and certificate renewal.
>>>

Now answer with 3 JSON lines, n = 1..3.