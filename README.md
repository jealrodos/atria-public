<p align="center"><img src="assets/branding/atria-banner.svg" alt="a t r i a — a shared identity for everyday apps" width="100%"></p>

[![Documentation checks](https://github.com/jealrodos/atria-public/actions/workflows/docs.yml/badge.svg)](https://github.com/jealrodos/atria-public/actions/workflows/docs.yml)

Atria brings everyday home tools together through a shared identity and a small
set of focused applications. It combines original applications with established
open-source services: a portal, family planning, a home dashboard, beach
conditions, climate planning, automation, budgeting and a Windows launcher.

This repository is the **public project and server architecture guide**. It
documents the Linux host, Docker stacks, native services, network paths,
persistent storage, backup coverage and operating model behind the interfaces.
It also includes application architecture, brand specifications and shareable
diagrams. Deployment labels are generalized so the guide can be shared.

## Start here

| Read | What it explains |
| --- | --- |
| [Server infrastructure](docs/infrastructure.md) | Host platform, deployment topology and shared dependencies |
| [Service catalog](docs/service-catalog.md) | Application, media, storage, networking and administration stacks |
| [Networking and access](docs/networking.md) | LAN traffic, Cloudflare Tunnel, service networks and access boundaries |
| [Storage and recovery](docs/storage-and-recovery.md) | Data ownership, storage tiers, mirror coverage and recovery limits |
| [Monitoring and notifications](docs/observability.md) | Metrics, uptime checks, logs, update reports and scheduled jobs |
| [Architecture](docs/architecture.md) | System context, application boundaries and integrations |
| [Applications](docs/applications.md) | The eight interfaces, their responsibilities and source availability |
| [Data flows](docs/data-flows.md) | Status reads, device actions and reviewed imports |
| [Operations](docs/operations.md) | Release identity, persistent state and recovery |
| [Design system](docs/design-system.md) | Rune, typography, colors and application icons |
| [Charts and diagrams](docs/visuals.md) | SVG/PNG downloads and editable Mermaid sources |
| [Publication policy](docs/publication.md) | How this repository stays suitable for sharing |

## The server at a glance

![Server deployment topology](assets/diagrams/server-topology.svg)

The documented deployment uses a repurposed x86-64 laptop running Ubuntu LTS.
Docker hosts the application stacks; systemd runs the small host adapters,
backup jobs and notification services. Local storage separates application
state, large libraries and a selected-state backup mirror. Cloudflare Tunnel
provides a remote access path, alongside local network access.

See the [infrastructure guide](docs/infrastructure.md) for the hardware profile,
service topology and consequences of sharing one host.

## The applications at a glance

![Logical system context](assets/diagrams/system-context.svg)

The portal provides navigation and selected status widgets. Each application
owns its own behavior and data. Home Assistant remains the automation platform;
Actual Budget remains the budgeting system. Shared branding connects the
interfaces while the services keep their own responsibilities.

## The application collection

| Interface | Role | Implementation |
| --- | --- | --- |
| **homepage** | Service portal, status widgets and app directory | Upstream Homepage with Atria customization |
| **familyhub** | Plans, recurring tasks, groceries and reviewed finance workflows | Custom web application |
| **homedashboard** | Quick home status and explicit device controls | Custom web application |
| **climatecontrol** | Room comfort, environmental history and climate decisions | Custom web application |
| **beachwatch** | Weather, tide, wind and water-condition aggregation | Custom web application |
| **homeassistant** | Automation, devices and energy views | Upstream Home Assistant with themed resources |
| **actualbudget** | Budgeting and financial records | Upstream Actual Budget with an appearance layer |
| **desktoplauncher** | Local Windows shortcuts and application launching | Custom native Windows application |

## Project profile

![Application profile: seven browser interfaces and one Windows interface; five custom applications and three upstream integrations](assets/charts/application-profile.svg)

These counts describe the eight interfaces listed above. They are catalog
counts, independent of any live server inventory or household activity.

## Available source

- [BeachWatch](https://github.com/jealrodos/beach-dashboard): portable application source and deployment examples.
- [Desktop Launcher](https://github.com/jealrodos/desktop-launcher): Windows application source and setup.

The remaining authored applications and deployment configuration are maintained
separately. This documentation repository can be read and shared on its own.
Upstream projects retain their own authorship, software and branding.

## Using the documentation

Share this repository or link directly to a guide. Every architecture diagram
has an editable [Mermaid source](diagrams/), a [standalone SVG](assets/diagrams/)
and a PNG export. Chart data is in [the application catalog](data/applications.json).
See [rebuilding the visuals](docs/visuals.md#rebuilding-the-visuals) for the tools.
The [server service catalog](data/services.json) also feeds a separate
[service landscape chart](assets/charts/service-landscape.svg).

The project was developed with AI-assisted tooling. Documentation summarizes
the design and its boundaries; it is not an export of a running installation.

See [third-party notices](THIRD_PARTY_NOTICES.md) for the included font and
references to upstream projects.
