# Monitoring and notifications

The server combines upstream monitoring tools with small host services.
Resource metrics, endpoint checks, application behavior, backup state and
container-update results answer different operating questions.

## Signal paths

![Operations signal paths](../assets/diagrams/operations-signals.svg)

| Signal | Producer or tool | What it helps establish |
| --- | --- | --- |
| CPU, memory, filesystem and container history | Beszel and its agent | Resource trends and pressure |
| Endpoint availability | Uptime Kuma and defined health checks | Reachability and the endpoint's stated health contract |
| Container output | Dozzle and runtime logs | Application and container diagnostics |
| Drive health | Native drive-health adapter | Reported storage-device health information |
| Selected library totals | Native media/music adapters | Compact portal summaries |
| Tunnel state | Custom tunnel-metrics container | Connector-level statistics |
| Mirror outcome | Native mirror job and status service | Backup job success/failure and selected destination state |
| Named update outcomes | Watchtower report template and authenticated relay | Which monitored container changed or failed, with an error reason |
| Source/artifact identity | Git, release metadata and source audit | Which reviewed source and deployable artifact the release is associated with |

A process health response can pass while a provider is stale or an import is
failing. BeachWatch, for example, has separate service availability and upstream
data freshness concerns. An image identity and a host-source comparison also
provide different evidence.

## Native services and timers

| Job | Execution pattern | Purpose |
| --- | --- | --- |
| Selected-state mirror | Daily systemd timer with persistent scheduling | Synchronize the selected roots and publish status |
| Snapshot preflight | Runs before the mirror where configured | Produce a consistent climate database snapshot |
| Health transitions | Frequent scheduled check | Report alert/recovery transitions for containers, disks and backup state |
| Server digest | Daily scheduled report | Summarize infrastructure, backup and update status |
| Family summary | Weekly scheduled report | Read upcoming application plans and reminders |
| Climate reports | Separate reporting timer and delivery gate | Summarize the climate application's observations when enabled |
| Backup failure hook | Mirror service failure trigger | Deliver a failure event without waiting for the next digest |
| Watchtower cycle | Container's own schedule | Check/update its configured workload set and emit a named report |

Exact schedules, recipients and event history remain private. The climate
reporting path and live device execution have independent enablement gates;
their existence in the design does not imply they are enabled.

## Notification delivery

The native notification service accepts authenticated update reports, keeps
private report history and sends authorized Telegram messages. Bot credentials
and recipients are supplied through private runtime configuration. Scheduled
delivery is gated separately from preview/dry-run behavior.

Family summaries read application records for presentation; they do not change
tasks. Infrastructure alerts describe component state. Keeping these concerns
separate makes a report's source and purpose clear.

## Updates and operating evidence

Watchtower handles the workload set configured for its scheduled cycle. It
does not represent the release mechanism for every authored app. Authored
services follow the [reviewed-source release process](operations.md), including
artifact identity, targeted checks and a retained rollback target.

An available image update, an attempted update, a successful replacement and
an application health result are distinct events. Named reports preserve that
distinction; an aggregate failure count alone cannot identify the failed
component.
