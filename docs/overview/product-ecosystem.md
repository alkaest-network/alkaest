# Product Ecosystem

**Status:** Product vision (overview). Not normative. The separation of products described here is a target; launch is progressive and starts with fewer products. The decisions are recorded in [ADR-0011](../decisions/ADR-0011-layer-thesis-product-family-and-home-automation-pilot.md).
**Date:** 2026-12-21
**Related:** [Distributed economic infrastructure](economic-infrastructure.md), ADR-0003, ADR-0005, ADR-0006, RFC-0003, RFC-0007, RFC-0009, [Alkaest Search](alkaest-search.md)

---

## 1. Principle: Alkaest is the network; apps are doors into it

Alkaest is the brand, the protocol, and the network. Each application is an entrance for a different kind of participant. A person can start as a customer, become a professional, open a company, invest in an operation, and connect their own home without leaving the ecosystem or creating a new account.

Three rules follow:

1. **Divide by experience and responsibility, not by domain.** A technician needs one app for the working day, whether the job came from an employer, a direct customer, or a home's maintenance alert.
2. **Separate the protocol from the commercial interfaces.** Interfaces can change, be replaced, or be built by third parties. Data and operations stay interoperable because they live in Spaces, not in an app.
3. **Do not launch more products than demand justifies.** The architecture allows separation from day one; the launch starts with fewer products and separates them when workflows justify it.

## 2. Apps are not identities

A person may be, at once, a customer of a workshop, an independent technician, a partner in a company, an investor in an operation, a homeowner, and a member of an open project. They should not need six accounts.

- **One wallet, many contexts.** The person's keys live in one place (the device's secure storage, backed up by the person). Permissions change with context through Membership and Space policy.
- **Organizations are participants too.** A company or an open project has its own Space, members, assets, policies, and history.
- **Linking is the person's choice.** One wallet may hold more than one Identity, so that contexts the person wants kept apart (for example their investments and their customer history, or two professional domains) are not linkable by default. This keeps the whitepaper's "multiple identities per node" and RFC-0006's domain separation. The app shows them as one account; the network sees only what the person chooses to link.

This is what prevents the network from turning into several isolated marketplaces.

## 3. The product family

| Product | Positioning | For |
|---|---|---|
| **Alkaest** | Consumer application: discover and use the network | Anyone |
| **Alkaest Pro** | Professional application: work and income | People who work |
| **Alkaest Business** | Business application: management and operations | Companies and open projects |
| **Alkaest Node** | Infrastructure runtime: autonomy and asset integration | Homes, workshops, servers |
| **Alkaest Opportunities** | Platform module: economic intelligence and financing | Everyone, per role |

### 3.1 Alkaest: for anyone

The entrance with the highest adoption priority. The user does not need to understand the protocol, only to find what they need.

| Function | Notes |
|---|---|
| Find professionals and companies | Search over signed listings; reproducible ranking, no paid placement |
| Request and book services | Booking goes to the provider's node (RFC-0007) |
| Register an unmet need | Creates a level-2 demand signal; the person can be notified when a supplier appears |
| Follow bookings and jobs | Status, technician arrival window, evidence of work done |
| My home | Control and status of their own home through their Alkaest Node; maintenance history; who has access and until when |
| Rent homes, vehicles, equipment | Long term, after the assets module |
| Contracts and payments | Agreements the person signed, receipts |
| Optional feedback | Separate from completion evidence; never mature reputation before RFC-0006 |
| Opportunities | View and register needs; investment features only where legally available |

Example: someone searches for air-conditioner maintenance on a Saturday, finds no one, registers the need, and is notified when a technician starts offering Saturday visits in that area.

**Channels:** the app, and WhatsApp through a provider's assistant (Alkaest Chatbot) for customers who do not install anything.

### 3.2 Alkaest Pro: for people who work

| Function | Notes |
|---|---|
| Professional profile and specialties | Per Identity; domains kept separate |
| Availability and service area | RFC-0007 |
| Receive requests, send proposals | Including cross-Space requests from companies |
| Accept WorkItems | Service jobs and open production work (code, firmware, designs) use the same WorkItem flow (RFC-0003) |
| Execution and evidence | Checklists from the blueprint, photos, readings, signatures, with provenance labels ([mobile evidence research](../research/mobile-work-evidence-and-location-assurance.md)) |
| History | Own work record, exportable |
| Payments and earnings | Settlement per RFC-0008 |
| Professional reputation | Displayed only after RFC-0006 passes its launch gate |

A professional can work alone or belong to several organizations under the roles each one grants. Leaving a company revokes the role in the company's Space, not the person's Identity or evidence.

**Open production fits here.** A firmware developer fixing a bug found by installers and an AC technician cleaning a unit both accept a WorkItem, deliver, attach evidence, and get paid. Pro is where contributors to open projects work.

### 3.3 Alkaest Business: for companies

An important product for initial acquisition: the management and integration system of an operation.

