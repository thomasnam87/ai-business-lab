# Status Workflow

Single reference for status values. The enums in `schemas/*.json` must match this file.

## Content

```
DRAFT -> IN_REVIEW -> READY_FOR_HUMAN_APPROVAL -> APPROVED -> PUBLISHED -> MEASURED -> ARCHIVED
              |
              +-> REVISE -> IN_REVIEW
              +-> BLOCKED
```

| Status | Meaning | Who moves it |
|---|---|---|
| DRAFT | Hook/script/visual plan being produced | AI |
| IN_REVIEW | Running the content_reviewer checklist | AI |
| REVISE | Reviewer returned REVISE; fixes pending | AI |
| BLOCKED | Reviewer returned BLOCK (e.g. fabricated fact, unsupported income claim, risky copying). Needs human decision | Human |
| READY_FOR_HUMAN_APPROVAL | Reviewer PASS, monetization decision made, disclosure checked | AI |
| APPROVED | Human approved for publishing | **Human only** |
| PUBLISHED | Live on platform, URL recorded | **Human only** in V1 |
| MEASURED | Enough impressions collected, analytics recorded | AI |
| ARCHIVED | No further action | Human or AI |

Reviewer result mapping: `PASS` -> READY_FOR_HUMAN_APPROVAL, `REVISE` -> REVISE, `BLOCK` -> BLOCKED.

Gate to READY_FOR_HUMAN_APPROVAL (Definition of Done, minus publish/analytics):
topic/intent, hook, script, visual plan, CTA, `monetization_decision` set to `fiverr_link` (with approved `fiverr_link_id`) or `no_monetization`, `qa_result = PASS`.

## Topics

```
CANDIDATE -> SCORED -> APPROVED_FOR_PRODUCTION -> IN_PRODUCTION -> DONE
                |
                +-> REJECTED
```

- `priority` (reject / backlog / test / priority) is derived from `total_score` per `strategy/scoring-model.md`; it is not a status.
- Score < 5 normally ends in REJECTED. Moving a topic to APPROVED_FOR_PRODUCTION is a human decision.

## Fiverr Links

No status field; use `active` + `last_checked`. A link is usable only if `active = true` and it was copied from the official Fiverr dashboard.
