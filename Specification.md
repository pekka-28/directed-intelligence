<!-- Specification.md -->

# Specification v0

## 11 May 2026

# Purpose
This specification defines the initial delivery scope for the MVP and translates requirements into implementable work packages. Normative source documents are listed in the References section.

MVP architecture premise: PR-as-submission with Git as the canonical store and no separate operational datastore.
Operating constraint: design target is <=200 submissions/day; revisit architecture above this threshold or on sustained queue-latency breach.

# Delivery objective
This section defines what the MVP must prove:
- Publish and continue discussions as a visible directed graph.
- Enforce lifecycle transitions with explicit checks through `checks-pending`.
- Preserve auditable event history and per-node model provenance.
- Enforce registered-user initiation for moderation and correction actions.
- Use a null validator for submission acceptance in MVP while keeping validation hook points explicit for future redaction support.
- Store submission content in neutral markdown format for MVP without enforcing source-style normalization.

# In-scope capabilities
This section defines the MVP feature surface in *Table Mvp-capabilities*:

*Table Mvp-capabilities*

| Capability id | Capability | Requirement trace |
|---|---|---|
| CAP-1 | Publish discussion nodes with stable identifiers and visible lifecycle state. | FR-1, AC-1 |
| CAP-2 | Publish continuation nodes linked to parent nodes. | FR-2, AC-1b |
| CAP-3 | Persist and validate lifecycle states including `checks-pending`. | FR-4, FR-5, AC-2, AC-3 |
| CAP-4 | Record immutable transition events and state snapshots. | FR-6, NFR-2, NFR-3 |
| CAP-5 | Capture per-node provenance metadata. | FR-7, AC-4 |
| CAP-6 | Enforce registered-user initiation for moderation and correction. | FR-8, NFR-6, AC-5 |
| CAP-7 | Run source-access checks and route restoration through `checks-pending`. | FR-9, AC-6, AC-6b |
| CAP-8 | Support read-only archive mode preserving resolvable identifiers. | FR-12, AC-7 |
| CAP-9 | Accept submissions through a null validator path with auditable marker output. | FR-5, AC-2 |
| CAP-10 | Persist neutral markdown content without forced style normalization. | FR-1, FR-2 |

# State-transition specification
This section defines mandatory transition behavior in *Table Mvp-transition-rules*. State-machine semantics are defined in [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md):

*Table Mvp-transition-rules*

| From state | To state | Trigger | Required check outcome |
|---|---|---|---|
| `public-active` | `source-withdrawn` | Source access lost | Source verification confirms loss. |
| `public-active` | `public-suppressed` | Suppression decision | Policy or legal rule match. |
| `source-withdrawn` | `checks-pending` | Source access restored | Restoration verification succeeds. |
| `public-suppressed` | `checks-pending` | Suppression review initiated | Review request is authorized and valid. |
| `checks-pending` | `public-active` | Re-entry evaluation | All required checks pass. |
| `checks-pending` | `source-withdrawn` | Re-entry evaluation | Any required check fails. |

# Data records
This section defines minimum record structures required for MVP implementation in *Table Mvp-records*:

*Table Mvp-records*

| Record type | Required fields |
|---|---|
| Node | `node_id`, `discussion_id`, `parent_node_id`, `created_at_utc`, `current_state` |
| Provenance | `node_id`, `provider`, `model_name`, `model_version`, `timestamp_utc` |
| Submission content | `node_id`, `content_md`, `content_format`, `source_style_policy` |
| Transition request | `request_id`, `target_node_id`, `requested_state`, `initiated_by_user_id`, `request_source`, `requested_at_utc` |
| Transition event | `event_id`, `request_id`, `target_node_id`, `from_state`, `to_state`, `decision`, `policy_reason_code`, `decided_at_utc` |
| State snapshot | `node_id`, `current_state`, `state_set_at_utc`, `last_transition_event_id` |
| Validation assessment | `node_id`, `validator_name`, `acceptance_decision`, `decision_reason` |

# Validation and acceptance tests
This section defines the minimum test set in *Table Mvp-acceptance-tests*:

*Table Mvp-acceptance-tests*

| Test id | Scenario | Expected outcome |
|---|---|---|
| T-1 | Publish discussion node. | Node is created with stable id and `public-active` state. |
| T-2 | Publish continuation node. | Node is linked to parent and visible in branch graph. |
| T-3 | Submit invalid transition. | Transition is rejected and rejection event is recorded. |
| T-4 | Restore source access after withdrawal. | Node transitions to `checks-pending` with accepted event. |
| T-5 | Fail required checks in `checks-pending`. | Node transitions to `source-withdrawn` with accepted event. |
| T-6 | Pass required checks in `checks-pending`. | Node transitions to `public-active` with accepted event. |
| T-7 | Unregistered user submits moderation request. | Request fails authorization before transition evaluation. |
| T-8 | Archive mode activation. | Nodes serve read-only while identifiers remain resolvable. |
| T-9 | Submission enters null-validator flow. | Submission accepted with validator marker `null-validator` and no content-rule rejection. |
| T-10 | Submission contains source-specific markdown styling. | Content persists as submitted in neutral markdown without forced restyling. |


