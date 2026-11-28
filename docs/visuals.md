# Charts and diagrams

Every architecture visual includes its editable Mermaid source and standalone
SVG/PNG exports. The exports use the Atria palette and can be opened without a
Mermaid renderer.

| Visual | SVG | PNG | Source |
| --- | --- | --- | --- |
| Server deployment topology | [SVG](../assets/diagrams/server-topology.svg) | [PNG](../assets/diagrams/server-topology.png) | [Mermaid](../diagrams/server-topology.mmd) |
| Network request paths | [SVG](../assets/diagrams/network-paths.svg) | [PNG](../assets/diagrams/network-paths.png) | [Mermaid](../diagrams/network-paths.mmd) |
| Supporting platform stacks | [SVG](../assets/diagrams/platform-dependencies.svg) | [PNG](../assets/diagrams/platform-dependencies.png) | [Mermaid](../diagrams/platform-dependencies.mmd) |
| Media pipeline | [SVG](../assets/diagrams/media-pipeline.svg) | [PNG](../assets/diagrams/media-pipeline.png) | [Mermaid](../diagrams/media-pipeline.mmd) |
| Storage topology | [SVG](../assets/diagrams/storage-topology.svg) | [PNG](../assets/diagrams/storage-topology.png) | [Mermaid](../diagrams/storage-topology.mmd) |
| Operations signals | [SVG](../assets/diagrams/operations-signals.svg) | [PNG](../assets/diagrams/operations-signals.png) | [Mermaid](../diagrams/operations-signals.mmd) |
| System context | [SVG](../assets/diagrams/system-context.svg) | [PNG](../assets/diagrams/system-context.png) | [Mermaid](../diagrams/system-context.mmd) |
| Application architecture | [SVG](../assets/diagrams/application-architecture.svg) | [PNG](../assets/diagrams/application-architecture.png) | [Mermaid](../diagrams/application-architecture.mmd) |
| Trust boundaries | [SVG](../assets/diagrams/trust-boundaries.svg) | [PNG](../assets/diagrams/trust-boundaries.png) | [Mermaid](../diagrams/trust-boundaries.mmd) |
| Climate decisions | [SVG](../assets/diagrams/climate-control.svg) | [PNG](../assets/diagrams/climate-control.png) | [Mermaid](../diagrams/climate-control.mmd) |
| Import and review | [SVG](../assets/diagrams/import-review.svg) | [PNG](../assets/diagrams/import-review.png) | [Mermaid](../diagrams/import-review.mmd) |
| Release lifecycle | [SVG](../assets/diagrams/release-lifecycle.svg) | [PNG](../assets/diagrams/release-lifecycle.png) | [Mermaid](../diagrams/release-lifecycle.mmd) |
| State and recovery | [SVG](../assets/diagrams/state-and-recovery.svg) | [PNG](../assets/diagrams/state-and-recovery.png) | [Mermaid](../diagrams/state-and-recovery.mmd) |
| Branding distribution | [SVG](../assets/diagrams/branding-distribution.svg) | [PNG](../assets/diagrams/branding-distribution.png) | [Mermaid](../diagrams/branding-distribution.mmd) |
| Application profile charts | [SVG](../assets/charts/application-profile.svg) | [PNG](../assets/charts/application-profile.png) | [Data](../data/applications.json) |
| Server service landscape | [SVG](../assets/charts/service-landscape.svg) | [PNG](../assets/charts/service-landscape.png) | [Data](../data/services.json) |

## Architecture gallery

![Server deployment topology](../assets/diagrams/server-topology.svg)

![Storage topology](../assets/diagrams/storage-topology.svg)

![Application architecture](../assets/diagrams/application-architecture.svg)

## Rebuilding the visuals

Use Python 3.13 or newer and an installed Chrome/Chromium-family browser:

```sh
python -m venv .venv
# Activate the environment using your platform's usual command.
python -m pip install -r requirements-docs.txt
python tools/generate_visuals.py
python tools/render_diagrams.py
python tools/validate_docs.py
```

`generate_visuals.py` builds the brand banner, two-panel application chart and
server service-landscape chart.
`render_diagrams.py` downloads a pinned Mermaid distribution into a temporary
directory, checks its package integrity, uses an isolated headless browser and
exports SVG/PNG files. Set `ATRIA_DOCS_BROWSER` to a browser executable when it
cannot be discovered automatically.

The renderer uses Mermaid 11.12.2 and common flowchart/sequence syntax.
[GitHub supports Mermaid code blocks](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams),
so the source can also be pasted into a Markdown `mermaid` fence.

## Chart data

The application chart's two panels count delivery surfaces and implementation ownership for the
eight catalog entries. They are generated from explicit categorical data, with
no measurements from a running server.

Add or remove a catalog entry before regenerating the chart. Keep the
[application guide](applications.md) and chart caption aligned with the scope.

The server chart counts the service entries in each group of
[the public service catalog](../data/services.json). Stack dependencies are
grouped under their service, and related host units are grouped by purpose.
This is a view of the documented service landscape, rather than a live
container count, capacity chart or availability report.
