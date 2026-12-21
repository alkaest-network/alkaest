# AI-Assisted Contributions Policy

**Status:** Adopted 2026-12-21. Applies to every Alkaest repository.

AI tools (language models, coding agents and similar) may be used for code, tests, documentation, specifications, analysis, commit messages and pull requests. This policy keeps their use visible and keeps responsibility with people. It mirrors a principle of the protocol itself: an agent never approves its own work (ADR-0006, RFC-0014).

The key words MUST, MUST NOT, SHOULD and MAY are used as in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

## 1. Responsibility stays human

| Line | Who | Meaning |
|---|---|---|
| Commit author | The person responsible for the change | Answers for it in review |
| `Assisted-by:` | Each AI tool that contributed materially | Disclosure of assistance, never authorship |
| `Signed-off-by:` | The human contributor | Certifies the [Developer Certificate of Origin](https://developercertificate.org) |

- The author MUST understand the contribution and be able to explain any line of it. "The AI wrote it" is not an explanation.
- AI tools are never authors or co-authors. `Co-Authored-By` is for human co-authors only.

## 2. Disclosure

When an AI tool contributed materially to a commit (code, tests, documentation, specifications or analysis beyond single-line completions and purely mechanical edits such as renames or formatting), the commit message MUST include one trailer per tool:

```
Assisted-by: <tool>:<model-id>
```

`<tool>` names the tool or agent (for example `claude-code`, `codex`); `<model-id>` is the exact model identifier. Name only tools that were actually used. When in doubt, disclose.

Example:

```
Add maintenance-plan signals to the home node

<what changed and why>

Assisted-by: claude-code:claude-opus-5-5
Signed-off-by: Jane Doe <jane@example.org>
```

## 3. Sign-off

- AI agents MUST NOT add `Signed-off-by` trailers. Only a human can certify the DCO.
- The human adds the sign-off after reviewing the change and taking responsibility for it: `git commit -s`, or `git rebase --signoff <base>` for commits an agent prepared on a branch that has not been shared yet. Rewriting a shared branch requires the usual care (`git push --force-with-lease`, tell other people working on it).
- AI agents MUST NOT have access to commit-signing keys.

## 4. Review and approval

- Only humans approve. An AI review MUST NOT count as an approval, and an AI tool MUST NOT be the only basis for merging a change.
- AI tools MAY assist reviewers, for example as a first pass.
- Security-critical changes (keys, signatures and canonical encoding, the protocol core, settlement and treasury, network and sync code, build and dependencies) MUST get an independent human review in addition to the author's.

## 5. Data

- Secrets (private keys, credentials, customer data) MUST NOT be shared with AI tools.
- Work on undisclosed vulnerabilities or private customer data SHOULD use only tools whose data handling the maintainers have reviewed.

## 6. Enforcement

Maintainers MAY close or defer pull requests that do not follow this policy, or that look like unreviewed AI output.

## References

This policy follows the approach of [Bisq 2's AI-assisted contributions policy](https://github.com/bisq-network/bisq2/blob/main/AI_POLICY.md), which in turn cites the Linux kernel's guidance for coding assistants and Fedora's AI-assisted contributions policy. The text here is Alkaest's own.
