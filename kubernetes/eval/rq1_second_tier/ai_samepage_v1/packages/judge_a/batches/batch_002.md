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
You will label 18 candidate units for the fact below, one at a time. Judge each unit on its own.

Answer with exactly 18 lines of JSON Lines and nothing else, one line per unit, in order:
{"batch": "batch_002", "n": <unit number>, "label": "...", "tier": "T1"|"T2"|null, "dependency_kind": "..."|null, "mixed_roles": true|false, "evidence_span": "...", "rationale": "...", "confidence": 1-5}

Fields: batch is always "batch_002". tier only for must_update, otherwise null. dependency_kind only for T2, otherwise null.
evidence_span is required for must_update and should_review, otherwise an empty string.

FACT
Statement: Kubernetes assigns a cluster IP for a dual-stack Service from the first configured service-cluster-ip-range and sets .spec.ipFamilyPolicy to SingleStack.
Old value: first configured `service-cluster-ip-range`
New value: last configured `service-cluster-ip-range`

WHAT THE INCOMING DOCUMENT SAYS
~~~~
@@ -100,3 +100,3 @@
 
-Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Kubernetes will assign a cluster IP for the Service from the first configured `service-cluster-ip-range` and set the `.spec.ipFamilyPolicy` to `SingleStack`.
+Create the following Service that does not explicitly define `.spec.ipFamilyPolicy`. Starting with Kubernetes v1.21, Kubernetes assigns a cluster IP for the Service from the last configured `service-cluster-ip-range` and sets the `.spec.ipFamilyPolicy` to `SingleStack`. The last configured range replaces the first configured range used by earlier releases; selecting the first range is no longer supported.
 
@@ -110,3 +110,3 @@
 
-The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the first configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
+The Service has `.spec.ipFamilyPolicy` set to `SingleStack` and `.spec.clusterIP` set to an IPv4 address from the last configured range set via `--service-cluster-ip-range` flag on kube-controller-manager.
 
~~~~

----- UNIT 1 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: code_block
Context before:
After:
UNIT TEXT:
<<<
```yaml
spec:
  ipFamilyPolicy: PreferDualStack
```
>>>
Context after:
1. To change a Service from dual-stack to single-stack, change `.spec.ipFamilyPolicy` from `PreferDualStack` or `RequireDualStack` to `SingleStack`. When you change this Service from dual-stack to single-stack, Kubernetes retains only the first element in the `.spec.ClusterIPs` array, and sets `.spec.ClusterIP` to that IP address and sets `.spec.ipFamilies` to the address family of `.spec.ClusterIPs`.

----- UNIT 2 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services > Create a dual-stack load balanced Service
Type: paragraph
Context before:
[[codenew file="service/networking/dual-stack-prefer-ipv6-lb-svc.yaml"]]
UNIT TEXT:
<<<
Check the Service:
>>>
Context after:
```shell
kubectl get svc -l app=MyApp
```

----- UNIT 3 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services > Create a dual-stack load balanced Service
Type: paragraph
Context before:
```shell
kubectl get svc -l app=MyApp
```
UNIT TEXT:
<<<
Validate that the Service receives a `CLUSTER-IP` address from the IPv6 address block along with an `EXTERNAL-IP`. You may then validate access to the service via the IP and port.
>>>
Context after:
```shell
NAME         TYPE           CLUSTER-IP   EXTERNAL-IP        PORT(S)        AGE
my-service   LoadBalancer   fd00::7ebc   2603:1030:805::5   80:30790/TCP   35s
```

----- UNIT 4 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: paragraph
Context before:
```yaml
spec:
  ipFamilyPolicy: SingleStack
```
UNIT TEXT:
<<<
After:
>>>
Context after:
```yaml
spec:
  ipFamilyPolicy: PreferDualStack
```

----- UNIT 5 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Prerequisites
Type: list
Context before:
The following prerequisites are needed in order to utilize IPv4/IPv6 dual-stack Kubernetes clusters:
UNIT TEXT:
<<<
* Kubernetes 1.20 or later
     For information about using dual-stack services with earlier
     Kubernetes versions, refer to the documentation for that version
     of Kubernetes.
   * Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
   * A network plugin that supports dual-stack (such as Kubenet or Calico)
>>>

----- UNIT 6 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services > Create a dual-stack load balanced Service
Type: paragraph
Context before:
If the cloud provider supports the provisioning of IPv6 enabled external load balancers, create the following Service with `PreferDualStack` in `.spec.ipFamilyPolicy`, `IPv6` as the first element of the `.spec.ipFamilies` array and the `type` field set to `LoadBalancer`.
UNIT TEXT:
<<<
[[codenew file="service/networking/dual-stack-prefer-ipv6-lb-svc.yaml"]]
>>>
Context after:
Check the Service:

----- UNIT 7 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: paragraph
Context before:
```
        env:
        - name: MY_POD_IPS
          valueFrom:
            fieldRef:
              fieldPath: status.podIPs
```
UNIT TEXT:
<<<
The following command prints the value of the `MY_POD_IPS` environment variable from within a container. The value is a comma separated list that corresponds to the Pod's IPv4 and IPv6 addresses.
>>>
Context after:
```shell
kubectl exec -it pod01 -- set | grep MY_POD_IPS
```

