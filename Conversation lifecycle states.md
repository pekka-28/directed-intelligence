<!-- Conversation lifecycle states.md -->

# Conversation lifecycle states v0

## 11 May 2026

# Status
This section states the maturity level of this artifact.
Normative vocabulary draft.

# Purpose
This section defines the lifecycle vocabulary and transition intent for shared conversations. The state machine in *Figure Lifecycle-state-machine* illustrates the intended flow, including mandatory re-entry checks through `checks-pending`.

```mermaid
stateDiagram-v2
    [*] --> public_active
    public_active --> source_withdrawn: source access lost
    public_active --> public_suppressed: policy or legal suppression

    source_withdrawn --> checks_pending: source access restored
    public_suppressed --> checks_pending: suppression review requested

    checks_pending --> public_active: checks pass
    checks_pending --> source_withdrawn: checks fail
```

*Figure Lifecycle-state-machine*

# State set
This section defines the canonical lifecycle states in *Table Lifecycle-state-set*:

*Table Lifecycle-state-set*

| State | Description | Discovery and ranking eligibility | Continuation eligibility |
|---|---|---|---|
| `public-active` | Shared and discoverable. | Eligible for active discovery and ranking. | Eligible for continuation. |
| `public-suppressed` | Not publicly discoverable due to policy or legal suppression; identifier may remain resolvable to a suppression notice. | Excluded from active discovery and ranking. | Not eligible for continuation. |
| `source-withdrawn` | Public continuation path is inactivated because required source conversation access is no longer public. | Excluded from active discovery and continuation ranking. | Not eligible for continuation while source access is withdrawn. |
| `checks-pending` | Transitional review state that forces policy and source checks before re-entry to active visibility. | Excluded from active discovery and ranking while checks are in progress. | Not eligible for continuation while checks are in progress. |
| `archived-read-only` | Publicly readable but immutable. | Citable where available, excluded from active contribution dynamics. | Not eligible for continuation. |

# State rules
This section defines baseline admission and maintenance rules for each state:
- Only explicitly shared artifacts can enter `public-active`.
- `public-suppressed` may be entered for clear policy or legal boundary violations.
- `source-withdrawn` is triggered by loss of source conversation public accessibility.
- `checks-pending` is required when re-evaluating previously withdrawn or suppressed content for possible reactivation.
- `archived-read-only` is the preferred cancellation end-state when hosting permits.

# Transition rules
This section defines the allowed transitions shown in *Figure Lifecycle-state-machine*:
- Allow `public-active` to `source-withdrawn` on source access loss.
- Allow `public-active` to `public-suppressed` on valid suppression decision.
- Allow `source-withdrawn` to `checks-pending` when source access is restored.
- Allow `public-suppressed` to `checks-pending` when suppression review is initiated.
- Allow `checks-pending` to `public-active` only when required checks pass.
- Allow `checks-pending` to `source-withdrawn` when required checks fail.
- Transition to `archived-read-only` is governed by archive policy and is specified outside this state-machine constraint.
- Reject all transitions not explicitly allowed by policy.

# Ranking and discovery implications
This section defines how lifecycle state affects ranking and discovery behavior:
- Only `public-active` is fully eligible for active ranking and discovery.
- `source-withdrawn`, `public-suppressed`, and `checks-pending` are excluded from active continuation ranking.
- `archived-read-only` remains citable when available, but is excluded from active contribution dynamics.





