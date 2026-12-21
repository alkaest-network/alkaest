# ADR-0012 - Distribution Independence

**Status:** Proposed
**Date:** 2026-12-21
**Decision Type:** Product, Operations and Governance
**Related:** ADR-0005 (cross-platform app), ADR-0006 (treasury and maintainer agent), ADR-0010 (decentralized source and site hosting), ADR-0011 (product family), RFC-0014, [long-term continuity requirements](../research/long-term-continuity-requirements.md), [product ecosystem](../overview/product-ecosystem.md)

---

## Context

The Alkaest apps (Alkaest, Pro, Business, and the Node's app surfaces) are one Flutter codebase (ADR-0005). Most people install apps from Apple's App Store or Google Play. Those stores are run by single companies that can reject, delay, or remove an app, and their accounts belong to a legal entity. A decentralized network should not depend on them to exist.

Bisq is a useful reference. As of December 2026, its downloads page offers:

* desktop apps as direct downloads with PGP signatures;
* Android apps (Bisq Easy Mobile, which runs a node on the phone, and Bisq Connect, which connects to the user's own node) both as APKs from GitHub releases, with signing-certificate verification instructions, and on Google Play;
* Bisq Connect for iOS behind a TestFlight badge, with no public explanation; the iOS verification section of its release guide is empty.

Bisq's DAO pays contributors for approved work; its public pages do not say who holds or pays for the store accounts.

Store facts relevant here: the Apple Developer Program costs US$99 per year per membership, and one membership can publish many apps; the Enterprise program is for internal distribution only and does not apply. Apple requires an organization account for apps that hold crypto wallets (guideline 3.1.5), and organization accounts need a legal entity. iOS gives no background node, so phones are Light nodes reached through a relay (ADR-0005).

The app repositories are licensed AGPL-3.0. App-store terms add restrictions that the GPL family does not allow, which is unproblematic for a copyright holder distributing its own code but becomes a problem once the app contains third-party contributions.

## Decision

### 1. Principle

> **Distribution independence.** Alkaest applications must remain open source and independently distributable. Official application stores are supported distribution channels, not authoritative components of the network. The project must preserve alternative installation methods, verifiable releases, and the ability to transfer publishing responsibilities.

A store account is an administrative dependency. It never holds authority over code, identities, Spaces, or protocol state.

### 2. Channels

| Platform | Channels | Role |
|---|---|---|
| iOS | App Store; TestFlight while the store listing is not possible | Convenience for iOS users |
| Android | Signed APK on the project site and release pages; F-Droid; Google Play | Independent first, store as convenience |
| Web | Progressive web app in connect mode (ADR-0005: no embedded node on the web) | Access with nothing to install |
| Desktop | Direct downloads, signed | Independent |
| Alkaest Node | Home Assistant add-on repository, container images, signed binaries | Independent |

Every feature that does not need a native capability must work in the web app, so that losing a store never cuts users off.

### 3. Verifiable releases

* Releases are built by CI from a signed tag in the canonical Radicle repository (ADR-0010).
* Each artifact is published with checksums, the signing certificate or key fingerprint, and verification instructions.
* Android builds aim to be reproducible, checked independently by F-Droid or a second builder.
* iOS builds cannot be independently reproduced by users because Apple re-signs them. The project publishes the source tag and the CI build log for each iOS release and says plainly that iOS users trust the publisher for that channel.

### 4. No proprietary dependencies in the core apps

Core app functions must not require proprietary SDKs, so the apps stay eligible for F-Droid and usable without Google services. Push notifications use an open mechanism (for example UnifiedPush) with Apple and Google push as optional adapters. Analytics and crash reporting, if any, are opt-in and self-hostable.

### 5. Accounts and signing keys

* One organization account per store, publishing every Alkaest app.
* At least two independent administrators on each account.
* Android: one project signing key for every channel, so users can move between the APK, F-Droid, and Google Play without reinstalling. If Google Play signing is used, the project uploads its own key rather than letting the store generate one.
* Signing keys are backed up offline and their custody follows the continuity requirements (no single person can lose or seize them).

### 6. Transfer procedure

A runbook documents how to move each app to a different publishing entity (both Apple and Google support transferring apps between developer accounts), how to rotate keys, and what users must do if a transfer fails. It is rehearsed before the first public store release.

### 7. Funding

Distribution costs (store memberships, signing and build infrastructure, notarization, release work, security review of releases) are a **Network Maintenance** budget category of the treasury (ADR-0006, RFC-0014). Release and publishing work is paid like any other WorkItem. Until the treasury is live, the founder pays these costs and records them publicly so the transition to treasury funding is auditable.

## Consequences

### Positive

* No single company can cut users off from Alkaest.
* Users and auditors can check what they install, at least on Android, desktop, and web.
* Publishing can change hands without changing the app's identity.

### Negative

* More release work: four channels, signing, verification docs, transfer rehearsal.
* Avoiding proprietary push and SDKs costs some convenience and engineering time.
* A legal entity is still needed for store accounts.

### Risks

* **Android developer verification.** In 2025 Google announced that apps installed outside Google Play on certified Android devices will require a registered, verified developer, starting in 2026 with a few countries, Brazil among them. If this applies, independent APK and F-Droid distribution in the first market depend on a verified developer identity. Check the current status before the first Android release.
* **Store rejection** of features involving payments or wallets (Apple 3.1.5) may limit what the iOS app can include; the web app and Android keep those features.

## Open questions

1. **App-store exception for AGPL.** Which mechanism lets the project ship third-party contributions through stores: an additional permission under AGPL section 7 in the app repository, accepted by every contributor (recommended, keeps rights distributed), or a contributor licence agreement (concentrates rights)? Needs legal review before the first outside contribution to the app.
2. **Publishing entity.** Which legal entity holds the store accounts: the founder's company at first, a foundation, or a cooperative?
3. **F-Droid route:** the main F-Droid repository (independent builds, stricter rules) or a project-run F-Droid repository first?
