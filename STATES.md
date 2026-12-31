# GitHub client state inventory

This is a test plan, not a list of promises about the current repository. All examples are fictional. Use the live objects and the verification report to distinguish seeded states from coverage gaps. Record the viewer, repository visibility, object ID, timestamp and API response for every discrepancy.

## Repository and viewer

- Public, private, internal, empty, initialized, fork, template, archived, disabled, transferred, redirected, inaccessible and deleted. Distinguish no permission from an empty list. Private content must disappear on account switch.
- Owner, collaborator, outside contributor, organization member, team reviewer, bot and anonymous reader. Invitation pending / accepted / expired / withdrawn. Read, triage, write, maintain, admin. Check author vs viewer vs merger, self-review and who can bypass rules.
- Star, watch, participate, ignore, unsubscribe, unread / read / saved, assigned, mentioned, review requested and subscribed through a thread. Compare both inboxes. Check implicit subscriptions and paginated counts.
- Issues, wiki, discussions, projects, Actions, Pages, security features and merge methods enabled / disabled / unavailable. Topics, license present / missing, description and default branch. Pinned issues, issue forms and contribution guidance.
- Unprotected, protected, ruleset, required review, required checks missing / pending / failed / passing, stale approval, required conversations, signed commits, linear history, bypass, merge queue and auto-merge. Plan and organization restrictions matter.

## Issues and discussion

- Open with no metadata, assigned to one or several people, self-assigned, unassigned, multiple labels, custom colors, unlabeled, renamed label, milestone absent / open / overdue / closed / undated. Counts excluding pull requests.
- Open → completed, not planned, duplicate with canonical reference, reopened, title or body edited, locked with reason, unlocked, pinned, transferred, deleted and converted to discussion. Check state reason independently of state.
- Parent with mixed completed and open children, nested sub-issue, different author, progress, blocked by / blocking, dependencies removed, related via mention vs closing keyword, closed by merged PR. Issue type and project fields when available.
- No body, long title, emoji, non-Latin characters, RTL, code fences, tables, task lists, details, quotes, alerts, relative links, inline images, mentions, autolinks, reactions by different viewers, edited and minimized comments, timeline cross-references.
- Discussion question with and without accepted answer, announcement, poll, threaded reply, reaction, locked and closed discussion. Distinguish category capabilities.

## Pull requests and review

- Draft, converted to draft, marked ready, clean, behind, ahead, diverged, conflicting, unknown while computing, stacked on a non-default branch, fork with maintainer edits on / off, missing head after branch deletion. Large / empty / binary diffs.
- No review yet, reviewer requested, pending private review, comment-only, changes requested, approved, dismissed, stale after push, re-requested, multiple reviews by one author. Review decision vs latest individual review vs branch policy.
- Inline single-line, range and file comments, reply thread, unresolved, resolved, outdated after push, suggestion, applied suggestion, deleted line and renamed path. Compare old and new commit anchors.
- Required check expected but absent, pending, failing, error, success, mixed optional failures. Legacy commit statuses vs Checks API vs Actions. Verify aggregate and per-commit history after new pushes.
- Open, auto-merge enabled, queued, blocked, closed unmerged with and without head, reopened, merged via merge commit / squash / rebase, reverted. Link issue closure, compare source branch retention and merger.
- Added, removed, renamed and modified files, spaces and Unicode in paths, executable bit, binary, no newline, symlink, generated file, lockfile, submodule, empty file, long lines, whitespace-only change. Commit comment, co-authors, verified / unsigned commits, revert, force push.

## Automation, deployment and distribution

- Workflow active, manually disabled, disabled by inactivity / fork, no runs. Push, pull_request, workflow_dispatch, schedule, workflow_run, rerun failed jobs vs all jobs, attempt history and actor. Fork run awaiting approval is distinct from environment review.
- Run / job requested, queued for unavailable runner, pending concurrency, in progress, waiting for environment, cancelled, skipped, success, failure, timed out, stale, action required, neutral and startup failure where applicable. Inspect individual steps, matrix, continue-on-error, annotations, summaries, logs and artifacts. Check expired and deleted artifacts separately.
- Runner idle, busy, offline, label mismatch, no runner registered, restricted group. Distinguish these from a required status that was never posted. Avoid attaching real machines to fixtures.
- Check suite vs check run, queued / in progress / completed, external app, annotations, details URL, rerun permission. Commit status context transitions and missing URL. No real secrets or external services.
- Deployment created with no status, queued, pending, in progress, success, inactive, failure, error. Transient preview vs production. Environment required reviewer, approval, rejection, wait timer, protected ref, concurrency and bypass.
- Branch ahead, behind and diverged. Annotated and lightweight tags, tag without release, draft visible to writers, prerelease, latest release, historical release, asset with size and download count. Packages, Pages and attestations absent vs present.

## Boundaries and repeatability

- Preserve two repositories and the default account. Do not create a third fork, organizations, billing changes, malicious code, vulnerabilities, real credentials or traffic to unrelated projects. No recurring workflows. Treat destructive states and third-party reviews as separate scenarios.
- For each surface test loading, empty, pagination, truncation, partial GraphQL errors, rate limits, revoked access, offline, stale cache, duplicate delivery and concurrent edits with local mocks. Keep deliberately transient or privileged states separate from durable fixtures.
