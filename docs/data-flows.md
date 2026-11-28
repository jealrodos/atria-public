# Data flows

Applications connect through a few recurring patterns: reading status, performing
a deliberate action and processing imported material for review.

## Reading home status

1. A browser loads a portal widget or HomeDashboard view.
2. The corresponding service reads an automation API or a status adapter.
3. The service returns the fields needed by the interface.
4. The browser refreshes those readings at the configured interval.

Credentials stay with the service-side integration. Widgets can retain separate
sources and polling intervals even when displayed together.

## Device actions

1. A user activates a defined control.
2. The dashboard service resolves that action to an allowed operation.
3. The service calls the automation API with its runtime credential.
4. The interface reports the result and refreshes state.

The portal's navigation role is separate from this control path. Adding a link
or displaying a state does not create a new device action.

## Import and review

![Import and review sequence](../assets/diagrams/import-review.svg)

Optional authorized imports are processed by a background worker. Extracted
information enters application review/state. The user reviews the proposed
records before an approved application operation is applied.

The diagram intentionally groups provider-specific steps. It contains no
account identifiers, receipt content, transaction examples or mailbox details.
Integration authorization and retry state are private runtime material.

## Environmental aggregation

BeachWatch requests weather and marine information and coordinates additional
source-specific collectors. The service combines the results for configured
locations and caches successful dashboard data within the process.

Collection can produce complete results, partial results or an upstream error.
Consumers should preserve source/error information and distinguish service
liveness from the freshness of environmental observations.

The public [BeachWatch repository](https://github.com/jealrodos/beach-dashboard)
documents provider behavior, configuration and fixture-based tests.

## Shared branding

![Branding distribution](../assets/diagrams/branding-distribution.svg)

Canonical colors, font files and vector geometry feed application-specific
bundles. Native title marks, service-tile marks and installable icons have
different presentation requirements:

- Header and service-tile marks use transparent artwork.
- Service-tile marks use a tight frame to fill the icon area.
- Installable icons use a consistent opaque background and dedicated manifests.

Versioned artwork references allow clients to pick up changed assets. A static
artwork mirror can support icon retrieval across an access gateway without
changing authentication for application data.
