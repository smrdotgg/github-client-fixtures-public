# Test repository for a GitHub client

**Everything here is a fixture.** There is no product, supported code, real incident or release. Please don’t open issues, send patches, run workflows or use the downloads. The two accounts are staging both sides of maintainer interactions.

Use [the state inventory](STATES.md) as a client QA checklist. It includes cases beyond the examples currently present. Numbers and visible controls can differ between viewers.

| Open this tab | Look for |
| --- | --- |
| Issues | Empty and rich bodies, issue relationships, reactions, milestones, locks and close reasons |
| Pull requests | Drafts, review threads, conflicts, checks, closed and merged changes |
| Actions | Manual test runs. Red, cancelled and waiting states are intentional |
| Discussions | Questions and threaded replies |
| Releases | Placeholder text downloads, prereleases and drafts |
| Code | Branch comparisons, tags and a tiny greeting program |

No deployment contacts a server. The word “production” is a display label. Workflow runs use fixed test commands and never deploy code.

## Where to start

These links target real GitHub objects in this sandbox. Switch accounts to compare owner and contributor controls. Check states can change as jobs finish or expire.

| Issue | What to inspect |
| --- | --- |
| [1](https://github.com/smrdotgg/github-client-fixtures-public/issues/1) | No body or labels |
| [2](https://github.com/smrdotgg/github-client-fixtures-public/issues/2) | Markdown, reactions, multiple assignees, edited comment and overdue milestone |
| [3](https://github.com/smrdotgg/github-client-fixtures-public/issues/3) | Pinned parent with one of two children complete |
| [5](https://github.com/smrdotgg/github-client-fixtures-public/issues/5) | Open child blocked by #6 |
| [7](https://github.com/smrdotgg/github-client-fixtures-public/issues/7) | Closed as not planned |
| [8](https://github.com/smrdotgg/github-client-fixtures-public/issues/8) | Duplicate of #2 |
| [9](https://github.com/smrdotgg/github-client-fixtures-public/issues/9) | Reopened and renamed |
| [10](https://github.com/smrdotgg/github-client-fixtures-public/issues/10) | Locked after completion |
| [11](https://github.com/smrdotgg/github-client-fixtures-public/issues/11) | Closed by merging #13 |
| [12](https://github.com/smrdotgg/github-client-fixtures-public/issues/12) | Long title in a narrow view |

| Pull request | What to inspect |
| --- | --- |
| [13](https://github.com/smrdotgg/github-client-fixtures-public/pull/13) | Merge commit and issue closure |
| [14](https://github.com/smrdotgg/github-client-fixtures-public/pull/14) | Two commits squashed |
| [15](https://github.com/smrdotgg/github-client-fixtures-public/pull/15) | Rebase merge |
| [16](https://github.com/smrdotgg/github-client-fixtures-public/pull/16) | Closed without merging, branch removed |
| [17](https://github.com/smrdotgg/github-client-fixtures-public/pull/17) | Closed without merging, branch retained |
| [18](https://github.com/smrdotgg/github-client-fixtures-public/pull/18) | Draft |
| [19](https://github.com/smrdotgg/github-client-fixtures-public/pull/19) | Stacked on #18 |
| [20](https://github.com/smrdotgg/github-client-fixtures-public/pull/20) | Conflicting lines |
| [21](https://github.com/smrdotgg/github-client-fixtures-public/pull/21) | Changes requested, suggestion, resolved and unresolved threads |
| [22](https://github.com/smrdotgg/github-client-fixtures-public/pull/22) | Approval and successful validation |
| [23](https://github.com/smrdotgg/github-client-fixtures-public/pull/23) | Pending status and a job for an unregistered runner label |
| [24](https://github.com/smrdotgg/github-client-fixtures-public/pull/24) | Failing validation |
| [25](https://github.com/smrdotgg/github-client-fixtures-public/pull/25) | Status error without a details URL |
| [26](https://github.com/smrdotgg/github-client-fixtures-public/pull/26) | Review requested, validation absent |
| [27](https://github.com/smrdotgg/github-client-fixtures-public/pull/27) | Unsubmitted review visible only to its writer |
| [28](https://github.com/smrdotgg/github-client-fixtures-public/pull/28) | Dismissed review |
| [29](https://github.com/smrdotgg/github-client-fixtures-public/pull/29) | Mixed file types, comment-only review, passing and failing statuses |

| Discussion | What to inspect |
| --- | --- |
| [30](https://github.com/smrdotgg/github-client-fixtures-public/discussions/30) | Answered question with a reply |
| [31](https://github.com/smrdotgg/github-client-fixtures-public/discussions/31) | Unanswered question |
| [32](https://github.com/smrdotgg/github-client-fixtures-public/discussions/32) | Announcement |

The default branch requires a review, resolved conversations and `fixture/validate`. The approval-demo environment is gated.

Open [Actions](https://github.com/smrdotgg/github-client-fixtures-public/actions) to inspect the manual runs. To recreate the temporary queue, select **Client state samples**, choose the **sample/pending** branch and run the **runner** sample. No matching runner is registered. The **review** sample needs a configured approval gate.