# Title and tags extension
This section records a deferred validator extension:
- Future validator versions may propose title and tags when submitter-provided title or tags are missing.
- MVP null validator remains unchanged and does not perform title or tag proposal.
# Deferred validation requirement
This section records future validation scope without blocking MVP delivery:
- Future validator implementation should support PII redaction, redaction adequacy assessment, acceptance gating, and explicit public-figure exclusion from redaction.

# Implementation sequence
This section defines the immediate execution order for MVP delivery:

*Table Implementation-sequence*

| Step | Work package | Primary output | Depends on |
|---|---|---|---|
| 1 | State model and persistence | Node, state, and provenance storage with migration | None |
| 2 | Null validator hook | Validator interface with no-op acceptance and auditable marker | Step 1 |
| 3 | Transition evaluator and event logging | Deterministic transition engine with immutable event records | Steps 1-2 |
| 4 | Authorization gate | Registered-user enforcement for moderation and correction requests | Step 3 |
| 5 | Source-access check workflow | `source-withdrawn -> checks-pending -> public-active/source-withdrawn` processing | Steps 3-4 |
| 6 | Read-only archive mode | Archive-state serving with identifier resolvability preserved | Steps 1-3 |
| 7 | Acceptance test suite | T-1 through T-10 executable tests | Steps 1-6 |
# Out of scope for this delivery
This section defines what the MVP will not implement:
- Production ranking weight optimization.
- Full trust and reputation systems beyond required moderation constraints.
- Provider federation and session portability.
- Advanced product UI and social layer features.


# Design alternatives considered but not adopted
This section records alternatives evaluated and not adopted for the MVP:

*Table Design-alternatives-not-adopted*

| Alternative | Why considered | Why not adopted now | Revisit trigger |
|---|---|---|---|
| Direct ingest with separate operational datastore and periodic Git publication | Reduces PR and CI orchestration pressure and can simplify high-volume ingestion | Introduces another datastore and associated administration, backup, and operational burden, which conflicts with minimal-baggage goals | Revisit if PR workflow overhead exceeds acceptable operational effort |
| Issue or form submission with backend-driven commits | Simplifies user submission UX compared with PR creation | Reduces transparency of validation and merge flow relative to PR-native governance and review trail | Revisit if contributor onboarding friction from PRs materially suppresses participation |
| PR batching instead of PR per submission | Can reduce CI load and merge contention at scale | Adds batching latency and complexity that is unnecessary at expected MVP volume | Revisit if sustained volume or queue latency breaches operating constraints |
| Non-Git primary storage with Git as export only | Enables richer query and transactional models | Conflicts with explicit preference for Git as primary canonical layer and minimal infrastructure footprint | Revisit if required capabilities cannot be satisfied by Git-first workflow |

# Implementation kickoff
This section defines the first executable slice for implementation:
- Build repository layout and schema for submission artifacts.
- Create PR validation workflow skeleton.
- Implement a null validator with explicit interface and marker output.
- Implement transition-rule evaluator aligned to lifecycle policy, including `checks-pending -> source-withdrawn` on failed checks.
- Persist neutral markdown content and record style-policy metadata as `source-preserved` for MVP.

# Repository mapping
This section defines project-to-repository mapping:
- Development environment and staging are maintained in [directed-intelligence](https://github.com/pekka-28/directed-intelligence).
- Production corpus publication and user-facing product are maintained in [di](https://github.com/pekka-28/di).
- Production conversations are published only to `di`.
- Sample conversations are kept in development and also published to `di` for product testing.

# Production publication flow
This section defines how approved submissions move into production:
- Submitter provides conversation location with optional metadata overrides.
- Web client submits payload directly into GitHub-driven CI intake in `di`.
- CI workflow runs validator and normalization.
- Accepted submissions are committed into `corpus/` and `index.json` in `di`.
- Rejected submissions are recorded with reason in CI logs and submission artifacts.
- Sample conversations are retained in `di` for product testing.

# Hosted architecture
This section defines the direct-to-CI architecture in *Figure Direct-ci-submission-and-read-architecture*:

```mermaid
flowchart LR
  U[User Browser]

  subgraph PROD["Hosted: Production App (di)"]
    UI[Web Client<br/>Search / Conversation / Submit]
  end

  subgraph GH["Hosted: GitHub (pekka-28/di)"]
    SI[Submission intake artifact<br/>issue/dispatch/pr payload]
    CI[GitHub Actions CI validator]
    R[(di repository)]
    C[corpus artifacts]
  end

  U --> UI
  UI -->|Submit payload| SI
  SI --> CI
  CI -->|accepted| R
  R --> C
  UI -->|read-only browse| C
```

*Figure Direct-ci-submission-and-read-architecture*

# References
This section lists normative source documents:
- [Policy index.md](./Policy%20index.md)
- [System requirements.md](./System%20requirements.md)
- [Directed intelligence project charter.md](./Directed%20intelligence%20project%20charter.md)
- [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md)










