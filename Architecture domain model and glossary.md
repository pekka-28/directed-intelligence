<!-- Architecture domain model and glossary.md -->

# Architecture domain model and glossary v0

## 11 May 2026

# Purpose
This document provides the first architecture artifact requested by the brief: a conceptual domain model and glossary aligned to the policy baseline.

# Domain model overview
This section introduces the core conceptual entities and relationships. The model in *Figure Domain-model-core* emphasizes lifecycle state, provenance per node, and moderation/correction event boundaries.

```mermaid
erDiagram
    DISCUSSION ||--o{ NODE : contains
    NODE ||--o{ NODE : continues_to
    NODE ||--|| LIFECYCLE_STATE : has
    NODE ||--|| PROVENANCE : generated_by
    NODE ||--o{ MODERATION_EVENT : receives
    NODE ||--o{ CORRECTION_EVENT : receives
    NODE ||--o{ FACTCHECK_MARKER : may_have
    USER ||--o{ MODERATION_EVENT : initiates
    USER ||--o{ CORRECTION_EVENT : initiates

    DISCUSSION {
      string discussion_id
      datetime created_at_utc
      string title
    }

    NODE {
      string node_id
      string discussion_id
      string parent_node_id
      string node_type
      datetime created_at_utc
      string source_access_status
    }

    LIFECYCLE_STATE {
      string state_name
      datetime state_set_at_utc
      string reason_code
    }

    PROVENANCE {
      string provider
      string model_name
      string model_version
      datetime timestamp_utc
    }

    MODERATION_EVENT {
      string moderation_event_id
      string initiated_by_user_id
      datetime initiated_at_utc
      string action_type
      string outcome_state
    }

    CORRECTION_EVENT {
      string correction_event_id
      string initiated_by_user_id
      datetime initiated_at_utc
      string correction_reason
      string resolution
    }

    FACTCHECK_MARKER {
      string marker_id
      datetime issued_at_utc
      string rationale
      string marker_state
    }

    USER {
      string user_id
      boolean is_registered
    }
```

*Figure Domain-model-core*

# Relationship notes
This section clarifies architectural intent captured by *Figure Domain-model-core*:
- `NODE` is the shared abstraction for root conversations and continuations.
- `NODE` to `NODE` links define continuation graph structure.
- `PROVENANCE` is attached per node to capture model switches at continuation boundaries.
- `MODERATION_EVENT` and `CORRECTION_EVENT` are explicit event records, initiated only by registered users.
- `FACTCHECK_MARKER` is informational and separately stateful to allow issuance and revocation.

# Glossary
This section defines terms used in the model:
- `Discussion`: A persisted, shared conversation container.
- `Node`: A graph element representing either the root shared conversation or a continuation.
- `Continuation edge`: A directed relationship from a node to its child continuation node.
- `Lifecycle state`: The current policy state controlling discoverability and continuation behavior.
- `Provenance`: Model identity metadata recorded per node.
- `Moderation event`: A registered-user-initiated moderation action and its policy outcome.
- `Correction event`: A registered-user-initiated challenge to suspected policy misapplication.
- `Fact-check marker`: A model-mediated informational marker with issuance/revocation lifecycle.

# Conformance notes
This section maps the artifact to policy constraints:
- Lifecycle elements align to the lifecycle states policy.
- Provenance elements align to per-conversation and per-continuation metadata requirements.
- Event boundaries align to model-mediated moderation and registered-user initiation constraints.





