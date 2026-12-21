# ADR-0013 - Licensing, Contributions, and Stewardship

**Status:** Accepted
**Date:** 2026-12-21
**Decision Type:** Governance and Legal Direction
**Related:** ADR-0006, ADR-0010, ADR-0011, ADR-0012, [licensing policy](../../LICENSING.md), [governance and stewardship](../overview/governance-and-stewardship.md), [distribution strategy](../operations/distribution-strategy.md)

---

## Context

Alkaest is preparing to open all of its repositories. Before outside contributions arrive, three things must be settled: under which licences the code is offered, how contributions are accepted, and which entity holds the shared, off-protocol assets (store accounts, signing keys, domain, name). The guiding constraint: the network must be able to grow without the founding company, one person, or a distribution platform becoming its owner.

## Decision

1. **Licensing.** AGPL-3.0-or-later for apps and network services (alkaest-app, alkaest-chatbot, alkaest-ai adopted now); permissive licences (MIT or Apache-2.0) for libraries, SDKs, and specifications where adoption matters. No broad licence exception. Commercial licensing is not offered and is possible only for code whose rights holder agrees. Details in [LICENSING.md](../../LICENSING.md).
2. **Contributions.** Developer Certificate of Origin (`Signed-off-by`) on every commit; no copyright assignment and no contributor licence agreement.
3. **Steward.** An independent non-profit civil association will hold the shared assets. The founder acts as provisional steward under a written, public commitment to transfer them. Details in [governance and stewardship](../overview/governance-and-stewardship.md).
4. **Android distribution.** Official F-Droid first; a project-run F-Droid repository only when an operational need appears ([distribution strategy](../operations/distribution-strategy.md)).

## Consequences

* Contributors keep their rights; the project cannot later relicense their work commercially.
* Shipping AGPL apps with outside contributions through Apple's and Google's stores needs a mechanism, because their terms conflict with the AGPL. Until one is chosen with legal advice, outside contributions to the apps should wait (LICENSING.md open item 2).
* Official F-Droid with a single project signature requires reproducible Flutter/Rust builds.
* Founding the association and transferring assets is legal work with costs and timelines not yet known.

## Open questions

* Relicensing the `alkaest` node binary and `alkaest-brain` to AGPL while keeping `alkaest-core` permissive.
* The app-store mechanism for AGPL apps.
* Founding members, seat, and statute of the association; form of the provisional-steward commitment.
