# Architecture decision records

Retrospective records inferred from the documented implementation (26–28 November 2026). They explain architectural trade-offs rather than claiming that every alternative was formally evaluated at the time. Confirm the rationale before treating these as historical decision minutes.

| ID | Documented design | Status |
| --- | --- | --- |
| ADR-01 | Single Linux host, Docker and systemd | Implemented pattern |
| ADR-02 | Independent service and state ownership | Implemented pattern |
| ADR-03 | Selected outbound tunnel and separate access boundaries | Implemented pattern; policy coverage not audited |
| ADR-04 | Separate persistent state from releases | Implemented pattern; recovery coverage partial |
| ADR-05 | Layered monitoring and controlled release | Implemented pattern |
| ADR-06 | Separate public architecture from private configuration | Implemented pattern |

## ADR-01 · Right-size the runtime

**Context:** modest dual-core hardware and ~7.1 GiB usable RAM, with heterogeneous workloads.

**Design:** Docker/Compose for service stacks, systemd for host-native adapters and jobs. No hypervisor or cluster is described.

**Alternative considered here:** a multi-node orchestrator or VM per workload could provide stronger placement/isolation, but would introduce resource and operational overhead.

**Consequences:** fewer moving parts, straightforward deployment boundaries, shared compute and one physical failure domain. Resource contention and maintenance interruptions remain platform-wide concerns.

**Evidence:** [infrastructure](infrastructure.md), [service catalog](service-catalog.md).

## ADR-02 · Preserve service autonomy

**Context:** a unified experience spans custom tools and upstream systems.

**Design:** navigation and shared styling do not create a single application backend. Each service retains its own behavior and persistent state; Home Assistant and Actual Budget retain their native authority.

**Alternative considered here:** a shared database or monolith could simplify some cross-app queries but would couple schemas, releases and failure modes.

**Consequences:** independent evolution and smaller integration contracts; multiple state stores and dependencies require deliberate monitoring and recovery.

**Evidence:** [architecture](architecture.md), [data flows](data-flows.md).

## ADR-03 · Separate reachability from authority

**Context:** services need local access and selected remote access without making the portal an authorization mechanism.

**Design:** outbound Cloudflare Tunnel, selected edge identity policies, stack/host networks and native application authentication where configured.

**Alternative considered here:** universal public port forwarding or a single shared application login would change the exposure and trust model.

**Consequences:** multiple access paths can be managed separately; LAN bindings and host-network services require their own review. Full router and edge policy coverage is not established by this inventory.

**Evidence:** [networking](networking.md).

## ADR-04 · Distinguish application state, bulk payloads and recovery

**Context:** application records, database metadata and large libraries have different lifecycles and recovery needs.

**Design:** ext4 filesystems, bind mounts and volumes; selected-state mirror with application-consistent SQLite snapshots for documented applications.

**Alternative considered here:** treating image exports or a synchronized filesystem mirror as a complete backup would leave data consistency and retention unaddressed.

**Consequences:** images can be replaced without inherently removing state, but excluded payloads, mirrored deletions and non-independent recovery remain material risks.

**Evidence:** [storage and recovery](storage-and-recovery.md).

## ADR-05 · Keep operational signals distinct

**Context:** reachability, resource saturation, update success and recoverability answer different questions.

**Design:** use Beszel, Uptime Kuma, Dozzle, host status services and named update reports; custom application releases link revisions to artifacts and verification.

**Alternative considered here:** a single dashboard or unattended updater alone cannot provide end-to-end operational evidence.

**Consequences:** stronger diagnostic context and release traceability; alert coverage, freshness thresholds and restore exercises need ongoing review.

**Evidence:** [observability](observability.md), [operations](operations.md).

## ADR-06 · Publish the architecture, not the installation

**Context:** public portfolio readers need evidence of design without disclosure of household information or operational secrets.

**Design:** curated public catalog, logical diagrams, separate private deployment configuration and automated documentation checks.

**Alternative considered here:** publishing deployment dumps would improve reproducibility at unacceptable privacy and exposure cost.

**Consequences:** the documentation is shareable but not directly deployable; maintain traceability and review artifacts before each publication.

**Evidence:** [publication policy](publication.md), [visuals](visuals.md).
