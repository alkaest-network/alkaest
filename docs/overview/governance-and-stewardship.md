# Governance and Stewardship

**Status:** Direction adopted 2026-12-21 ([ADR-0013](../decisions/ADR-0013-licensing-contributions-and-stewardship.md)). Forming the entity, its statute, and the transfer instruments need legal validation before any responsibility moves.
**Related:** ADR-0006, ADR-0007, ADR-0010, ADR-0012, RFC-0014, [long-term continuity requirements](../research/long-term-continuity-requirements.md), [licensing policy](../../LICENSING.md)

---

## 1. Principle

Alkaest must be able to grow without turning the company that started it, any single person, or any distribution platform into the owner of the network.

The steward maintains shared infrastructure. It does not exclusively own the ability to develop, distribute, or participate in the network: the code is open, identities and Spaces belong to their holders, and anyone can run a node, fork the code, or publish a compatible client.

## 2. The steward: a non-profit association

The maintaining entity will be an **independent, non-profit civil association** (in Brazil, an *associação civil sem fins lucrativos*).

| Option | Why not (or why) |
|---|---|
| The founder's company | Fast to start, but ties the network to one person and one business. Acceptable only as a provisional steward. |
| Foundation | Strong institutional purpose, but slower and costlier to form and run. Possible later. |
| **Association** | Participatory governance and care of common resources. Chosen. Needs a well-written statute. |
| Cooperative | Built for members' economic participation; risks mixing network governance with commercial operation. Suits operators, not the steward. |

Businesses that use Alkaest (installers, workshops, the chatbot's customers) remain independent entities and may be for-profit.

### 2.1 What the statute must state

- Purpose: preserve and develop open infrastructure for distributed productive capacity.
- Technological and distribution independence (ADR-0012).
- Financial transparency: published budgets, accounts, and treasury records.
- Participatory governance: how members join, vote, and replace officers.
- Protection of the name, trademarks, domains, and institutional assets, held for the commons.
- Prohibition of private appropriation of the protocol, code, and common resources; on dissolution, assets go to another non-profit with a compatible purpose.

### 2.2 What the steward holds

| Asset | Today | Steward's role |
|---|---|---|
| Apple and Google developer accounts | Not created | Holds them; at least two independent administrators |
| App signing keys | Not created | Custody under the continuity rules; offline backups; no single holder |
| Domain `alkaest-network.org` and DNS | Founder | Holds it |
| Name and trademarks | Not registered | Registers and licenses them for compatible use |
| GitHub organization (mirror) | Founder | Holds it |
| Radicle project delegates | Not set up | Some delegates; never all of them, and never the maintainer agent (ADR-0010) |
| Treasury keys | Not created | Per ADR-0007 and RFC-0014: guardians and policy limits, not the steward alone |

## 3. Provisional steward and transfer

Until the association exists, the founder (personally or through a company) acts as **provisional steward**, with a written, public commitment to transfer accounts, domains, trademarks, keys, and other institutional assets to the association once it is formed.

Transfer plan, to be validated legally:

1. Keep an inventory of every institutional asset and who holds it (table above), updated as assets are created.
2. Create new accounts in a way that can be transferred (organization accounts, shared administration), not tied to a personal login.
3. Draft the statute and found the association.
4. Transfer assets one by one, with a public record of each transfer; rotate credentials afterwards.
5. Rehearse the app-transfer and key-rotation runbook before the first public store release (ADR-0012).

## 4. Relationship to protocol governance

The association is not the protocol's authority. Protocol rules come from the RFC and ADR process; Space rules come from each Space's signed policy; treasury spending follows RFC-0014. The association's job is to keep the shared, off-protocol pieces (accounts, domains, trademarks, release signing) running and transferable.

## 5. Open questions

1. Who are the founding members, and how do contributors, operators, and users become members?
2. Seat and jurisdiction of the association, and its tax status.
3. Whether the provisional steward is the founder personally or a company, and the form of the written transfer commitment.
4. Trademark registration: which name and marks, in which jurisdictions.
