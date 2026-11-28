# Server service catalog

This catalog covers the server platform behind Atria, including services that
do not receive Atria's visual customization. Product names identify the
software; container names, exact image tags, ports and configuration values
remain installation details.

The machine-readable [catalog](../data/services.json) groups related deployment
components into service entries. A database or worker is listed with its
owning stack. The separate [application collection](applications.md) describes
the branded interfaces, including the Windows client.

## Atria interfaces

| Service | Runtime and components | Responsibility |
| --- | --- | --- |
| HomePage | Upstream Homepage container with configuration and static assets | Navigation, selected widgets and the Atria app directory |
| FamilyHub | Flask/Gunicorn web container, background worker and SQLite state | Plans, maintenance, groceries and reviewed import/finance workflows |
| HomeDashboard | Flask web container and frontend resources | Compact home status, explicit controls and an entry route to ClimateControl |
| ClimateControl | Flask web container, Python worker and independent SQLite state | Environmental history, comfort demands, schedules and gated execution |
| BeachWatch | Web service with environmental collectors and process cache | Weather, marine, tide and water-condition aggregation |

## Automation and finance

| Service | Runtime and state | Relationship to Atria |
| --- | --- | --- |
| Home Assistant | Container with host networking; persistent configuration and recorder state | Owns device integrations, automation and energy data; exposes the automation API |
| Actual Budget | Upstream server container with persistent budget state | Owns the ledger and budgeting behavior; used by authorized FamilyHub workflows |

Themes and frontend resources customize appearance around these upstream
applications. Their authentication, data models and core functions remain
their own.

## Knowledge, files and photos

![Supporting content and remote-access stacks](../assets/diagrams/platform-dependencies.svg)

| Service | Supporting components | Persistent responsibility |
| --- | --- | --- |
| Karakeep | Meilisearch and a browser capture worker | Saved references, searchable content and capture state |
| Memos | Application container | Notes and attachments |
| Immich | PostgreSQL, Valkey and a machine-learning worker/model cache | Photo/video payloads and their metadata |
| Seafile | MariaDB, Redis and Caddy reverse proxy | Managed file-library payloads and metadata |
| Syncthing | Synchronization container | Synchronization configuration and selected external-drive payloads |

Database metadata and library files are distinct recovery inputs. Copying a
metadata database alone does not recover the associated photo or file library.
See the [coverage table](storage-and-recovery.md#backup-coverage).

## Media playback and automation

![Media pipeline](../assets/diagrams/media-pipeline.svg)

| Service | Responsibility |
| --- | --- |
| Plex | Movie/television library metadata and playback |
| Navidrome | Music library indexing and playback |
| Prowlarr | Indexer coordination for the media automation services |
| Radarr | Movie acquisition and organization |
| Sonarr | Television acquisition and organization |
| Lidarr | Music acquisition and organization |
| qBittorrent | Download transport and seeding |

The pipeline diagram describes coordination and shared storage roles. It does
not publish sources, credentials, library titles or individual transfers.
Player configuration and metadata have a different lifecycle from the large
media files on external storage.

## Networking and remote access

| Service | Components and responsibility |
| --- | --- |
| Cloudflare Tunnel | Containerized cloudflared connector maintaining outbound tunnel sessions |
| Pi-hole | Host-networked DNS/filtering service |
| WatchYourLAN | Host-networked local device-discovery service |
| Apache Guacamole | Web gateway, guacd protocol bridge and PostgreSQL configuration database |

Caddy belongs to the Seafile stack and is not modeled as a universal reverse
proxy for all services. Guacamole connects to configured remote targets; the
public documentation contains no target inventory.

## Operations tools

| Service | Role |
| --- | --- |
| Beszel and agent | Host/container telemetry and resource history |
| Uptime Kuma | Endpoint checks and status presentation |
| Dozzle | Container log inspection |
| Portainer | Container and stack administration |
| Watchtower | Scheduled image-update checks/updates and named outcome reports |

These tools observe or administer the platform. A health dashboard is separate
from a backup, and a status page is separate from access authorization.

## Host tools and scheduled work

| Group | Components | Execution model |
| --- | --- | --- |
| Status adapters | Tariff periods, drive health, media totals, music totals, mirror status and tunnel metrics | Small native Python services, plus a tunnel-metrics container |
| Selected-state mirror | Mirror program, scheduler, database snapshot preflight and status output | Host service/timer and short-lived maintenance work |
| Notifications and reports | Authenticated update-report relay, health transitions, backup failure hook, server digest, family summary and climate reports | Native Python service and systemd services/timers |

Git is also used on demand on the server for source retrieval; it is not a
permanent Git service container. Publishing is performed from the development
machine. Runtime credentials and data are managed separately from source.
