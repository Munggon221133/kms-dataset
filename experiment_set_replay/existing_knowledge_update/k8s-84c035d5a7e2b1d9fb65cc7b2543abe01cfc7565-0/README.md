# Incoming document `k8s-84c035d5a7e2b1d9fb65cc7b2543abe01cfc7565-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `325c4fa6e5ef`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 325c4fa6e5efc31885c61dfea0820990c7ff58ce`.  
**Split:** test  
**Expected-result source:** silver (co-edited in the same commit; not reviewed)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/tasks/debug/debug-cluster/_index.md` (not in the T0 knowledge base; exists at this event's base commit) after a documentation change made on 2022-06-26 ("Batch fixes for links (1)").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (7):**
   - `existing_knowledge_base/setup/_index.md`
     - section "whats next"  (`content/en/docs/setup/_index.md#whats-next`)
     - section "whats next", block l3  (`content/en/docs/setup/_index.md#whats-next#l3`)
   - `existing_knowledge_base/tasks/administer-cluster/migrating-from-dockershim/_index.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "intro"  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/_index.md#_intro`)
     - section "intro", block l6  (`content/en/docs/tasks/administer-cluster/migrating-from-dockershim/_index.md#_intro#l6`)
   - `existing_knowledge_base/tasks/configure-pod-container/migrate-from-psp.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "5 disable podsecuritypolicy"  (`content/en/docs/tasks/configure-pod-container/migrate-from-psp.md#5-disable-podsecuritypolicy`)
     - section "5 disable podsecuritypolicy", block p2  (`content/en/docs/tasks/configure-pod-container/migrate-from-psp.md#5-disable-podsecuritypolicy#p2`)
   - `existing_knowledge_base/tasks/debug/debug-cluster/windows.md` (not in the T0 knowledge base; exists at this event's base commit)
     - section "node level troubleshooting"  (`content/en/docs/tasks/debug/debug-cluster/windows.md#node-level-troubleshooting`)
     - section "node level troubleshooting", block l2  (`content/en/docs/tasks/debug/debug-cluster/windows.md#node-level-troubleshooting#l2`)
     - section "network troubleshooting"  (`content/en/docs/tasks/debug/debug-cluster/windows.md#network-troubleshooting`)
     - section "network troubleshooting", block l1  (`content/en/docs/tasks/debug/debug-cluster/windows.md#network-troubleshooting#l1`)
   - `existing_knowledge_base/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md`
     - section "delete a customresourcedefinition"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#delete-a-customresourcedefinition`)
     - section "delete a customresourcedefinition", block c3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#delete-a-customresourcedefinition#c3`)
     - section "specifying a structural schema"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema`)
     - section "specifying a structural schema", block l4  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema#l4`)
     - section "specifying a structural schema > field pruning"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning`)
     - section "specifying a structural schema > field pruning", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning#p1`)
     - section "specifying a structural schema > field pruning", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning#p2`)
     - section "specifying a structural schema > field pruning > controlling pruning"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning/controlling-pruning`)
     - section "specifying a structural schema > field pruning > controlling pruning", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/field-pruning/controlling-pruning#p1`)
     - section "specifying a structural schema > intorstring"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/intorstring`)
     - section "specifying a structural schema > intorstring", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/intorstring#p3`)
     - section "specifying a structural schema > rawextension"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/rawextension`)
     - section "specifying a structural schema > rawextension", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/rawextension#p2`)
     - section "specifying a structural schema > rawextension", block p6  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#specifying-a-structural-schema/rawextension#p6`)
     - section "validation rules"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules`)
     - section "validation rules", block l18  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules#l18`)
     - section "validation rules", block p37  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules#p37`)
     - section "validation rules > validation functions"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/validation-functions`)
     - section "validation rules > validation functions", block l2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/validation-functions#l2`)
     - section "validation rules > transition rules"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/transition-rules`)
     - section "validation rules > transition rules", block p6  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/transition-rules#p6`)
     - section "validation rules > resource use by validation functions"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/resource-use-by-validation-functions`)
     - section "validation rules > resource use by validation functions", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/resource-use-by-validation-functions#p2`)
     - section "validation rules > resource use by validation functions", block p3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/resource-use-by-validation-functions#p3`)
     - section "validation rules > resource use by validation functions", block c6  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/resource-use-by-validation-functions#c6`)
     - section "validation rules > resource use by validation functions", block p12  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/resource-use-by-validation-functions#p12`)
     - section "validation rules > defaulting"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting`)
     - section "validation rules > defaulting", block p10  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting#p10`)
     - section "validation rules > defaulting", block p12  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting#p12`)
     - section "validation rules > defaulting > defaulting and nullable"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting/defaulting-and-nullable`)
     - section "validation rules > defaulting > defaulting and nullable", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting/defaulting-and-nullable#p1`)
     - section "validation rules > defaulting > defaulting and nullable", block p8  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/defaulting/defaulting-and-nullable#p8`)
     - section "validation rules > publish validation schema in openapi v2"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/publish-validation-schema-in-openapi-v2`)
     - section "validation rules > publish validation schema in openapi v2", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/publish-validation-schema-in-openapi-v2#p1`)
     - section "validation rules > publish validation schema in openapi v2", block p2  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/publish-validation-schema-in-openapi-v2#p2`)
     - section "validation rules > publish validation schema in openapi v2", block l5  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/publish-validation-schema-in-openapi-v2#l5`)
     - section "validation rules > additional printer columns > type"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/additional-printer-columns/type`)
     - section "validation rules > additional printer columns > type", block p1  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/additional-printer-columns/type#p1`)
     - section "validation rules > subresources > scale subresource"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/subresources/scale-subresource`)
     - section "validation rules > subresources > scale subresource", block l3  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules/subresources/scale-subresource#l3`)
     - section "validation rules"  (`content/en/docs/tasks/extend-kubernetes/custom-resources/custom-resource-definitions.md#validation-rules`)
   - `existing_knowledge_base/tasks/job/automated-tasks-with-cron-jobs.md`
     - section "intro"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro`)
     - section "intro", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro#p2`)
     - section "creating a cron job"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#creating-a-cron-job`)
     - section "creating a cron job", block p19  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#creating-a-cron-job#p19`)
     - section "deleting a cron job"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#deleting-a-cron-job`)
     - section "deleting a cron job", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#deleting-a-cron-job#p3`)
     - section "writing a cron job spec > schedule"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/schedule`)
     - section "writing a cron job spec > schedule", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/schedule#p1`)
     - section "writing a cron job spec > schedule", block p4  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/schedule#p4`)
     - section "writing a cron job spec > job template"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/job-template`)
     - section "writing a cron job spec > job template", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/job-template#p1`)
     - section "writing a cron job spec > concurrency policy"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/concurrency-policy`)
     - section "writing a cron job spec > concurrency policy", block l2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/concurrency-policy#l2`)
     - section "writing a cron job spec > suspend"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/suspend`)
     - section "writing a cron job spec > suspend", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/suspend#p2`)
     - section "writing a cron job spec > jobs history limits"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/jobs-history-limits`)
     - section "writing a cron job spec > jobs history limits", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cron-job-spec/jobs-history-limits#p1`)
   - `existing_knowledge_base/tasks/tls/manual-rotation-of-ca-certificates.md`
     - section "rotate the ca certificates manually"  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually`)
     - section "rotate the ca certificates manually", block l4  (`content/en/docs/tasks/tls/manual-rotation-of-ca-certificates.md#rotate-the-ca-certificates-manually#l4`)

> **Caution:** this expectation is unreviewed. In reviewed samples only about 30–50% of co-edited pages really needed the change, so treat these as a noisy upper bound.

Machine-readable version: `expected.json`.

