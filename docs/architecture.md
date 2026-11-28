# Architecture

Atria is a collection of applications with a shared visual identity. The
architecture gives each application a narrow role, connects services through
defined APIs, and separates deployable code from persistent application state.

The diagrams below are logical models. A node represents a responsibility or
service, rather than a physical machine, address or exact container inventory.
The [server infrastructure guide](infrastructure.md) places these application
boundaries within the host, networking, storage and operating platform.

## System context

![System context](../assets/diagrams/system-context.svg)

People reach the web interfaces from a browser. A portal links to the applications
and displays selected readings. The Windows launcher serves a separate local
purpose: opening the user's shortcuts and applications.

Automation, budgeting and environmental information are distinct integration
domains. Atria's custom tools consume those services without taking over the
upstream systems' responsibilities.

## Application and service boundaries

![Application architecture](../assets/diagrams/application-architecture.svg)

| Boundary | Responsibilities |
| --- | --- |
| Web interfaces | Present state, collect deliberate actions and expose the app directory |
| Custom application services | Validate requests, apply application rules, coordinate integrations and return responses |
| Background work | Process longer import jobs independently of an open browser tab |
| Upstream systems | Own automation state, budgeting behavior and their native application interfaces |
| Persistent stores | Retain application records and private integration state across releases |
| External providers | Supply environmental information or optional authorized imports |

FamilyHub uses a Python/Flask service, SQLite persistence and a separate worker
for optional import processing. Home Dashboard uses a Python/Flask service to
present home readings and translate deliberate controls into defined automation
actions. BeachWatch aggregates several environmental sources and uses a process
cache to reduce repeated collection.

Homepage, Home Assistant and Actual Budget remain upstream applications. Atria
adds configuration, themes, icons and selected frontend resources around them.
The Windows launcher uses Python/Tk and operating-system integration.

## Climate decision boundaries

![Climate decision architecture](../assets/diagrams/climate-control.svg)

ClimateControl is a separate application with a worker and its own SQLite state.
HomeDashboard can expose an entry point and proxy route into that application.
Its sensor history, schedules and routines belong to the climate service.

The model distinguishes measurements, comfort demands, the selected effective
request, command intent and confirmed device feedback. A central arbiter resolves
overlapping demands. Execution passes through a separate commissioning/capability
boundary; simulated data cannot authorize real commands. Predictions and adaptive
estimates depend on valid observations. This diagram contains no real room
configuration or equipment mapping.

## Status adapters

Some portal readings are supplied by small service adapters. These translate
the output of a provider or application into a compact response for a widget.
Power and tariff readings can share a tile while retaining independent data
sources and refresh intervals.

Adapters are represented as one logical group in this documentation. Their
individual endpoints and deployment bindings are installation details.

## Trust boundaries

![Trust boundaries](../assets/diagrams/trust-boundaries.svg)

An ingress or identity layer can protect selected routes. Upstream applications
retain their native authentication where configured. The browser-facing portal
does not confer access to a target service simply by linking to it.

Server-side integrations receive credentials from private runtime configuration.
Browser controls submit defined actions; the service chooses the corresponding
upstream operation. This is a design boundary that must be maintained when new
actions or routes are added.

Shared artwork forms a separate category from private application data. A
deployment may expose a dedicated static artwork path for favicon and home-screen
retrieval while continuing to protect application routes and APIs.

## Design choices

- **Focused applications:** individual services can evolve without making the portal a single application backend.
- **Established upstream systems:** automation and budgeting retain their native models and capabilities.
- **Shared assets:** the same palette, wordmark and icon sources reach independent web and native interfaces.
- **Explicit persistence:** records and integration state survive application image replacement.
- **Traceable releases:** source revisions, artifacts and operating receipts provide different pieces of deployment evidence.

The [data-flow guide](data-flows.md) follows requests through these boundaries.
The [operations guide](operations.md) describes the release and recovery model.
