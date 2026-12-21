# Alkaest — Distributed Economic Infrastructure

**Status:** Vision and product architecture (overview). Not normative: it does not override an ADR or RFC, and it authorizes no real-money operation, investment offer, or production reputation use. The strategic decisions it relies on are recorded in [ADR-0011](../decisions/ADR-0011-layer-thesis-product-family-and-home-automation-pilot.md).
**Date:** 2026-12-21
**Related:** [Vision](vision.md), [Product ecosystem](product-ecosystem.md), [Chatbot-to-Network strategy](chatbot-to-network-strategy.md), [Roadmap](roadmap.md), ADR-0002, ADR-0003, ADR-0005, ADR-0006, ADR-0007, RFC-0001, RFC-0003, RFC-0007, RFC-0008, RFC-0013, RFC-0014

---

## 1. Why this document exists

The [vision](vision.md) describes Alkaest as a decentralized coordination protocol for work. This document describes the **economy** that protocol is meant to carry, the thesis behind it, the domains it serves, how a region's needs become operating businesses, and the first experiment that tests all of it.

**Mission:** turn open knowledge into distributed productive capacity.

**Ambition:** give people who use open-source software and open hardware the same experience that paying customers get from proprietary technology (installation, support, warranty, updates, repair, a product that simply works), and through that make open technology the better choice, from home appliances to personal computers and phones.

**Central metric:** how many people and communities can now produce, operate, or access something they could not before?

Three maturity labels are used throughout, as `AGENTS.md` requires:

| Label | Meaning |
|---|---|
| **Now** | Exists in code or is in an active Draft RFC. |
| **Next** | Planned after a named gate; design may be sketched here. |
| **Long term** | Direction only; needs its own ADR/RFC and launch gates before work starts. |

---

## 2. The layer thesis

### 2.1 What consolidates moves down

When a technology proves its value, it tends to stop being a product and becomes part of the layer underneath, where everyone depends on it and nobody can charge for it alone.

| Once a product or add-on | Now part of the lower layer |
|---|---|
| Paid SSL certificates, optional encryption | TLS 1.3 by default; QUIC/HTTP/3 transport is encrypted by design |
| Virtualization software | Hardware virtualization in the CPU (Intel VT-x, AMD-V) |
| Passwords managed by each site | Key pairs held by the operating system (passkeys, WebAuthn) |
| Blockchain as a product | Its primitives without the chain: append-only Merkle logs (Certificate Transparency for every HTTPS certificate, Sigstore for software, key transparency in messaging), signed and content-addressed repositories (Git, Radicle) |

The last row matters for Alkaest. What moved into infrastructure was not global consensus or tokens, but **hashes, signatures, verifiable logs, and content addressing**. Alkaest already sits on that side: signed, replayable Space logs validated by every node, with no blockchain for ordinary validation (ADR-0003) and Bitcoin only for settlement and audit (ADR-0007).

### 2.2 Open wins at the layer everyone depends on

Open source dominates where it is infrastructure: operating systems, databases, compilers, networking, container orchestration. When companies close the license of software that has become infrastructure, the community forks it and the layer stays open (OpenTofu after Terraform, Valkey after Redis, OpenSearch after Elasticsearch). Companies close code at the top of the stack; the layer below stays open because too many parties need it.

Open loses, so far, at the **experience layer**: installation, polish, support, warranty, spare parts, certification, distribution. That is what the customer of a proprietary product pays for.

### 2.3 What is missing is not the design, it is the company

Many good open designs exist. What a paid product has and an open project lacks are the **functions of a company**:

- financing the next version, not only the current one;
- manufacturing at scale, supply chain, and regulatory certification;
- installation, support, warranty, spare parts, and repair;
- distribution and the finishing work that makes a product pleasant to use.

Open hardware has repeatedly run into this: clones copy a published design, and nobody funds the next one. Home Assistant shows the other path: an open-source platform whose experience rivals commercial products, sustained by a company that sells optional cloud services and its own hardware, under a non-profit foundation that holds the project.

