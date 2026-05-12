<!-- Model provenance metadata requirements.md -->

# Model provenance metadata requirements v0

## 11 May 2026

# Status
This section states the maturity level of this artifact.
Normative metadata requirement draft.

# Purpose
This section defines provenance requirements to support fair interpretation across model generations and intentional use of smaller or older models.

# Required per-conversation fields
This section defines the minimum fields that every conversation record must carry:
- `provider`: Model provider identifier.
- `model_name`: Provider model family/name.
- `model_version`: Version/revision identifier when available.
- `timestamp_utc`: Generation timestamp in UTC.

# Required per-continuation fields
This section defines minimum fields for each continuation record. These fields duplicate conversation-level provenance because continuations may use different models than their parent conversation, and each node must remain independently auditable and comparable:
- `provider`
- `model_name`
- `model_version`
- `timestamp_utc`
- `parent_conversation_id`

# Display requirements
This section defines publication-facing display constraints:
- Public views must show model provenance clearly enough to prevent unfair quality comparison across model eras.
- If a version is unavailable from a provider, record explicit `unknown` rather than leaving it blank.

# Policy use
This section defines how provenance should and should not be interpreted:
- Provenance metadata is informational context for readers and evaluators.
- Metadata does not imply credibility privilege and does not directly alter rank.

# Integrity requirements
This section defines baseline integrity controls for provenance data:
- Provenance values should be immutable after publication, except for explicit correction events.
- Any correction must preserve prior values in event history for auditability.




