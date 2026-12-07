<!-- Profile README for CodesbyFebin. Keep capability and maturity labels aligned with repository evidence. -->

<p align="center">
  <img width="100%" src="https://github.com/user-attachments/assets/839779f9-06c6-4305-8c62-5f4dacb7dc2f" alt="CodesbyFebin — builder profile banner" />
</p>

<p align="center">
  <a href="https://codesbyfebin.github.io/"><img src="https://img.shields.io/badge/Portfolio-Visit-111827?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio" /></a>
  <a href="https://dev.to/codesbyfebin"><img src="https://img.shields.io/badge/DEV-Articles-0A0A0A?style=for-the-badge&logo=dev.to&logoColor=white" alt="DEV articles" /></a>
  <a href="https://bsky.app/profile/codesbyfebin.bsky.social"><img src="https://img.shields.io/badge/Bluesky-Follow-0285FF?style=for-the-badge&logo=bluesky&logoColor=white" alt="Bluesky" /></a>
  <a href="https://www.linkedin.com/in/codes-by-febin/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://orcid.org/0009-0002-8123-1531"><img src="https://img.shields.io/badge/ORCID-0009--0002--8123--1531-A6CE39?style=for-the-badge&logo=orcid&logoColor=white" alt="ORCID" /></a>
</p>

<h1 align="center">Hi, I'm Febin Francis 👋</h1>

<p align="center">
  <strong>Systems Engineer · AI Infrastructure · Verifiable Compute</strong><br/>
  Open-source builder from Kerala, India.
</p>

<p align="center">
  Building systems that prove what happened instead of asking you to trust what happened.
</p>

<p align="center">
  <code>AI Agents</code> · <code>Sovereign AI</code> · <code>MCP</code> · <code>Local LLMs</code> · <code>Zero-Knowledge</code> · <code>Distributed Systems</code>
</p>

I work on AI infrastructure, verifiable computation, agent runtimes and self-hosted systems. I share practical build notes, debugging lessons and the trade-offs behind the design.

