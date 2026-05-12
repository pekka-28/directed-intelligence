<!-- Architecture state transition event model.md -->

# Architecture state transition event model v0

## 11 May 2026

# Purpose
This document defines the state transition event model for lifecycle control, auditability, and policy conformance.

# Event model overview
This section introduces the state-centric transition model used to represent lifecycle changes. The state machine in *Figure State-transition-event-machine* defines allowed transitions, while event records capture who initiated requests and why transitions were accepted or rejected.

```mermaid
stateDiagram-v2
    [*] --> public_active

    public_active --> source_withdrawn: source access lost
    public_active --> public_suppressed: policy or legal suppression

    source_withdrawn --> checks_pending: source restored
    public_suppressed --> checks_pending: suppression review initiated

    checks_pending --> public_active: checks pass
    checks_pending --> source_withdrawn: checks fail
```

*Figure State-transition-event-machine*

# Core entities
This section defines the minimum conceptual entities required by the model:
- `state_transition_request`: Proposed state change for a target node.
- `state_transition_event`: Immutable record of transition evaluation and outcome.
- `node_state_snapshot`: Current effective lifecycle state for a node.
- `policy_reason_code`: Normalized reason explaining acceptance or rejection.

# Request schema
This section defines required fields for `state_transition_request` in *Table State-transition-request-schema*:

*Table State-transition-request-schema*

| Field | Purpose |
|---|---|
| `request_id` | Unique request identifier. |
| `target_node_id` | Node whose state may change. |
| `requested_state` | Proposed destination lifecycle state. |
| `initiated_by_user_id` | Registered user initiating moderation or correction related transitions. |
| `request_source` | Source category such as `moderation`, `correction`, `source-access-check`, or `archive-operation`. |
| `requested_at_utc` | Request timestamp in UTC. |
| `request_notes` | Optional human-readable context. |

# Event schema
This section defines required fields for `state_transition_event` in *Table State-transition-event-schema*:

*Table State-transition-event-schema*

| Field | Purpose |
|---|---|
| `event_id` | Unique event identifier. |
| `request_id` | Reference to the originating request. |
| `target_node_id` | Node evaluated for transition. |
| `from_state` | Effective state at evaluation start. |
| `to_state` | Destination state if accepted; otherwise remains `from_state`. |
| `decision` | `accepted` or `rejected`. |
| `policy_reason_code` | Deterministic reason for decision. |
| `decided_at_utc` | Decision timestamp in UTC. |
| `decided_by_system` | System or model component identifier. |
| `actor_user_id` | Registered user id when user initiated. |

# Transition rules
This section defines policy-aligned transition constraints shown in *Figure State-transition-event-machine*:
- Allow `public-active` to `source-withdrawn` on verified source access loss.
- Allow `public-active` to `public-suppressed` on valid suppression decision.
- Allow `source-withdrawn` to `checks-pending` when source access is restored.
- Allow `public-suppressed` to `checks-pending` when suppression review is initiated.
- Allow `checks-pending` to `public-active` only when required checks pass.
- Allow `checks-pending` to `source-withdrawn` when required checks fail.
- Transition to `archived-read-only` is governed by archive policy and is specified outside this state-machine constraint.
- Reject all transitions not explicitly allowed by lifecycle policy.

# Actor and authorization rules
This section defines actor constraints for transition initiation:
- Require registered user initiation for moderation and correction pathway requests.
- Allow system-initiated requests for scheduled source-access checks and archive operations.
- Reject moderation or correction requests from unregistered actors.

# Idempotency and ordering
This section defines consistency safeguards for transition processing:
- Deduplicate repeated requests by `request_id`.
- Enforce monotonic event ordering per `target_node_id` by decision time.
- Preserve full rejected-event history for auditability.

# Snapshot update rules
This section defines how `node_state_snapshot` is maintained:
- Update snapshot only on accepted transitions.
- Include `current_state`, `state_set_at_utc`, and `last_transition_event_id`.
- Keep snapshot derivable from event history.

# Conformance notes
This section maps the model to approved policy artifacts:
- Lifecycle states and allowed transitions align with [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md).
- Moderation initiation constraints align with [Minimal policy specification.md](./Minimal%20policy%20specification.md).
- Audit and correction boundaries align with [Architecture domain model and glossary.md](./Architecture%20domain%20model%20and%20glossary.md).