**Alkaest's thesis is to make those company functions distributed and replicable**: funded WorkItems for development, Business Blueprints for operations, local operators who install, sell, and repair, verifiable evidence for quality, and financing with exit terms. Any open product category can then reach paid-grade experience without one company owning it.

### 2.4 Alkaest as a foundry, not a manufacturer

TSMC's decisive bet was the pure-play foundry: manufacture for everyone and compete with none of its customers. Alkaest takes the same position for open technology. It does not build the open phone or the open air conditioner. It is the infrastructure that lets anyone coordinate, fund, produce, install, and support them.

### 2.5 Open the brain first, then the body

Applied to hardware, the layer thesis gives an order of attack: open the layers that can be opened now, with an experience equal to or better than the proprietary one, before attempting the hardest ones.

| Category | Open now (the brain) | Later (the body) |
|---|---|---|
| Home | Local hub, automations, device firmware (Home Assistant, ESPHome, Zigbee, Matter) | Open appliances |
| Air conditioning | Control: thermostat, scheduling, energy monitoring, replacement Wi-Fi modules where the unit allows | Compressor, refrigerant circuit (regulated, safety-critical) |
| Personal computer | Firmware, operating system, repairable modular hardware | Open processors (RISC-V) at desktop performance |
| Phone | Operating system and apps | Baseband, radio certification, manufacturing scale |

This is why the first experiment is home automation (section 12): it is the category where open technology is closest to the proprietary experience today, and where the missing part is mostly installation, support, and maintenance, which is exactly what Alkaest coordinates.

### 2.6 Where Alkaest Chatbot fits

The WhatsApp scheduling assistant is a commodity market with many competitors, so it is no longer the strategic wedge (ADR-0011 amends ADR-0002). It stays as a service: it automates scheduling for providers, earns revenue, and is a concrete example of local AI that keeps customer data with the business. Inside the ecosystem it becomes one channel of Alkaest Business, used for example to book installations and maintenance visits in the home automation pilot.

---

## 3. The loop

Alkaest **detects** regional demand, **matches** it with open technologies and capable people, **packages** working operations as reproducible blueprints, **finances** them under terms fixed in advance, **coordinates** the daily work with verifiable evidence, and **replicates** what works elsewhere. Alkaest does not own the operations it helps create.

```text
 demand ──► opportunity ──► blueprint ──► financing ──► operation ──► evidence ──► replication
   ▲                                                                                   │
   └───────────────────────────── new regions, new demand ◄────────────────────────────┘
```

Each arrow is a set of signed objects and events in Spaces. Nothing in the loop requires a central operator, but an operator may help at any step.

---

## 4. Principles and what each one forces in design

| Principle | Design consequence |
|---|---|
| **Open by default** | Blueprints, modules, firmware configurations, and reference apps are open source. A blueprint that depends on a closed component must say so and name a replacement path. |
| **Paid-grade experience** | Every open product category served by Alkaest needs an installation path, support, warranty terms, and a maintenance plan, not only a published design. |
| **Decentralized by design** | Every app talks to a node through the same Local API (ADR-0005). Hosted and self-hosted are the same software; a business can leave the operator by exporting its Spaces. |
| **Local production** | Blueprints carry region parameters (prices, labor, regulation, suppliers) separately from the method. |
| **Economic sustainability** | Every app and service has a revenue path that does not depend on lock-in: installation, maintenance plans, hosting, gateways, paid WorkItems, financing fees. |
| **Permissionless participation** | Anyone can create an Identity and a Space. Access to a particular Space, payment, or authority is governed by that Space's signed policy. |
| **Interoperability** | Alkaest connects to Radicle, Home Assistant, MQTT, calendars, accounting tools, and payment rails through replaceable adapters. Adapters never gain protocol authority. |
| **Local first** | A home or workshop keeps working when the internet or the Alkaest network is down. Cloud and network services add, never gate, basic operation. |
| **Verifiable work** | Payment, reputation, and financing reference Evidence with provenance labels, never a self-reported status alone. |
| **Human autonomy** | Agents act only through capabilities granted by signed policy, cannot widen their own authority, approve their own work, or release unrestricted funds (ADR-0006, RFC-0014). |

