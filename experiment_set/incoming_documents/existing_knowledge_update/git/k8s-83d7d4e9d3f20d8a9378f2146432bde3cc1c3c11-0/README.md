# Incoming document `k8s-83d7d4e9d3f20d8a9378f2146432bde3cc1c3c11-0`

**Upload as:** `existing_knowledge_update`  
**Upload onto:** the knowledge base **as of commit `4fba599e31b2`**, not the T0 folder. Build it with `uv run kmsdata materialize --sha 4fba599e31b2494cc33de45360bca817680c343b`.  
**Split:** test  
**Expected-result source:** two LLM reviewers (agreement required)

## What this document is

`document.md` is the real Kubernetes page `existing_knowledge_base/concepts/workloads/controllers/cron-jobs.md` after a documentation change made on 2023-01-05 ("CronJob topics improvement").
It is a **new version of an existing page** and replaces it.

## Expected result after upload

1. **Classification:** not labelled for Git events (additive / superseding / conflicting labels exist only for synthetic documents).
2. **Must be flagged as needing a change (1):**
   - `existing_knowledge_base/tasks/job/automated-tasks-with-cron-jobs.md`
     - section "intro"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro`)
     - section "intro", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro#p1`)
     - section "intro", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro#p2`)
     - section "intro", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro#p3`)
     - section "intro", block p4  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#_intro#p4`)
     - section "writing a cronjob spec"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec`)
     - section "writing a cronjob spec", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec#p1`)
     - section "writing a cronjob spec", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec#p2`)
     - section "writing a cronjob spec", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec#p3`)
     - section "writing a cronjob spec > schedule"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/schedule`)
     - section "writing a cronjob spec > schedule", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/schedule#p1`)
     - section "writing a cronjob spec > schedule", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/schedule#p2`)
     - section "writing a cronjob spec > schedule", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/schedule#p3`)
     - section "writing a cronjob spec > schedule", block p4  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/schedule#p4`)
     - section "writing a cronjob spec > job template"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/job-template`)
     - section "writing a cronjob spec > job template", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/job-template#p1`)
     - section "writing a cronjob spec > starting deadline"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/starting-deadline`)
     - section "writing a cronjob spec > starting deadline", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/starting-deadline#p1`)
     - section "writing a cronjob spec > starting deadline", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/starting-deadline#p2`)
     - section "writing a cronjob spec > starting deadline", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/starting-deadline#p3`)
     - section "writing a cronjob spec > concurrency policy"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/concurrency-policy`)
     - section "writing a cronjob spec > concurrency policy", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/concurrency-policy#p1`)
     - section "writing a cronjob spec > concurrency policy", block l2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/concurrency-policy#l2`)
     - section "writing a cronjob spec > concurrency policy", block p3  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/concurrency-policy#p3`)
     - section "writing a cronjob spec > suspend"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/suspend`)
     - section "writing a cronjob spec > suspend", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/suspend#p1`)
     - section "writing a cronjob spec > suspend", block p2  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/suspend#p2`)
     - section "writing a cronjob spec > jobs history limits"  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/jobs-history-limits`)
     - section "writing a cronjob spec > jobs history limits", block p1  (`content/en/docs/tasks/job/automated-tasks-with-cron-jobs.md#writing-a-cronjob-spec/jobs-history-limits#p1`)

Machine-readable version: `expected.json`.

