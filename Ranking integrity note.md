# Ranking Integrity Note v0

## Status
Normative anti-gaming guidance draft.

## 1. Purpose
Preserve signal-based ranking quality while limiting manipulation and preserving discoverability for substantive work.

## 2. Ranking Intent (Carried Forward)
- Ranking is signal-based, not editorial.
- Implicit signals dominate, with explicit voting as advisory.
- Low-quality content should generally decay in rank rather than being removed.

## 3. Threat Model (Initial)
Primary susceptible vectors:
- Synthetic traffic inflation (automated or coordinated access bursts).
- Synthetic branching/continuation inflation without substantive novelty.
- Coordinated external linking rings designed only to boost rank.
- Reputation hijacking via misleading markers or provenance ambiguity.

## 4. First-Pass Dampening Principles
- Apply temporal smoothing to traffic signals to reduce burst sensitivity.
- Discount repeated low-diversity interactions from tightly correlated sources.
- Require minimum novelty/semantic delta before continuation frequency contributes strongly.
- Treat abrupt link-source concentration as low-trust until sustained organically.
- Preserve downside protection against rank lock-in from early manipulation.

## 5. Marker and Metadata Boundaries
- Fact-check markers are informational and do not auto-promote ranking.
- Model provenance metadata is contextual and does not directly alter rank.
- Any boost tied to marker/meta features requires corroborating independent signals.

## 6. State-Aware Ranking Rules
- `public-active`: fully eligible for active ranking and discovery.
- `public-suppressed`: excluded from active ranking.
- `source-withdrawn`: excluded from active continuation ranking.
- `archived-read-only`: citable but excluded from active contribution dynamics.

## 7. Review Cadence
- Re-evaluate ranking integrity rules on a fixed cadence (for example monthly) or on incident trigger.
- Changes should be recorded as policy revisions, not ad hoc moderation impulses.

## 8. Non-Implementation Constraint
This note defines policy boundaries only. It does not prescribe algorithm, architecture, or storage implementation.