**Start here:** [STARK computation in Rust](https://github.com/CodesbyFebin/rust-stark-zkvm) · [Sovereign infrastructure](https://github.com/CodesbyFebin/Decentralized-) · [Self-hosted deployment mesh](https://github.com/CodesbyFebin/decentralized.hosting)

> **Engineering rule:** if a capability is simulated, label it SIMULATED. If it has not been measured, label it UNKNOWN. If it cannot pass the gate, it should not silently pass.

---

## What I'm building

| Project | What it is | Current boundary |
|---|---|---|
| [rust-stark-zkvm](https://github.com/CodesbyFebin/rust-stark-zkvm) · Rust | Compact VM, Winterfell AIR, STARK prover/verifier, CLI, HTTP API and MCP tools. | Experimental public-input verifiable-computation research; not a general-purpose zkVM or audited system. |
| [Decentralized.Host](https://github.com/CodesbyFebin/Decentralized-) · Go | Sovereign infrastructure control plane, provider adapters, resource graph, local policy and verification-oriented workflows. | v0.1 focuses on provider connection and observation; progressive multi-host ownership is later scope. |
| [decentralized.hosting](https://github.com/CodesbyFebin/decentralized.hosting) · Python | Runnable self-hosted hosting MVP with FastAPI, scheduler, Docker node agents, Traefik, CLI and MCP server. | Phase 1–2 implementation; later roadmap features are not presented as shipped. |
| [EdgeORE](https://github.com/CodesbyFebin/EdgeORE) · Kotlin | Non-custodial Android client with exact transaction review, wallet signing and signed local receipts. | Wallet controls signing; no automatic submit/retry, no reward claims and no configured ZK prover. |
| [HELLO OS](https://github.com/CodesbyFebin/Hello-OS) · TypeScript | Local-first agent infrastructure prototype with Ed25519 identities, memory, MCP/A2A surfaces and operator gates. | Experimental prototype; single-node boundaries and unimplemented roadmap items are documented. |

### Other work

- [XFree](https://www.xfree.in) — live browser-based developer, SEO and AI micro-tools. The repository documents which tools are working, informational or still gaps.
- [Open Source AI](https://github.com/CodesbyFebin/Open-Source-Ai-Full-Stack) — evidence-backed catalogue of AI agent and LLM infrastructure, with category guides, recipes and periodic freshness reviews.
- [Trading Crew](https://github.com/CodesbyFebin/Trading-Crew-app) — deterministic research and paper-trading harness with fail-closed risk controls. Public market data is read-only; production order execution is not qualified and no profitability is claimed.
- [The Omnipotent G.O.D Machine](https://github.com/CodesbyFebin/The-Omnipotent-G.O.D-Machine-) — open agentic development OS under initial construction. Architecture and roadmap are not production capability claims.

---

## Engineering focus

| Domain | What I care about | Technologies |
|---|---|---|
| Agentic infrastructure | Explicit tools, policies, permissions and machine-readable contracts | MCP · Agents · Local LLMs · Tool gateways |
| Sovereign infrastructure | Operator authority over identity, admission, execution and data | Ed25519 · mTLS · WireGuard · Raft |
| Verifiable compute | Execution claims that can be independently checked | STARKs · AIR · Winterfell · Attestation |
| Distributed systems | Clear separation of desired, admitted, observed and verified state | BLAKE3 · Merkle trees · Chaos · Conformance |

## How I think about systems

```text
INTENT → SIGN → POLICY → ADMIT? → EXECUTE → OBSERVE → VERIFY → EVIDENCE

DESIRED ≠ ADMITTED ≠ EXECUTING ≠ OBSERVED ≠ VERIFIED
```

- **Fail closed:** unsupported or unverifiable state must not silently become success.
- **No fake live:** simulated capabilities stay visibly simulated.
- **Unknown is not healthy:** missing telemetry cannot become a green status.
- **Local authority:** the execution host retains admission authority.
- **Evidence over claims:** tests, signatures and artifacts outrank prose.
- **Reproducible:** another implementation should be able to verify the contract.

## Toolchain

<p align="center">
  <img src="https://skillicons.dev/icons?i=rust,go,ts,js,python,bash,docker,kubernetes,linux,git,github,postgres,react,nodejs" alt="Technology stack: Rust, Go, TypeScript, JavaScript, Python, Bash, Docker, Kubernetes, Linux, Git, GitHub, PostgreSQL, React and Node.js" />
</p>

**Verification & infrastructure:** Winterfell · Raft · BLAKE3 · Ed25519 · WireGuard · FastAPI · Traefik · MCP · CodeQL · Playwright · Dependabot · conformance tests · chaos tests · proof gates.

---

## Green commit map

<p align="center">
  <img src="https://ghchart.rshah.org/2f9e44/CodesbyFebin" alt="Green GitHub contribution calendar for CodesbyFebin, showing daily contribution activity across the year" width="100%" />
</p>

A year-at-a-glance view of activity on GitHub. Each square represents one day; darker green means more recorded contributions on that day. The map updates from GitHub activity, so it gives a living snapshot rather than a manually maintained list.

### Animated contribution snake

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/CodesbyFebin/CodesbyFebin/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/CodesbyFebin/CodesbyFebin/output/github-contribution-grid-snake.svg" />
  <img alt="Animated snake traversing CodesbyFebin's GitHub contribution grid" src="https://raw.githubusercontent.com/CodesbyFebin/CodesbyFebin/output/github-contribution-grid-snake.svg" width="100%" />
</picture>

The animation is generated from the **CodesbyFebin** contribution calendar by GitHub Actions. A scheduled workflow refreshes it daily, and pushes to the profile repository or a manual workflow run can also trigger a refresh. The generated light and dark SVG files are published to the repository's `output` branch; the README selects the matching version based on the viewer's color scheme.

**First-run note:** the image may not appear immediately after setup. Open the repository's **Actions → Generate contribution snake** workflow and run it once with **Run workflow** if the scheduled run has not completed yet. The first successful run creates the `output` branch and publishes the SVGs.

### How to read the map

| Visual signal | Meaning |
|---|---|
| Empty / very light square | No or very few contributions recorded that day |
| Light green | A small amount of activity |
| Medium green | More activity than the lighter levels |
| Dark green | One of the higher-activity days in the displayed range |
| Week columns | Each column represents a week; days run vertically |

**What can count:** GitHub's contribution calendar can include eligible commits, pull requests, issues and pull-request reviews. It is therefore a contribution map, not a pure commit counter. Activity is subject to GitHub's contribution rules and attribution (for example, commits generally need to be associated with the account).

**Visibility note:** private-repository contributions appear only when the account's contribution-visibility setting allows them to be shown. The map does not expose private repository names or code. A quiet day is not necessarily a day without engineering work; work outside GitHub and activity that does not meet GitHub's contribution criteria will not appear.

**Explore:** [Full GitHub contribution activity](https://github.com/CodesbyFebin) · [Contribution graph documentation](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/managing-contribution-settings-on-your-profile/viewing-contributions-on-your-profile)

---

## GitHub at a glance

<p align="center">
  <img height="165" src="https://github-readme-stats.vercel.app/api?username=CodesbyFebin&show_icons=true&hide_border=true&rank_icon=github&theme=transparent" alt="GitHub profile statistics" />
  <img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=CodesbyFebin&layout=compact&hide_border=true&theme=transparent&langs_count=8" alt="Most used languages" />
</p>

<p align="center">
  <img src="https://streak-stats.demolab.com?user=CodesbyFebin&hide_border=true&theme=transparent" alt="GitHub contribution streak" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=CodesbyFebin&hide_border=true&theme=github-compact" alt="GitHub contribution activity graph" />
</p>

---

## Writing & contact

- **Portfolio:** [codesbyfebin.github.io](https://codesbyfebin.github.io/)
- **Project index:** [Browse projects](https://codesbyfebin.github.io/portfolio.html)
- **Build notes:** [DEV Community](https://dev.to/codesbyfebin)
- **Professional profile:** [LinkedIn](https://www.linkedin.com/in/codes-by-febin/)
- **Research identity:** [ORCID](https://orcid.org/0009-0002-8123-1531)
- **Updates:** [Bluesky](https://bsky.app/profile/codesbyfebin.bsky.social)

For collaboration, start with the relevant repository, its issues and pull requests. For AI-assisted work, read the repository's `AGENTS.md` and project instructions first. Verify important capability claims against source, tests, specifications and evidence.

<p align="center">
  <strong>PROOF &gt; PROMISES</strong><br/>
  BUILD · MEASURE · VERIFY · IMPROVE
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=CodesbyFebin&style=flat-square&color=blue" alt="Profile views" />
</p>
