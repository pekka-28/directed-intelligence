<!-- System requirements.md -->

# System requirements v0
## 11 May 2026

# Purpose
This document defines system requirements for an MVP aligned to the charter and policy baseline. The project is a public corpus of large-language-model conversations designed to help informed outsiders move toward active, nuanced participation in a topic, with emphasis on depth, branching inquiry, and reusable discourse.

# Scope
This section defines what this requirements set covers:
- Public shared discussions and continuations as a directed graph.
- Lifecycle state handling for discoverability and continuation eligibility.
- Model-mediated moderation with registered-user initiation boundaries.
- Per-node model provenance capture for fair interpretation.

# Functional requirements
This section defines the core behaviors the MVP must provide:
- FR-1: The system must allow creation of a public discussion node with a stable public identifier.
- FR-2: The system must allow explicit creation of continuation nodes linked to a parent node.
- FR-3: The system must represent discussion structure as a directed graph and preserve branch visibility.
- FR-4: The system must persist lifecycle state per node using the states `public-active`, `public-suppressed`, `source-withdrawn`, `checks-pending`, and `archived-read-only`.
- FR-5: The system must enforce allowed lifecycle transitions exactly as defined in policy.
- FR-6: The system must record every transition decision as an immutable event with reason code and timestamp.
- FR-7: The system must capture provenance per node: `provider`, `model_name`, `model_version` (or `unknown`), and `timestamp_utc`.
- FR-8: The system must support moderation/correction transition requests only from registered users.
- FR-9: The system must support system-initiated source-access-check transitions.
- FR-10: The system must make only `public-active` nodes eligible for active discovery/ranking.
- FR-11: The system must mark fact-check outcomes as informational and non-authoritative.

- FR-13: The system must publish non-sample conversations to the production di repository through a staged PR flow.
- FR-14: The system must include sample conversations in `di` publication for product testing.

# Non-functional requirements
This section defines quality constraints for the MVP:
- NFR-1: All policy and event timestamps must be stored in UTC.
- NFR-2: Event history must be append-only and auditable.
- NFR-3: State snapshots must be derivable from event history.
- NFR-4: Document and metadata text handling must be UTF-8.
- NFR-5: The system must provide deterministic transition outcomes for identical inputs.
- NFR-6: Authorization and authentication checks must be enforced for all protected operations before business-rule evaluation.

# Policy traceability
This section maps requirements to policy artifacts:
- FR-4, FR-5, FR-10 map to [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md).
- FR-6, NFR-2, NFR-3 map to [Architecture state transition event model.md](./Architecture%20state%20transition%20event%20model.md).
- FR-7 maps to [Model provenance metadata requirements.md](./Model%20provenance%20metadata%20requirements.md).
- FR-8, FR-9 map to [Minimal policy specification.md](./Minimal%20policy%20specification.md).
- NFR-6 maps to [Minimal policy specification.md](./Minimal%20policy%20specification.md) and [Architecture state transition event model.md](./Architecture%20state%20transition%20event%20model.md).

- FR-13, FR-14 map to [Specification.md](./Specification.md).
- FR-10 maps to [Ranking integrity note.md](./Ranking%20integrity%20note.md).

# MVP acceptance criteria
This section defines minimum pass/fail criteria for MVP readiness:
- AC-1: A user can publish a discussion node with a stable public identifier and visible lifecycle state.
- AC-1b: A user can publish a continuation node linked to an existing parent node.
- AC-2: Invalid lifecycle transitions are rejected with a recorded reason code.
- AC-3: Accepted lifecycle transitions update node state and append an immutable event.
- AC-4: Every published node exposes provenance fields including explicit `unknown` when version is absent.
- AC-5: The system accepts moderation/correction requests only when initiated by a registered user and returns an authorization failure for unregistered requests.
- AC-6: Source-access restoration drives transition from source-withdrawn to checks-pending through a recorded event.
- AC-6b: Check failure from checks-pending returns the node to source-withdrawn through a recorded event.

- AC-8: A non-sample conversation can be staged and prepared for PR publication to di.
- AC-9: A sample conversation is staged into `di` and remains available for product tests.









