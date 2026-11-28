# Operations

Atria's operating model connects reviewed source with a specific release and
keeps persistent data separate from deployable application files.

## Release lifecycle

![Release lifecycle](../assets/diagrams/release-lifecycle.svg)

1. Review the intended source changes and select explicit files.
2. Commit and publish a source revision.
3. Build or package the application from that revision.
4. Supply private configuration at runtime and retain a rollback target.
5. Deploy the selected artifact or frontend resource.
6. Check health and the behavior affected by the change.
7. Record revision, artifact identity, result and rollback information privately.

Applications with templates or assets baked into images need a rebuilt image.
Mounted assets can follow their host-source release process. Upstream frontend
resources should use the application's supported resource registration mechanism
and versioned URLs.

FamilyHub also records a source digest in its release metadata. Associating that
digest with the Git revision connects the application release to source history.

## What the evidence means

| Evidence | Establishes |
| --- | --- |
| Git revision | The reviewed source snapshot |
| Image or package identity | The selected deployable artifact |
| Source-file audit | Whether mapped host files match the selected source |
| Health response | The service's defined availability checks |
| Targeted interface/API checks | Whether the affected behavior is visible and functioning |
| Private release receipt | The association between these observations and a rollback target |

A host-file audit and an image identity are different evidence. Code baked
inside an image needs artifact provenance or a check of the served behavior;
comparing host files alone does not inspect loaded application code.

## Persistent state and recovery

![State and recovery model](../assets/diagrams/state-and-recovery.svg)

Persistent application records, private configuration and integration state live
outside disposable application images. A selected-state mirror can cover
configuration and chosen data roots. Coverage, exclusions and retained history
are deployment decisions.

Application-consistent database exports or snapshots provide a stronger recovery
input than an uncontrolled copy of an active database. FamilyHub's release
workflow uses a SQLite backup step before switching the running release.

Recovery work should use an isolated destination, matching application versions
and representative read-only checks. The public diagram describes that process
without exposing backup locations, storage capacities or retention schedules.

## Signals and notifications

Service health, backup status and update outcomes can feed monitoring and
notifications. Operational messages should identify the affected component,
describe the result and preserve enough private detail for diagnosis.

Application reminders and operating alerts have different responsibilities.
Their recipients, delivery credentials, timing and live event history belong
to the installation.

The [monitoring guide](observability.md) maps the actual tools and signal paths.
The [storage guide](storage-and-recovery.md) records the selected-state mirror's
coverage and exclusions across the wider server platform.
