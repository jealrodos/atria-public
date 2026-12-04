<p align="center"><img src="assets/branding/atria-banner.svg" alt="Atria — a shared identity for everyday apps" width="100%"></p>

# Atria | Self-hosted infrastructure

**A single-node Linux homelab designed as an integrated, observable and maintainable service platform.**

[![Documentation checks](https://github.com/jealrodos/atria-public/actions/workflows/docs.yml/badge.svg)](https://github.com/jealrodos/atria-public/actions/workflows/docs.yml)

Atria explores how a modest repurposed laptop can support a broad personal service portfolio without the complexity of a cluster. The project combines container orchestration at the single-host level, native Linux services, controlled remote access, persistent storage, monitoring and recovery workflows. Custom applications and established open-source tools share a consistent identity while retaining their own data and responsibilities.

This is the public architecture and engineering case study, not a deployment bundle or a live status dashboard. It reflects the November inventory with the native HA climate consolidation updated on 3 December 2026.

| Physical host | Compute | Memory | Operating system | Service catalog |
| :--- | :--- | :--- | :--- | :--- |
| 1 repurposed laptop | Intel Celeron 1037U · 2 logical CPUs | ~7.1 GiB usable | Ubuntu 26.04 LTS | 30 logical entries · 8 domains |

## Platform architecture

[![Server deployment topology](assets/diagrams/server-topology.svg)](assets/diagrams/server-topology.svg)

Docker and Compose manage independent application stacks; systemd services and timers run host-level telemetry, maintenance and reporting. Separate stack networks and persistent state provide logical boundaries, while the physical host remains a shared failure domain. Selected remote access uses an outbound Cloudflare Tunnel; local access has a distinct network and authentication path.

| Engineering area | Design | Technical reference |
| --- | --- | --- |
| Compute & runtime | Linux, Docker/Compose, native Python and systemd | [Infrastructure](docs/infrastructure.md) |
| Network & identity | Bridge, host and dedicated networks; selected tunnel and edge identity policies | [Networking](docs/networking.md) |
| Data & persistence | ext4, bind mounts, volumes, SQLite, PostgreSQL, MariaDB and caches | [Storage & recovery](docs/storage-and-recovery.md) |
| Observability | Beszel, Uptime Kuma, Dozzle, status adapters and Telegram reporting | [Monitoring](docs/observability.md) |
| Lifecycle | Git revisions, artifact identity, targeted verification and rollback | [Operations](docs/operations.md) |
| Service portfolio | Upstream stacks, custom web apps and host tools | [Service catalog](docs/service-catalog.md) |

## Service landscape

[![Catalog composition across eight service domains](assets/charts/service-landscape.svg)](assets/charts/service-landscape.svg)

The 30 entries count logical services and grouped host tools, **not running containers**. Supporting databases, caches and workers are counted with their owning stacks. The separate application collection contains seven interfaces, four custom and three upstream integrations, including a Windows client outside the server lifecycle.

## Three architectural decisions worth highlighting

- **Right-sized deployment:** one Docker host plus native systemd units instead of a distributed platform. Simplicity and hardware reuse are gained at the cost of a shared failure domain.
- **Autonomous service boundaries:** dedicated state and application responsibilities; the portal navigates, Home Assistant owns automation, and Actual Budget owns the ledger.
- **Observable and recoverable by design:** distinguish resource metrics, endpoint health, data freshness, release evidence and backup outcomes. Two application SQLite restore paths are documented as verified; full-platform recovery is not yet demonstrated.

See the [decision records](docs/decisions.md) for rationale and trade-offs, and the [engineering roadmap](docs/roadmap.md) for clearly identified proposals.

## Engineering in practice

| Case study | What it demonstrates |
| --- | --- |
| [Access and trust boundaries](docs/networking.md) | Different ingress routes, network scope, identity and administrative authority |
| [State and recovery](docs/storage-and-recovery.md) | Persistent data ownership, application-consistent snapshots and explicit exclusions |
| [Operational signals](docs/observability.md) | Host and container metrics, endpoint monitoring, log inspection and update reporting |
| [Native HA climate](docs/architecture.md) | One automation authority, persistent deadlines, explicit commissioning, native history and incident recovery |
| [FamilyHub](docs/data-flows.md) | Reviewed imports and controlled integration with budgeting rather than unreviewed mutation |

## Explore the project

- [Portfolio website source](index.html) — static, infrastructure-first overview, service catalog and diagram gallery; see [publishing instructions](docs/portfolio-site.md) to enable GitHub Pages.
- [System architecture](docs/architecture.md) · [Application collection](docs/applications.md) · [Data flows](docs/data-flows.md)
- [Design system](docs/design-system.md) · [Charts and diagrams](docs/visuals.md) · [Publication policy](docs/publication.md)
- Public application source: [BeachWatch](https://github.com/jealrodos/beach-dashboard) and [Desktop Launcher](https://github.com/jealrodos/desktop-launcher). Other authored applications and deployment configuration are maintained separately.

## Scope and limitations

Atria is a personal, single-host platform, not a high-availability deployment. Its selected-state mirror synchronizes deletions, excludes bulk payloads and does not establish versioned off-site recovery. Full router and account-side identity policy, live performance, and every database restore have not been independently established by this public documentation.

The project is AI-assisted: engineering choices, integration and operational responsibilities are represented here alongside the documented implementation. No production addresses, household records, credentials, raw inventory or real screenshots are included. Upstream projects retain their authorship; see [third-party notices](THIRD_PARTY_NOTICES.md).

Every detailed diagram retains its [editable Mermaid source](diagrams/) and [SVG/PNG exports](assets/diagrams/). Catalog counts are maintained in [structured data](data/). Run the documented [publication checks](docs/publication.md) before publishing changes.
