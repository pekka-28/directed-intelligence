<!-- Policy index.md -->

# Policy index v0

## 11 May 2026

# Purpose
This index defines the approved pre-architecture policy baseline for a public corpus of large-language-model conversations that prioritizes depth, branching inquiry, and reusable discourse.

# Baseline artifacts
This section lists the policy and planning documents that compose the current baseline:
- [Directed intelligence project charter.md](./Directed%20intelligence%20project%20charter.md)
- [Minimal policy specification.md](./Minimal%20policy%20specification.md)
- [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md)
- [Fact-check marker rules.md](./Fact-check%20marker%20rules.md)
- [Model provenance metadata requirements.md](./Model%20provenance%20metadata%20requirements.md)
- [Ranking integrity note.md](./Ranking%20integrity%20note.md)
- [System requirements.md](./System%20requirements.md)
- [Commercial decision log.md](./Commercial%20decision%20log.md)

# Architecture discussion scope
This section defines the required scope for architecture work:
- Produce a state-aware domain model aligned to lifecycle states and transitions.
- Define provenance capture for per-conversation and per-continuation model metadata.
- Define a moderation workflow that remains model-mediated and restricts moderation initiation to registered users.
- Define a cancellation/archive pathway compatible with permanent read-only retention when hosting permits.

# Architecture constraints
This section defines non-negotiable boundaries for architecture discussions:
- Conform to lifecycle constraints in [Conversation lifecycle states.md](./Conversation%20lifecycle%20states.md).
- Conform to provenance constraints in [Model provenance metadata requirements.md](./Model%20provenance%20metadata%20requirements.md).
- Conform to moderation constraints in [Minimal policy specification.md](./Minimal%20policy%20specification.md) and [Fact-check marker rules.md](./Fact-check%20marker%20rules.md).
- Conform to ranking boundaries in [Ranking integrity note.md](./Ranking%20integrity%20note.md).
- Keep vendor selection, deployment topology, and algorithmic weighting out of scope at this stage.

# Usage boundary
This section defines how this index should be used during planning:
- Use these artifacts as constraint inputs for architecture discussions.
- Record policy revisions explicitly rather than changing intent ad hoc.
- Keep implementation detail out of policy artifacts unless the charter is revised.