| Function | Notes |
|---|---|
| Organization setup | Space, policy, roles |
| Staff and teams | Membership, device pairing and revocation |
| Job distribution | Dispatch by skill, location window, travel time (RFC-0007 amendment) |
| Vehicles and equipment | Company assets; maintenance and assignment |
| Agenda and availability | RFC-0007 |
| Customer intake | App, search, WhatsApp assistant (Alkaest Chatbot as a channel), partners |
| Outsourcing and external professionals | Cross-Space requests with scope and price fixed before work |
| Quotes and payments | Agreements and settlement |
| Maintenance plans | Recurring service contracts triggered by usage reported by customers' nodes |
| Operational and financial reports | Descriptive first |
| Integrations with existing systems | Read-only connectors first (e.g. Dolibarr) |

**A company does not have to abandon its current system.** It can start with request intake and outsourcing only.

**Open projects are organizations too.** A project's maintainers use Business to publish their needs board, budgets, and policy (RFC-0003 §14), with `alkaest-brain` drafting priced WorkItems. Contributors take them in Pro; funders back them through Opportunities.

Example in the pilot: a home automation installer manages four installers, one electrician, two vans, and a portfolio of maintenance plans, and contracts an independent AC technician through the network when demand peaks in summer.

### 3.4 Alkaest Node: for assets and infrastructure

Different from the others: not a management app but an infrastructure component that runs on a mini PC, server, desktop, or embedded hardware.

| Function | Notes |
|---|---|
| Node identity and registration | RFC-0004 keys; paired to its owner's wallet |
| Home Assistant integration | Runs alongside it; reads entities, proposes and runs automations under policy |
| MQTT and local devices | ESPHome, Zigbee, Matter via Home Assistant or directly |
| Access control | Time-boxed, revocable grants |
| Authorized telemetry | Only what the owner's policy allows leaves, summarized |
| Vehicle integration | Long term |
| Local policy execution | No network instruction overrides local policy; fails closed |
| Event synchronization | p2p sync and relay (RFC-0002 §6.6.1, already implemented in Phase 1) |
| Offline operation | The home or workshop keeps working when the internet or the Alkaest network is down |

A home can have its own node; a workshop can have one for its equipment and machines. A business's always-on node (for the WhatsApp assistant and bookings at night) is also an Alkaest Node, never a phone (ADR-0005). It is the same software as `alkaest-node`, packaged for each place: Home Assistant add-on, Linux service, container, or embedded inside the apps as a Light node.

## 4. Shared architecture

```text
┌──────────────────────────────── APPLICATIONS ────────────────────────────────┐
│     Alkaest      │   Alkaest Pro   │  Alkaest Business  │   (third parties)   │
└────────┬─────────┴────────┬────────┴─────────┬──────────┴──────────┬──────────┘
         │      signed Local API (RFC-0009): same API everywhere      │
┌────────┴──────────────────┴──────────────────┴─────────────────────┴──────────┐
│ ALKAEST NODE   runs embedded (phone/desktop), self-hosted (home, workshop),   │
│                or hosted (operator infrastructure); same software             │
│  modules: identity · organizations (space_policy) · work_item · schedule ·    │
│           dispatch · assets · access grants · demand · blueprint ·            │
│           agreements · payments · evidence · reputation (gated)               │
├────────────────────────────────────────────────────────────────────────────────┤
│ PROTOCOL       signed events · cryptographic identities · sync · policies ·   │
│                evidence (alkaest-core, RFC-0001–0005)                         │
├────────────────────────────────────────────────────────────────────────────────┤
│ INTEGRATIONS   Home Assistant · MQTT · Radicle/Git · WhatsApp · calendars ·    │
│                Bitcoin · accounting APIs · hardware                           │
└────────────────────────────────────────────────────────────────────────────────┘
```

**There is no central backend.** What a conventional product would put in "platform services" (identity, organizations, WorkItems, assets, demand, agreements, payments, reputation) are protocol **modules executed by every node**. A hosted node run by an operator is a convenience, not the source of truth: the same modules run on a homeowner's mini PC and produce the same state from the same log (Phase 0 exit criterion).

This also answers the microservices question: not one service per app. The node is a modular monolith with well-separated modules; gateways (WhatsApp, Home Assistant) and indexers (search, demand) run beside it and are extracted only when measured load or isolation requires it (ADR-0009).

## 5. Opportunities: a module, not a fifth app

Opportunities starts as a module inside the existing apps, with a different view per role:

| Role | What they do in Opportunities | App |
|---|---|---|
| User | Register needs | Alkaest |
| Professional | See demand in their region | Pro |
| Company | Identify expansion opportunities; adopt a blueprint | Business |
| Investor | Analyze and finance operations | Alkaest (gated) or web |
| Community | Fund projects and improvements | Alkaest, Business |

It can become its own application when economic activity justifies it.

**Regulatory boundary.** Investment and lending are regulated activities. Until a legal route exists in a jurisdiction, investor functions are disabled in that jurisdiction and in mobile store builds; private agreements between known parties can still be recorded from the web or desktop. Grants and funding of open WorkItems are not investments and are available earlier. No view ever presents a simulation as a promised return.

