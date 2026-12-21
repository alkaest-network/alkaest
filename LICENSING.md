# Licensing Policy

**Status:** Adopted 2026-12-21 ([ADR-0013](docs/decisions/ADR-0013-licensing-contributions-and-stewardship.md)). Not legal advice; the open items below need review by a lawyer before Alkaest accepts outside contributions to the apps or offers any commercial licence.

## Principles

1. Code that runs the network or serves users over a network stays open, including when someone offers it as a hosted service.
2. Libraries, SDKs, and specifications that other people need to build compatible software are permissive, so adoption is easy.
3. Contributors keep the copyright to their work. Alkaest does not require copyright assignment.
4. No broad licence exception. An exception is added only for a demonstrated need, worded narrowly, and recorded here.

## Licence by repository

| Repository | What it is | Licence | Status |
|---|---|---|---|
| `alkaest` | Specifications, documentation, site, tools | MIT | In force |
| `alkaest-app` | Flutter apps (Alkaest, Pro, Business) | AGPL-3.0-or-later | Adopted 2026-12-21 (app PR #2) |
| `alkaest-chatbot` | WhatsApp channel service | AGPL-3.0-or-later | Adopted 2026-12-21 (chatbot PR #1, repository recreated with clean history) |
| `alkaest-ai` | Agent definitions and development guides | AGPL-3.0-or-later | Adopted 2026-12-21 (ai PR #1) |
| `alkaest-node` | `alkaest-core` protocol library and the `alkaest` node binary | MIT | Open item 1 |
| `alkaest-brain` | Planning agent (service) | MIT | Open item 1 |

The `LICENSE` file in each AGPL repository is the unmodified AGPL-3.0 text. The "or later" choice is stated here and must also appear in each repository's README and in SPDX headers (`SPDX-License-Identifier: AGPL-3.0-or-later`) as files are touched.

## Contributions: Developer Certificate of Origin

Every commit to an Alkaest repository must carry a `Signed-off-by:` line (`git commit -s`), certifying the [Developer Certificate of Origin 1.1](https://developercertificate.org/): the contributor has the right to submit the work under the repository's licence. The DCO records the legitimacy of a contribution; unlike a contributor licence agreement, it grants the project no extra rights. Only a human can sign off; AI agents never add the line ([AI_POLICY.md](AI_POLICY.md)).

## Commercial licensing

There is no commercial licence today. Because contributors keep their copyright and sign only the DCO, Alkaest **cannot** relicense their contributions commercially later. Offering a commercial licence for a component would require either code written only by the rights holder offering it, or a separate agreement with every contributor whose code is included. This is a deliberate consequence of not requiring copyright assignment.

## Open items

1. **Permissive core, copyleft services?** `alkaest-core` should stay permissive (MIT or Apache-2.0) so anyone can build compatible nodes and clients. Should the `alkaest` node binary and `alkaest-brain` move to AGPL-3.0-or-later as network services? Today all their commits are by the project, so relicensing is possible now and harder after outside contributions arrive.
2. **App stores and AGPL.** Apple's and Google's store terms add restrictions that the AGPL does not allow. That is not a problem while all app code belongs to the publisher, but it becomes one once the app contains contributions from others under plain AGPL and DCO. Options: (a) a narrow additional permission under AGPL section 7, limited to distributing the unmodified app through app stores, stated in the app repository before the first outside contribution; (b) not accepting outside contributions to the app until this is decided; (c) a contributor agreement. The narrow permission is not the broad exception rejected above: it allows store distribution only and does not let anyone close or relicense the code. Needs legal review. See [ADR-0012](docs/decisions/ADR-0012-distribution-independence.md).
3. **Documentation licence.** Should prose (specifications, blueprints, site text) move to CC BY-SA 4.0 while code stays MIT?
