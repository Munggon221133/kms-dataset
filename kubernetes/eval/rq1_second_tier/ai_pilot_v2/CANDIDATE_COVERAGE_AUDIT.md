# Candidate coverage audit

## Result

- All 866 V1 candidates stay. 75 units were added, so there are **941 units per primary scenario set** and 1,479 with the secondary scenarios.
- Of the 52 unjudged units, **38 are included and 14 excluded**. The other 37 additions are aliases that V1's search did not look for.
- Every decision, with its reason, is in `internal/coverage_decisions.jsonl`. No unit was left out because it looked unaffected.

## Rule

Fixed before any V2 judgment (`internal/lexicon.json`):

1. **Include** a unit if it contains the fact's identifier as a whole token, in its own spelling, or a listed alias.
2. **Exclude** it only if the text is not that identifier: part of a longer word or number, or an ordinary word in another case.
3. No cap. If the same identifier is used for another subject (another "30 seconds", another feature "since 1.18"), the unit is
   **included**. Deciding that it is about something else is the annotator's job.

## The 52 units

| Fact | Value | Units | Included | Excluded |
|---|---|---|---|---|
| `4933916b…` | Waiting | 20 | 10 | 10 |
| `bac3e92b…` | 1.18 | 31 | 28 | 3 |
| `c6dd24ec…` | fsGroup | 1 | 0 | 1 |

### Excluded

| Fact | Unit | What the match is |
|---|---|---|
| `4933916b…` | `concepts/cluster-administration/flow-control.md#observability/metrics#l3` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `concepts/cluster-administration/flow-control.md#observability/debug-endpoints#l2` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `concepts/scheduling-eviction/scheduling-framework.md#framework-workflow/extension-points/permit#l2` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `concepts/services-networking/connect-applications-service.md#accessing-the-service/environment-variables#p4` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `concepts/workloads/pods/init-containers.md#using-init-containers/examples/init-containers-in-use#c2` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `concepts/workloads/pods/init-containers.md#using-init-containers/examples/init-containers-in-use#p14` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `contribute/new-content/open-a-pr.md#changes-using-github/addressing-feedback-in-github#p4` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `contribute/review/for-approvers.md#triage-and-categorize-issues/triaging-an-issue#t4` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `reference/using-api/api-concepts.md#resource-deletion#p3` | "waiting" as an ordinary word, a metric label or part of a name |
| `4933916b…` | `setup/production-environment/tools/kubeadm/troubleshooting-kubeadm.md#kubeadm-blocks-waiting-for-control-plane-during-installation#c2` | "waiting" as an ordinary word, a metric label or part of a name |
| `bac3e92b…` | `setup/release/notes.md#v1200/changes-by-kind/bug-or-regression#l1` | a patch release such as 1.18.5 or v1.18.2 |
| `bac3e92b…` | `setup/release/notes.md#v1200-alpha1/changes-by-kind/bug-or-regression#l1` | a patch release such as 1.18.5 or v1.18.2 |
| `bac3e92b…` | `tutorials/clusters/seccomp.md#create-a-local-kubernetes-cluster-with-kind#c8` | a patch release such as 1.18.5 or v1.18.2 |
| `c6dd24ec…` | `tasks/configure-pod-container/security-context.md#configure-volume-permission-and-ownership-change-policy-for-pods#p7` | part of the feature gate name `ConfigurableFSGroupPolicy` |

## Aliases added

| Fact | Units | Alias |
|---|---|---|
| `a13307b7…` | 20 | `v1.15`, `1.15` without the plus sign |
| `86a681c8…` | 12 | `30s`, `terminationGracePeriodSeconds: 30` |
| `0aecc59d…` | 4 | "first range" |
| `59b9f156…` | 1 | `runtime-config` without the dashes |

Many of these are probably unrelated, for example `30s` in the age column of a pod list. They cost little and keep the rule free of judgment.

## Limits

- The rule finds text that repeats the value. T2_implicit units can only come from the other pools, so their coverage is still unknown.
- No DEPENDS candidates exist yet; see `V2_READINESS_REPORT.md`.
- A lexical match does not show that BM25 ranks the unit in its top 15.
