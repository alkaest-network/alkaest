# ADR-0011 - Layer Thesis, Product Family, and Open Home Automation Pilot

**Status:** Accepted
**Date:** 2026-12-21 (proposed and accepted)
**Decision Type:** Product Strategy
**Related:** ADR-0002 (amended by this ADR), ADR-0003, ADR-0005, ADR-0009, RFC-0003, RFC-0007, [Distributed economic infrastructure](../overview/economic-infrastructure.md), [Product ecosystem](../overview/product-ecosystem.md)

---

## Context

ADR-0002 made Alkaest Chatbot (a WhatsApp scheduling assistant) the commercial wedge for the network. The chatbot is in production and works, but WhatsApp scheduling is a crowded market with many equivalent offers; it does not differentiate Alkaest or demonstrate why open technology matters.

The project's broader aim is to give users of open-source software and open hardware the same experience paying customers get from proprietary products, and to make open technology the better choice. The argument behind it (the layer thesis) is that consolidated technologies move into lower layers where open wins, and that what open projects lack is not design but the functions of a company: financing, manufacturing, certification, installation, support, warranty, and repair. Alkaest can make those functions distributed and replicable.

The product side also needs a clear division of applications that does not multiply products before demand exists.

## Decision

1. **Layer thesis as strategy.** Alkaest positions itself as the coordination infrastructure (a "foundry") for open technology, not as a manufacturer or a single marketplace. It opens the layers that can be opened now ("the brain first, then the body").
2. **Chatbot is a service, not the wedge.** Alkaest Chatbot remains offered and maintained. It becomes one channel of Alkaest Business. ADR-0002's channel, billing, and protocol-boundary rules stay in force; only its role as the strategic wedge changes.
3. **First full-loop experiment: open home automation.** An anchor operator installs and maintains local, subscription-free smart homes (Home Assistant with open-firmware devices, air-conditioner control and maintenance plans), with an Alkaest Node in each home. Safety-critical devices (locks, alarms, gas) are out of scope for the pilot.
4. **Product family.** Alkaest (consumer), Alkaest Pro (professionals), Alkaest Business (companies and open projects), Alkaest Node (infrastructure runtime), and Opportunities as a module rather than a fifth app. Apps are doors into one network: one account per person, contexts through Membership, optional separate identities.
5. **No central backend.** Shared capabilities are node modules; launch is progressive (Business + Node + consumer "my home" first).

## Consequences

### Positive

* The first experiment demonstrates the thesis concretely and touches all three economic domains.
* The Node, already through Phase 1, gets a real deployment target.
* Fewer products at launch, with a path to separate them.

### Negative

* Hardware and on-site work add safety, certification, warranty, and liability obligations that pure software avoided.
* New work before the pilot: Home Assistant add-on for the Node, assets/access-grant module, dispatch and maintenance-plan extension to RFC-0007, on-site evidence profile.
* The chatbot's revenue role remains, but documents that call it the wedge need updating (chatbot-to-network strategy, roadmap P4, `AGENTS.md` "Current phase").

## Open questions

* Region and anchor operator for the pilot; hub hardware.
* Financing route for the anchor operator (private agreement first).
* Which module RFC comes first after RFC-0006.

## Follow-up applied with acceptance

* ADR-0002 is marked "Amended by ADR-0011".
* `AGENTS.md`, the chatbot-to-network strategy, the roadmap, current state, next tasks, and the documentation indexes were updated in the same change.
* Still to do: rewrite the [contributor page](https://alkaest-network.org/contribute/) around the thesis in plain language.