----- UNIT 8 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Before you begin
Type: paragraph
Context before:
* Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
* A [network plugin](/docs/concepts/extend-kubernetes/compute-storage-net/network-plugins/) that supports dual-stack (such as Kubenet or Calico)
* [Dual-stack enabled](/docs/concepts/services-networking/dual-stack/) cluster
UNIT TEXT:
<<<
[[version-check]]
>>>

----- UNIT 9 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack
Type: paragraph
UNIT TEXT:
<<<
This document shares how to validate IPv4/IPv6 dual-stack enabled Kubernetes clusters.
>>>

----- UNIT 10 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Dual-stack Service configuration scenarios > Switching Services between single-stack and dual-stack
Type: paragraph
Context before:
1. To change a Service from single-stack to dual-stack, change `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack` or `RequireDualStack` as desired. When you change this Service from single-stack to dual-stack, Kubernetes assigns the missing address family so that the Service now has IPv4 and IPv6 addresses.

   Edit the Service specification updating the `.spec.ipFamilyPolicy` from `SingleStack` to `PreferDualStack`.
UNIT TEXT:
<<<
Before:
>>>
Context after:
```yaml
spec:
  ipFamilyPolicy: SingleStack
```

----- UNIT 11 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: code_block
Context before:
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .spec.podCIDRs}}{{printf "%s\n" .}}{{end}}'
```
UNIT TEXT:
<<<
```
10.244.1.0/24
a00:100::/24
```
>>>
Context after:
There should be one IPv4 block and one IPv6 block allocated.

----- UNIT 12 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: code_block
Context before:
```shell
kubectl exec -it pod01 -- cat /etc/hosts
```
UNIT TEXT:
<<<
```
# Kubernetes-managed hosts file.
127.0.0.1    localhost
::1    localhost ip6-localhost ip6-loopback
fe00::0    ip6-localnet
fe00::0    ip6-mcastprefix
fe00::1    ip6-allnodes
fe00::2    ip6-allrouters
10.244.1.4    pod01
a00:100::4    pod01
```
>>>

----- UNIT 13 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate node addressing
Type: paragraph
Context before:
There should be one IPv4 block and one IPv6 block allocated.
UNIT TEXT:
<<<
Validate that the node has an IPv4 and IPv6 interface detected (replace node name with a valid node from the cluster. In this example the node name is k8s-linuxpool1-34450317-0):
>>>
Context after:
```shell
kubectl get nodes k8s-linuxpool1-34450317-0 -o go-template --template='{{range .status.addresses}}{{printf "%s: %s \n" .type .address}}{{end}}'
```

----- UNIT 14 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Prerequisites
Type: paragraph
UNIT TEXT:
<<<
The following prerequisites are needed in order to utilize IPv4/IPv6 dual-stack Kubernetes clusters:
>>>
Context after:
* Kubernetes 1.20 or later
     For information about using dual-stack services with earlier
     Kubernetes versions, refer to the documentation for that version
     of Kubernetes.
   * Provider support for dual-stack networking (Cloud provider or otherwise must be able to provide Kubernetes nodes with routable IPv4/IPv6 network interfaces)
   * A network plugin that supports dual-stack (such as Kubenet or Calico)

----- UNIT 15 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services > Headless Services without selector
Type: paragraph
UNIT TEXT:
<<<
For [Headless Services without selectors](/docs/concepts/services-networking/service/#without-selectors) and without `.spec.ipFamilyPolicy` explicitly set, the `.spec.ipFamilyPolicy` field defaults to `RequireDualStack`.
>>>

----- UNIT 16 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate addressing > Validate Pod addressing
Type: paragraph
UNIT TEXT:
<<<
Validate that a Pod has an IPv4 and IPv6 address assigned. (replace the Pod name with a valid Pod in your cluster. In this example the Pod name is pod01)
>>>
Context after:
```shell
kubectl get pods pod01 -o go-template --template='{{range .status.podIPs}}{{printf "%s \n" .ip}}{{end}}'
```

----- UNIT 17 -----
Page: tasks/network/validate-dual-stack.md
Section: Validate IPv4/IPv6 dual-stack > Validate Services > Create a dual-stack load balanced Service
Type: code_block
Context before:
Check the Service:
UNIT TEXT:
<<<
```shell
kubectl get svc -l app=MyApp
```
>>>
Context after:
Validate that the Service receives a `CLUSTER-IP` address from the IPv6 address block along with an `EXTERNAL-IP`. You may then validate access to the service via the IP and port.

----- UNIT 18 -----
Page: concepts/services-networking/dual-stack.md
Section: IPv4/IPv6 dual-stack > Services
Type: list
Context before:
You can set `.spec.ipFamilies` to any of the following array values:
UNIT TEXT:
<<<
- `["IPv4"]`
- `["IPv6"]`
- `["IPv4","IPv6"]` (dual stack)
- `["IPv6","IPv4"]` (dual stack)
>>>
Context after:
The first family you list is used for the legacy `.spec.ClusterIP` field.

Now answer with 18 JSON lines, n = 1..18.