## 6. Who uses what

| | Alkaest | Pro | Business | Node | Opportunities |
|---|---|---|---|---|---|
| **Open Production** | fund projects | contribute (WorkItems) | run a project Space | — | grants, funding |
| **Autonomous Assets** | my home, rentals | asset jobs | company assets | ● runs the asset | equipment as a service |
| **Service Economy** | ● request, book | ● work | ● operate | maintenance signals | expansion |

## 7. Progressive launch

The order follows the home automation pilot (see [economic infrastructure §12](economic-infrastructure.md#12-initial-experiment-open-home-automation)), which needs the Node earlier than a pure service marketplace would.

| Phase | Products | Goal | Gate to enter |
|---|---|---|---|
| **1** | **Business** + **Node** (home) + **Alkaest** with "my home" and bookings; Pro as a professional profile inside the work-side app | Acquire the anchor operator and its first homes | Service-domain backend gate; Node as Home Assistant companion |
| **2** | **Pro** as its own experience | Attract independent professionals; cross-Space outsourcing | Dispatch and maintenance-plan extension; evidence profile |
| **3** | **Alkaest** search and unmet needs, region by region | Open discovery to everyone | Search launch gate; demand privacy threshold |
| **4** | **Opportunities** | Finance and replicate operations | Blueprint module; legal route for agreements |
| **5** | Open ecosystem | Third-party interfaces on the same Local API | RFC-0009 stable |

Reputation display stays behind RFC-0006 in every phase.

**Distribution.** App stores are convenience channels, never the only way to install Alkaest: every app also ships as a signed, verifiable download (APK, F-Droid, desktop) or works as a web app, and publishing can be transferred ([ADR-0012](../decisions/ADR-0012-distribution-independence.md), Proposed).

**Code and binaries.** All apps share one Flutter codebase with `alkaest-core` through `flutter_rust_bridge` (ADR-0005). In phase 1, Alkaest and Business share most code; Pro starts as a profile and becomes its own binary when its workflows justify it. Suggested layout in `alkaest-app` (not a decision): `lib/node/` (shared client, exists), `lib/apps/{consumer,pro,business}/`, build flavors per binary. The Node is packaged from `alkaest-node`, with a Home Assistant add-on as the first new package.

## 8. One job across the products (pilot)

```mermaid
sequenceDiagram
    autonumber
    participant N as Home node (Alkaest Node + Home Assistant)
    participant C as Homeowner (Alkaest app)
    participant B as Installer company (Business)
    participant P as Technician (Pro)
    participant S as Independent AC technician (Pro)

    N->>C: AC efficiency dropped; filter due (summary only)
    C->>B: Accept maintenance visit under the plan
    B->>P: Dispatch offer (window, skills)
    P-->>B: Fully booked this week
    B->>S: Cross-Space request: cleaning, price fixed
    S->>B: Accept
    N->>S: Time-boxed grant: unit history only
    S->>N: Visit; readings before/after; evidence
    B->>C: Report and receipt; optional feedback
    S-->>B: Recurring drain fault on this model
    B->>B: Opens a WorkItem on the open firmware/config project
```

Every step is a signed event in the Space of the party that performed it. The household's data never leaves the node beyond what the job needs.

## 9. Repositories

| Product or component | Repository | State |
|---|---|---|
| Protocol, modules, node | `alkaest-node` (`alkaest-core`, `alkaest` binary) | Phase 1 complete (p2p, relay) |
| Alkaest, Pro, Business | `alkaest-app` (Flutter) | Connect mode: pairing, live state, WorkItem actions |
| WhatsApp channel | `alkaest-chatbot` | In production; shadow mode into a node |
| Planning agent | `alkaest-brain` | Phase A: plans and prices, moves no money |
| Specifications | `alkaest` (this repository) | — |
| Home Assistant add-on for the Node | to create | Needed for phase 1 |
| Indexers (search, demand) | to create | Phase 3 |

## 10. What was adopted from the product-family proposal

The four-product family, the "Alkaest is the network, apps are doors" principle, apps-are-not-identities, Opportunities as a module, "a company does not have to abandon its system", separating protocol from interfaces, and progressive launch all come from a product proposal reviewed on 2026-12-21. Adjustments made here:

- **No central platform backend:** shared services are node modules, not a server Alkaest runs.
- **One account, optionally several identities:** to avoid linking contexts the person wants apart.
- **Node moves to phase 1:** the home automation pilot needs it.
- **Open production placed explicitly:** projects in Business, contributors in Pro, funders in Opportunities.
- **Investor features gated by jurisdiction and kept out of store builds** until a legal route exists.
- **Reputation and ratings** shown only after RFC-0006.

## 11. Open decisions

1. Product names: Alkaest, Alkaest Pro, Alkaest Business, Alkaest Node, Alkaest Opportunities.
2. When Pro becomes its own binary.
3. Where the chatbot's configuration moves: into Business (recommended) or a separate admin web app.
4. Node packaging order after the Home Assistant add-on: Linux service, reference hub image, or embedded hardware.
