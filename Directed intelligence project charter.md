# Directed intelligence — project charter

**Status**: Intent-level, normative  
**Scope freeze**: Pre-specification

## Original brief
- Persist contents of large-language-model discussions with people and other models.
- Use shared-provider conversation links and continuations as foundations for directed intelligence and deeper dialectical discussion.
- Keep access open with no mandatory identification, authorisation, or payment.
- Rank conversations so lower-quality material is buried by stronger material.
- Use implicit ranking signals such as usage frequency, with explicit voting as a secondary signal.
- Operate publicly on the Internet with nominal hosting cost unless scale justifies increased operational resources.
- Keep technical architecture discussions in separate conversations.
## Purpose
- Create a public corpus of large-language-model conversations intended to move an informed outsider toward active, nuanced participation in a topic.
- Prioritise depth, non-obvious insight, and dialectical development over summary, pedagogy, or rhetorical persuasion.
- Treat conversations as reusable intellectual substrates rather than disposable interactions.

## Core objects
- Discussion  
  A persisted, shared conversation between one or more participants and one or more language models.
- Continuation  
  A platform-native extension of an existing discussion, created explicitly and shared explicitly.
- Branch  
  A visible divergence point in a discussion, representing alternative investigative paths.
- Share  
  The act that makes any discussion, continuation, or branch publicly existent.

## Visibility and existence rules
- Only explicitly shared artefacts exist in the public corpus.
- Unshared continuations are non-existent for ranking, discovery, and citation.
- Branch structure is always visible and navigable.
- Branching is a first-class selection and quality signal.

## Continuation semantics
- Continuation is owned and provided by the platform.
- Continuations are not portable across providers unless the full conversation is ingested and hosted.
- No implicit resumption of vendor sessions.
- Continuations form a directed graph, not a linear thread.

## Discovery and visibility
- Organic internal discovery and external web indexing are explicit goals.
- Discussions must be addressable by stable public identifiers.
- External linking, citation, and reuse are primary quality signals.
- The corpus is optimised for discovery by interested outsiders, not closed communities.

## Ranking intent
- Ranking is signal-based, not editorial.
- Implicit signals dominate:
  - Frequency of access.
  - Frequency of continuation and branching.
  - External citation and linking.
- Explicit voting is advisory and secondary.
- Low-quality material is buried by weight, not removed by default.

## Contribution model
- Public contribution with extremely low friction.
- No mandatory identification, authorisation, or payment.
- Contributors act as curators of value, not owners of discourse.
- High-frequency contribution is encouraged.
- Higher levels of recognition when a conversation has been fact checked and confirmed correct. No change to content, just a marker indicating validity of content.

## Identity and attribution
- Identity is optional, self-declared, and challenge-based.
- No authority, credibility, or privilege is implied by identity.
- Attribution is informational only.

## Moderation stance
- Moderation exists to preserve corpus quality and intent, not to enforce orthodoxy.
- If moderation is applied, it is primarily language-model-based.
- Human intervention is exceptional and corrective, not curatorial.
- The default response to low quality is ranking decay, not removal.
- Takedown requests mirror source-conversation access: if a submitter withdraws public access to the source conversation, continuation based on that source is not preserved as an active public path.
- Submitters who seek continuation and public standing must maintain public access to source conversations as an authenticity and reputational backstop.

## Explicit non-goals
- Social networking features.
- Monetisation or paywalls.
- Provider federation or session portability.
- Literature surveys, encyclopaedic summaries, or introductory pedagogy.
- Private conversation hosting.

## Deferred domains
- Architecture and infrastructure.
- Data schemas and storage formats.
- Search implementation details.
- Ranking algorithms and weights.
- Abuse mitigation mechanics.
- Legal structure and governance.
- Commercial decision points can be recorded and deferred in execution.

## Operating posture
- This project is speculative and carries no expectation of return.
- The initiative may be cancelled at any time.

## Invariant constraint
- Requirements discussions must not be constrained by implementation detail.
- Specification and architecture occur only in separate, explicitly scoped conversations.





