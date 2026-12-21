# Distribution Strategy

**Status:** Operational plan for [ADR-0012](../decisions/ADR-0012-distribution-independence.md). No app is published in any store yet.
**Related:** ADR-0005, ADR-0010, ADR-0013, [governance and stewardship](../overview/governance-and-stewardship.md), [licensing policy](../../LICENSING.md)

---

## Channels and order

| Order | Channel | Apps | Signed by | Notes |
|---|---|---|---|---|
| 1 | Web app (PWA) | Alkaest, Business, Pro (connect mode) | TLS, served from the project domain | No store needed; first thing every user can reach |
| 2 | Signed APK on the project site and release pages | All Android apps | Project key | Verification instructions published with each release |
| 3 | F-Droid, official repository | All Android apps | Project key, if F-Droid can reproduce the build; otherwise F-Droid's key | Requires reproducible builds to keep one signature (see below) |
| 4 | Google Play | All Android apps | Project key uploaded to Play App Signing | Same signature as the APK, so users can switch channels |
| 5 | Apple App Store / TestFlight | iOS apps | Apple re-signs | Organization account; source tag and CI log published per release |
| — | Project-run F-Droid repository | Android apps | Project key | Only if a real need appears (for example faster updates than official F-Droid) |
| — | Desktop downloads | Business, Node tools | Project key | Signed, with checksums |
| — | Home Assistant add-on repository, container images | Alkaest Node | Project key | With the home automation pilot |

## Official F-Droid first

Official F-Droid gives public discovery and independent builds. It has its own inclusion process and rules, so acceptance is not guaranteed and must not be assumed in a release plan.

F-Droid builds apps from source. If the build is reproducible, F-Droid can ship the APK signed with the project's key; if not, it signs with its own key, and users then cannot move between F-Droid and the other channels without reinstalling. Flutter apps with Rust native libraries (`flutter_rust_bridge`) need deliberate work to build reproducibly (pinned toolchains, deterministic native builds). That work comes before the F-Droid submission.

Inclusion also requires no proprietary dependencies in the build. The core apps must not need Firebase, Google Play services, or closed SDKs (ADR-0012 §4).

A project-run F-Droid repository adds a server, metadata, keys, and availability to maintain. It is not created until there is an operational need.

## Release checklist (each version)

1. Signed tag in the canonical Radicle repository.
2. CI builds every artifact from that tag; build logs are kept.
3. Checksums and signatures published; signing certificate fingerprint unchanged (or rotation announced).
4. Verification instructions updated (APK certificate check; desktop signature check).
5. Store submissions use the same artifacts where the store allows it.
6. Release notes state any channel that lags behind.

## Accounts

Store accounts belong to the steward (provisionally the founder, then the association) and are created as organization accounts that can be transferred. Apple: one Developer Program membership (US$99 per year) publishes every app. Google Play: one organization account. Both require a legal entity identifier, which ties account creation to the provisional steward decision.

## Before the first Android release

- Confirm whether Google's developer verification for apps installed outside Google Play applies in Brazil and other launch countries, and what it requires (ADR-0012, Risks).
- Make the release build reproducible and test the F-Droid build recipe locally.
- Write and rehearse the app-transfer and key-rotation runbook.