---

## 5. The three economic domains

The domains are product areas, not protocol layers. They share the same core (Identity, Space, Membership, Object, Event, Relation, Message, Decision, Envelope, WorkItem, Evidence) and differ only in the modules and applications they use.

### 5.1 Open Production

**What it coordinates:** discovery, development, funding, fabrication, and improvement of open technologies: software, firmware, hardware, digital fabrication (3D printing, CNC), agriculture and automation, energy, mobility, recycling, industrial tools.

**Core loop.**

1. A project Space publishes its needs as WorkItems (RFC-0003), drafted by a planning agent such as `alkaest-brain` and approved by humans.
2. Funders back specific WorkItems; contributors deliver; independent reviewers attest; escrow pays (RFC-0008, RFC-0013, RFC-0014).
3. A **reproduction** is a first-class record: someone builds the design elsewhere and publishes a build report (bill of materials actually used, cost, time, deviations, test results). Reproductions are the evidence that a design is real.
4. Problems found in the field (by installers and technicians) flow back as issues, patches, or new WorkItems. This is the link that proprietary products have internally and open projects usually lack.

**Maturity.** *Now:* RFC-0003 workflow, Space policy roles, `alkaest-brain` phase A, Radicle as canonical forge (ADR-0010). *Next:* funded WorkItems on Alkaest itself and on the firmware and configurations used in the home automation pilot. *Long term:* hardware reproduction records, fabrication routed to local workshops.

**Hard problems.** Hardware evidence (a photo is a claim, not a fact; see [mobile evidence research](../research/mobile-work-evidence-and-location-assurance.md)); license compatibility across a bill of materials; liability and certification for physical products.

### 5.2 Autonomous Assets

**What it coordinates:** availability, rental, shared use, operation, and maintenance of physical assets: homes, vehicles, machines, labs and workshops, farm equipment, energy infrastructure.

**Model.** An asset is represented by an **asset Space** owned by its principal. An **Alkaest Node** runs next to the asset, for a home typically alongside Home Assistant on a mini PC or hub. The node:

- keeps the asset working locally, with or without internet;
- publishes only the telemetry the owner's policy allows, summarized where possible ("air conditioner filter due in 40 hours of use", not raw readings);
- turns conditions into **demand signals** or service requests;
- enforces **access grants**: time-boxed, revocable permissions for a guest, a cleaner, or a technician;
- never accepts an instruction from the network that the owner's local policy has not allowed.

**Example: a home.** The node counts the air conditioner's hours of use and notices that energy use per cooling hour has risen; it proposes a maintenance visit. The owner accepts in the Alkaest app; a technician receives a time-boxed grant to see the unit's history, not the household's cameras or presence data.

**Example: a rental home.** A guest books through Alkaest under the owner's price and date rules. The node issues a door code valid for the stay, tells the cleaning provider when the guest has left, and opens a maintenance request when a sensor reports a leak. Spending above a cap, emergencies, damage, and disputes always go to the owner.

