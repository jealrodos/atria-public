# Server infrastructure

Atria runs on one Linux server with a mix of Docker stacks and native systemd
services. The web applications are one part of a broader home-server platform
covering automation, files, photos, media, networking and operations.

This guide is based on the private infrastructure inventory collected on
26 November 2026 and the documented ClimateControl addition on 28 November 2026.
It records the design without publishing the installation's addresses,
account details, device bindings or live workload measurements.

## Host platform

| Layer | Documented platform | Architectural consequence |
| --- | --- | --- |
| Hardware | Repurposed x86-64 laptop; Intel Celeron 1037U; two logical CPUs | Application services and background work share a modest CPU budget |
| Memory | Approximately 7.1 GiB usable RAM reported by Linux | Database, indexing and machine-learning workloads compete with interactive services |
| Operating system | Ubuntu 26.04 LTS | Docker and native systemd units share the Linux host |
| Container runtime | Docker, with Compose-managed application stacks and some separately managed containers | Images, networks, mounts and restart policies belong to each deployment |
| Native runtime | Python services, shell tools and systemd services/timers | Host telemetry and scheduled maintenance can run without a permanent helper container |
| Storage | ext4 system storage, separate external library filesystems and a dedicated mirror filesystem | Application state and bulk libraries have different backup coverage |
| Windows client | DesktopLauncher is installed independently on Windows | Its pins, preferences and installation state are outside the Linux server lifecycle |

The documentation describes a single Docker host. It does not describe a
hypervisor cluster, a Kubernetes deployment or automatic failover.

## Deployment topology

![Server deployment topology](../assets/diagrams/server-topology.svg)

Docker stacks contain both end-user services and supporting databases, caches
and workers. The portal links to services and requests selected telemetry;
opening a portal link reaches the target service's own route and access checks.

The host also runs adapters for tariff periods, drive health, media/music
totals and backup status. A separate container translates tunnel metrics.
Scheduled jobs handle the selected-state mirror, health transitions, digests
and application summaries. These are operating services, separate from the
web interface containers.

## Service domains

![Documented server service groups](../assets/charts/service-landscape.svg)

| Domain | Main responsibilities |
| --- | --- |
| Atria interfaces | Portal, family planning, home controls, climate and beach conditions |
| Automation and finance | Home Assistant and Actual Budget retain their native data models |
| Knowledge and files | References, notes, photos, managed libraries and synchronization |
| Media playback | Video and music playback from persistent libraries |
| Media automation | Indexer coordination, library organization and download transport |
| Network and access | Tunnel ingress, DNS filtering, device discovery and remote desktop |
| Operations | Metrics, endpoint monitoring, logs, stack management and updates |
| Host tools | Status adapters, selected-state backup and scheduled notifications |

The chart counts entries in the public service catalog. A stack can include
multiple containers; a host-tool entry can group related native units. These
counts are independent of the number of currently running containers.

## Shared dependencies and failure domains

All server workloads depend on the host, Docker where applicable, and the
filesystems holding their state. A host outage affects the services together.
Separate Compose networks and containers provide service boundaries while
sharing that physical failure domain.

HomeDashboard and ClimateControl depend on Home Assistant for real device
state and execution. Their own user interfaces and stored preferences do not
replace the automation platform. Remote tunnel access additionally depends on
outbound connectivity and the edge service. LAN access follows a different
route but still depends on the host and local network services.

The selected-state mirror is attached to the same installation. Its separation
from primary application storage helps with selected recovery tasks; it does
not establish independent off-site recovery or service continuity.

## Reading the rest of the map

- [Service catalog](service-catalog.md): all documented service families and their supporting components.
- [Networking and access](networking.md): ingress, network modes and authorization boundaries.
- [Storage and recovery](storage-and-recovery.md): state placement, database consistency and exclusions.
- [Monitoring and notifications](observability.md): signals, reports and scheduled work.
- [Application architecture](architecture.md): API ownership and custom application internals.
- [Operations](operations.md): release identity, verification and rollback.

The router's complete forwarding configuration and account-side identity
policies are outside the collected host inventory. No diagram implies that
every service is Internet-accessible or protected by the same mechanism.