**Maturity.** *Next:* homes in the home automation pilot (section 12), starting with control and maintenance, not access to doors and locks. *Long term:* rentals, vehicles, machines (see [vision](vision.md#autonomous-operations-for-physical-assets)).

**Hard problems.** Device security; occupant privacy; physical safety (locks, gas, electrical); insurance and liability; the node is a high-value target and must fail closed.

### 5.3 Service Economy

**What it coordinates:** connections among customers, independent professionals, companies, and local operators: installers, electricians, air-conditioning technicians, cleaning, plumbing, repair, specialized and outsourced business services.

**Two ways to participate, same primitives.**

- **A company** uses Alkaest Business to run its team: receive requests, dispatch jobs, track evidence, bill, and contract outside suppliers. It does not have to abandon its current system; it can start with requests and outsourcing only.
- **An independent professional** uses Alkaest Pro with their own Space, sets services, prices, and availability, and can be contracted by companies as a supplier.

A job contracted from one Space to another is a cross-Space relation: the company's request references a WorkItem or booking in the supplier's Space. Scope, price, and payment split are explicit before work starts. The protocol does not decide employment status.

**Maturity.** *Now:* Alkaest Chatbot in production for scheduling, RFC-0007 scheduling module, chatbot shadow mode into a node. *Next:* service-domain backend gate (see [rollout plan](network-rollout-plan.md#service-domain-backend-gate)), dispatch for on-site work, maintenance plans. *Long term:* open cross-company subcontracting markets.

---

## 6. Adoption through anchor operators

Alkaest should not ask anyone to understand decentralization before it gives them value. Adoption starts with an **anchor operator**: an entrepreneur who sees a business opportunity in a region and uses Alkaest to run it.

In the first experiment the anchor operator is a **home automation installer**:

```text
entrepreneur sees demand for smart homes without subscriptions or lock-in
   └─► opens an installation and maintenance business
         └─► hires installers and an electrician, buys a stock of open-firmware devices
               └─► uses Alkaest Business (hosted at first) and a home automation blueprint
                     └─► each customer home gets an Alkaest Node next to Home Assistant
                           └─► maintenance plans and visits are booked through the network
                                 └─► technicians start taking jobs independently in Alkaest Pro
                                       └─► other installers adopt the blueprint in other regions
```

**The entrepreneur sees a business opportunity, not an ideological obligation to join a DAO.** The protocol is the reason the operator and the homeowner can leave, export, or self-host later; it is not the sales pitch.

**Expansion order:** anchor operators → independent professionals → interoperating companies → more connected assets → communities and cooperatives → distributed governance and financing.

**What keeps this from becoming a centralized platform** (the main risk named in the [chatbot strategy](chatbot-to-network-strategy.md#centralization-drift)):

- the operator's and the homeowner's data live in their own Spaces from the start, not in an Alkaest database that is "migrated later";
- the home keeps working if the installer goes out of business: the homeowner holds the keys to their node, and another installer can take over;
- the hosted offer runs the same node software as self-hosting, and export/import is tested continuously;
- ranking in search is reproducible and never paid placement ([Alkaest Search](alkaest-search.md));
- professionals own their identity keys; leaving a company does not erase their history.

---

## 7. Discovery: demand intelligence and opportunities

### 7.1 Signal sources

| Source | Example | Where it is produced |
|---|---|---|
| Searches with no supplier | "manutenção ar-condicionado sábado" with zero bookable results | Alkaest app, search, chatbot discovery number |
| Registered unmet needs | A person records a need and asks to be told when a supplier appears | Alkaest app |
| Unfulfilled requests | Request expired with no provider accepting | Business, Pro |
| Recurring maintenance needs | The same fault across many units of one model | Nodes (with consent) |
| Businesses looking to outsource | A company posts a recurring supplier need | Business |
| Automatable manual work | Repetitive tasks an open tool could do | Business reports, Open Production WorkItems |

### 7.2 Evidence levels

Demand is not interest. Only levels backed by signed records count toward investment decisions.

| Level | Evidence | Typical record | Can justify |
|---|---|---|---|
| 1 | Search or interest | Unauthenticated, aggregated query counts | Further research only |
| 2 | Declared need | Signed demand signal from an Identity | A blueprint draft |
| 3 | Request with budget or willingness to pay | Signed request with price range | Pilot or pre-sale |
| 4 | Service contracted | Accepted booking or WorkItem with agreed price | Operation financing |
| 5 | Recurring demand | Repeat contracted services by distinct customers | Scaling an operation |
| 6 | Economically sustainable operation | Performance records showing costs covered over a period | Replication and transfer |

Levels 4–6 must count **distinct, independent** customers. A single actor inflating a region's demand is the same attack as reputation farming and needs the same defenses (see the [reputation integrity threat model](../research/reputation-integrity-threat-model.md)).

### 7.3 Privacy of demand

- Raw queries stay on the node that received them; only aggregates leave it.
- An aggregate is published only for a (region, category, period) cell with enough distinct sources to avoid identifying anyone, with coarse location (the geohash rule of [Alkaest Search](alkaest-search.md)).
- Asset telemetry becomes a demand signal only under the owner's policy, summarized before it leaves the node.
- Anyone can recompute a published demand index from the signed aggregates it cites.

### 7.4 Opportunity Engine

A set of agents and indexes, not a central authority. Its outputs are **proposals with cited evidence**, which humans accept or reject. In the product it is the **Opportunities** module (see [product ecosystem](product-ecosystem.md#5-opportunities-a-module-not-a-fifth-app)).

| Component | Question it answers | Output |
|---|---|---|
| **Demand Intelligence** | What is needed, where, how often, how badly served? | `DemandCase` |
| **Production Intelligence** | Which open technologies, equipment, and professionals could serve it? | Candidate solutions |
| **Economic Intelligence** | What would it cost, earn, and take to pay back? | Simulation with ranges and assumptions |
| **Replication Intelligence** | Where else would a proven solution work? | `Opportunity` in another region |

Every estimate shows its inputs, its date, and its uncertainty. Like `alkaest-brain`, model output passes deterministic checks before it is shown: cited records must exist, numbers must come from referenced data.

---

## 8. Business Blueprints

A **Business Blueprint** is a versioned, signed package that lets a third party understand, evaluate, and start an operation without the original entrepreneur or investor.

### 8.1 Contents

| Section | Contents | Kind |
|---|---|---|
| Problem and audience | Who is served and what problem | Method |
| Proven demand | Demand cases and evidence level, by region | Evidence (regional) |
| Equipment and infrastructure | List with specifications and open alternatives | Method |
| Open technologies used | Software, firmware, and hardware projects, versions, licenses | Method + dependencies |
| Initial investment and working capital | Line items with ranges | Economics (regional) |
| Operating costs and revenue model | Unit economics, break-even, sensitivity | Economics (regional) |
| Operating procedures | Runbooks, checklists, support scripts | Method |
| Training | Skills, materials, time to competence | Method |
| Legal and safety requirements | Licenses, permits, certification, insurance, safety rules, per jurisdiction | Regional |
| Warranty and support terms | What the customer is promised and who honors it | Method + regional |
| Indicators | KPIs and how they are computed | Method |
| Results history | Performance records of every operation that used it | Evidence |
| Licenses and dependencies | License of the blueprint and of each component | Method |

**Method** sections travel between regions unchanged; **regional** sections are parameters. A replication forks the regional part and links back to the parent version.

### 8.2 Lifecycle

```text
draft ──► piloted (≥1 operation running) ──► proven (≥1 operation sustainable, level 6)
                                                └─► replicated (≥1 independent operation sustainable)
```

Status is computed from the performance records that cite the blueprint, not declared by its author. "Independent" means no shared Identity, financing, or Membership with the original operator, with the Sybil caveats of RFC-0006.

### 8.3 Relationship to the protocol

A blueprint is an Object in a public or shared Space, with versions as Events; components reference Open Production projects by Relation. It needs a module RFC before it carries consequential meaning; until then blueprints are documents.

---

## 9. Financing and sustainability

### 9.1 Models

| Model | Shape | Fits |
|---|---|---|
| Operator financing | Loan or advance to a local operator | Starting an operation |
| Equipment as a service | Investor owns equipment, operator or homeowner pays per month | Hubs, devices, tools |
| Recoverable loans | Fixed repayment schedule, optionally revenue-linked | Working capital, device stock |
| Temporary economic participation | Share of results for a fixed period, then ends | Higher-risk pilots |
| Revenue sharing | Percentage of revenue until a cap | Variable-income operations |
| Grants and crowdfunding | Non-recoverable funding | Open Production, firmware, public-good tools |
| Cooperatives and community investment | Members fund and govern | Community-owned operations |

### 9.2 Investment cycle

| Step | Record produced |
|---|---|
| 1. Identify opportunity | `Opportunity` citing `DemandCase`s |
| 2. Validate demand | Evidence reaching the required level (usually 3–4) |
| 3. Write or select blueprint | `SolutionBlueprint` version |
| 4. Simulate economics | Simulation with assumptions |
| 5. Identify operator | Operator Identity accepts the proposal |
| 6. Formalize investment and exit terms | `InvestmentAgreement` signed by all parties |
| 7. Deploy and operate | `Operation` Space; daily work in Business and Pro |
| 8. Measure results | `PerformanceRecord`s on a fixed schedule |
| 9. Transfer operation or assets | `TransferAgreement` when exit conditions are met |
| 10. Recover capital and replicate | Capital released; `ReplicationRecord` links the next operation |

Alkaest is never the permanent owner of operations.

### 9.3 Non-negotiable rules

- **No guaranteed returns.** No app, agent, blueprint, or message may promise a return. Simulations show ranges, assumptions, and historical results, labeled as such.
- **Terms before money.** Amounts, schedules, exit conditions, default handling, and dispute paths are signed before funds move.
- **Regulated activity is gated.** Public investment offers, lending, and revenue-share contracts are regulated in most jurisdictions (in Brazil, investment crowdfunding falls under CVM rules). Before any public offer: legal review per jurisdiction and probably a licensed partner. Until then, financing is limited to private agreements between parties who know each other, recorded but not marketed.
- **Performance data has provenance.** Each figure says who produced it (operator-reported, accounting-integrated, payment-verified).
- **Settlement follows RFC-0008.** No fiat custody by Alkaest.

---

## 10. AI as operational infrastructure

Agents are participants with an Identity, a scoped capability set granted by Space policy, and a verifiable history. They propose; humans or independent reviewers decide anything consequential.

| Agent | Proposes | Never does alone |
|---|---|---|
| Discovery | Demand cases, unmet needs | Publish personal data |
| Research | Technology, license, feasibility reports | Declare a license compatible without citing it |
| Engineering | Code, firmware, designs, docs as patches | Merge its own patch |
| Procurement | Supplier and component comparisons | Order above policy cap |
| Manufacturing | Fabrication process plans | Start a machine without operator presence |
| Service | Matches, schedules, dispatch plans | Commit a provider to a job they did not accept |
| Home / Property | Automations, maintenance requests, bookings | Unlock a door or change safety devices outside policy |
| Vehicle Assistant | Diagnosis explanations, maintenance bookings | Share location history |
| Opportunity | Opportunities, simulations | Present an estimate as a promise |
| Treasury | Funding proposals within policy (RFC-0014) | Release funds beyond its allowance or change its own policy |

Agents run next to the node that owns the data (ADR-0005 §4); home and customer data are processed locally by default. Shared rules (ADR-0006, RFC-0014): no agent modifies its own authority, approves its own work, or releases unrestricted payments; content it reads is data, not instructions; its proposals are signed and attributable.

---

## 11. Technical infrastructure and interoperability

| Integration | Role | Domain |
|---|---|---|
| Radicle and Git | Source, patches, review; canonical forge (ADR-0010) | Open Production |
| CAD and open-hardware platforms | Designs and bills of materials | Open Production |
| Home Assistant | Local home automation; the Alkaest Node runs alongside it | Assets |
| ESPHome, MQTT, Zigbee, Matter | Device firmware and communication | Assets |
| OBD-II and authorized vehicle APIs | Vehicle diagnostics | Assets, Service Economy |
| Calendars (Google, CalDAV/Radicale) | Provider availability | Service Economy |
| WhatsApp and other channels | Customer conversation (Alkaest Chatbot) | Service Economy |
| Accounting/ERP (e.g. Dolibarr) | Business records, read-only first | Business operations |
| Bitcoin | Settlement and audit anchoring (ADR-0007, RFC-0008) | Financing, Open Production |
| Open APIs | Existing business systems | All |

### 11.1 Mapping the economic entities onto the protocol

The economic entities are **module object types**, not new core primitives. The core stays generic.

| Entity | Protocol mapping | Owning spec | Maturity |
|---|---|---|---|
| Identity | Identity | RFC-0001, RFC-0004 | Now |
| Organization | Space + Membership + `space_policy` | RFC-0001, RFC-0003 §14 | Now (policy roles) |
| Asset | Object in an asset Space | Assets module RFC (to write) | Next (pilot) |
| AccessPolicy | `space_policy` capabilities; time-boxed grants | RFC-0011 permissions (planned) | Next |
| DemandSignal | Object, usually private; published only as aggregate | Demand module RFC (to write) | Next |
| DemandCase | Object citing signals and aggregates | Demand module RFC | Next |
| Opportunity | Object citing demand cases and blueprints | Opportunity module RFC (to write) | Long term |
| SolutionBlueprint | Versioned Object + Relations to components | Blueprint module RFC (to write) | Next (documents first) |
| WorkItem | WorkItem | RFC-0003 | Now |
| ServiceRequest | Booking in RFC-0007; dispatch and maintenance-plan extension | RFC-0007 (+ amendment) | Now / Next |
| InvestmentAgreement | Decision signed by all parties + settlement references | Financing module RFC (to write), RFC-0008 | Long term |
| PaymentAgreement | Funding/settlement terms of a WorkItem or service | RFC-0003, RFC-0008 | Draft |
| Operation | Space linked to its blueprint version and agreements | Operation module RFC (to write) | Long term |
| PerformanceRecord | Evidence with provenance labels, periodic | Evidence rules + operation module | Long term |
| TransferAgreement | Decision transferring Space ownership or asset control | Operation module RFC | Long term |
| ReplicationRecord | Relation between operations and blueprint versions | Blueprint module RFC | Long term |
| ReputationEvidence | Evidence interpreted by RFC-0006 | RFC-0006 (not written; launch-blocking) | Gated |

Private data stays with its owner. The protocol prefers references, signatures, and verifiable aggregates over copying personal data across Spaces.

---

## 12. Initial experiment: open home automation

### 12.1 Why this category

- **Open is closest to proprietary here.** Home Assistant, ESPHome, Zigbee, and Matter already deliver a local, subscription-free smart home whose capabilities match or exceed commercial ecosystems. What ordinary households lack is someone to install it, support it, and maintain it.
- **It touches all three domains.** Services (installation, electrical work, air-conditioning maintenance), assets (the home and its node), open production (firmware, configurations, controller boards, and the blueprint itself).
- **It has recurring demand.** Air conditioners need periodic cleaning and maintenance; a node that knows hours of use and energy efficiency turns that into timely, evidence-backed service requests.
- **It shows the thesis to the people who doubt it.** "Open source is the future" is an abstract claim; a home that works better than the proprietary alternative, with no subscription and no lock-in, is a concrete one.

### 12.2 Offering

| Package | What the customer gets |
|---|---|
| **Base installation** | Local hub (Home Assistant + Alkaest Node on a mini PC or hub hardware), lighting and sockets with open firmware, the Alkaest app, works without internet |
| **Climate** | Air-conditioner control (scheduling, presence-aware comfort, energy monitoring), non-invasive first: infrared control, metered sockets or circuits installed by a licensed electrician, replacement Wi-Fi modules only where the unit's port and warranty allow |
| **Maintenance plan** | Periodic AC cleaning and system checks triggered by usage, remote diagnostics with the owner's consent, updates, support |
| **Exit guarantee** | The homeowner holds the node's keys and a full export; the system keeps working without the installer, and any other installer can take over |

Out of scope for the pilot: door locks, alarms, gas, and anything safety-critical. Cameras only on explicit request and never shared with the network.

### 12.3 Steps

| # | Objective | Apps and records |
|---|---|---|
| 1 | Choose a region and measure demand (smart home interest, AC maintenance demand) | Demand signals, interviews, Alkaest app "register a need" |
| 2 | Map installers, electricians, and AC technicians | Professional listings |
| 3 | Select devices and firmware; test the experience against proprietary ecosystems | Research report, Open Production WorkItems |
| 4 | Write the home automation blueprint (procedures, BOM, costs, warranty, support scripts) | Blueprint (document form first) |
| 5 | Finance an anchor operator: device stock and working capital | Private agreement (gated, section 9.3) |
| 6 | Install the first homes | Business, Pro, Node, Alkaest app |
| 7 | Run maintenance plans, support, and field feedback into the open projects | Requests, evidence, WorkItems |
| 8 | Measure results: installation cost, support load, maintenance revenue, customer retention | Performance records |
| 9 | Transfer operation or assets per the agreement | Transfer agreement |
| 10 | Replicate with another installer in another region | Replication record |

### 12.4 Prerequisites

- Alkaest Node as a Home Assistant companion: local policy, summarized telemetry, maintenance signals, works offline.
- Service-domain backend gate passed for bookings and visits; maintenance-plan and dispatch extension to RFC-0007.
- Evidence profile for on-site installation and maintenance work.
- Electrical work by licensed professionals under local rules; radio devices certified for the jurisdiction where they are sold; consumer warranty terms written into the blueprint.
- Legal review of the financing agreement in the operator's jurisdiction.

### 12.5 What success looks like

- Homeowners rate the experience as good as or better than a proprietary ecosystem they could have bought.
- The operator covers its costs from installation and maintenance plans within the period set in the agreement.
- At least one field problem becomes a merged improvement in an open project, paid through a WorkItem.
- A second installer, with no tie to the first, starts an operation from the blueprint.

---

## 13. Success indicators

| Indicator | Definition (draft) | Computed from |
|---|---|---|
| Demand Fulfillment | Share of level ≥3 requests in a region and period that were contracted | Demand aggregates, bookings |
| Experience Parity | Share of customers who rate the open solution equal to or better than the proprietary alternative | Optional, signed feedback |
| Independent Replication Rate | Share of proven blueprints with ≥1 independent sustainable replication | Blueprint status |
| Capital Payback | Median time from funding to capital recovered | Investment and settlement records |
| Operator Independence | Share of operations sustainable 12 months after transfer | Transfer + performance records |
| Local Economic Retention | Share of operation revenue paid to local operators, staff, and suppliers | Performance records |
| Open Technology Adoption | Operations and homes running open components listed in their blueprint | Blueprint citations, nodes |
| Upstream Contribution | Field problems turned into merged improvements in open projects | WorkItems, patches |
| Replication Cost | Initial investment of a replication vs. the original | Blueprint economics |
| Replication Success | Share of new units sustainable after N months | Performance records |
| Professional Earnings | Net earnings per professional hour, by domain and region | Pro records (opt-in, aggregated) |
| Automation Impact | Measured reduction in cost, energy, or repetitive hours | Before/after records |

Each indicator needs a written computation before publication, reproducible from the cited records.

---

## 14. Guiding principle

Alkaest does not intend to build every company, manufacture every machine, or hire every professional. It builds the infrastructure that lets people discover opportunities, access knowledge, obtain tools and capital, coordinate work, and build independent operations.

**The mission is not to own the world's productive capacity. It is to make productive capacity accessible to everyone.**

---

## 15. Open questions

1. **Region and anchor operator** for the home automation pilot.
2. **Hub hardware:** a generic mini PC, an existing Home Assistant hub, or a reference Alkaest hub design?
3. **Financing route:** private agreements only, or a licensed partner for public offers, and in which jurisdiction first?
4. **Demand aggregation threshold** (minimum distinct sources per cell) and who may run demand indexers.
5. **Blueprint license:** a single default (for example CC BY-SA for text, code under its own license), or the author's choice?
6. **Which module RFC comes first** after RFC-0006: assets/node policy, dispatch and maintenance plans (RFC-0007 amendment), demand, or blueprint.
