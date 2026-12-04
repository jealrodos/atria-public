# Storage and recovery

The server uses persistent bind mounts and Docker volumes on local ext4
filesystems. Deployable source, images, application records, credentials and
large libraries have different owners and recovery needs.

## Storage topology

![Storage topology](../assets/diagrams/storage-topology.svg)

| Storage role | Contents | Lifecycle |
| --- | --- | --- |
| System/application storage | OS, source releases, Compose configuration, bind-mounted app state and Docker volumes | Shared by the host and application stacks |
| External library storage | Media libraries, downloads and selected device synchronization payloads | Large persistent files, separate from application images |
| Dedicated mirror storage | Selected configuration/state mirror and consistent database snapshots where provided | Synchronized destination with deletion enabled |
| Windows client storage | DesktopLauncher installation, shortcuts, pins and preferences | Managed independently from server storage |

Device identifiers, mount paths, capacities and live usage are maintained in
the private operating map. The public topology preserves the relationships
without publishing those installation details.

## Data ownership

| Application or stack | State that must survive a redeployment |
| --- | --- |
| FamilyHub | SQLite records, reviewed document state and signing/integration material |
| Home Assistant | Configuration, integration state, credentials, climate helpers/deadlines and Recorder data |
| Retired ClimateControl archive | Original database, source and configuration retained for rollback; never imported into Recorder |
| Actual Budget | Server and budget state |
| Immich | PostgreSQL metadata, photo/video files and related application state |
| Seafile | Managed library blocks/configuration plus separate MariaDB metadata |
| Karakeep and Memos | Saved records, attachments and associated indexes/capture state |
| Plex and Navidrome | Player configuration and library metadata, alongside the media files |
| Syncthing | Synchronization configuration and synchronized payloads |
| Guacamole and operations tools | Their configuration databases, monitoring state and administration state |

Removing or rebuilding an application image must not implicitly remove these
stores. Recovery also needs compatible application versions and the private
configuration required to read protected state.

## Backup coverage

The existing backup is a **selected-state mirror**. The public map records its
actual coverage and limitations rather than assuming that every mounted file
is backed up.

| Data class | Existing mirror coverage | Recovery qualification |
| --- | --- | --- |
| Selected host configuration, source and deployment definitions | Included | Credentials remain private even when covered by a private backup |
| Selected Docker volumes and application-state roots | Included | Copying a live database directory alone does not establish consistency |
| FamilyHub SQLite | Online snapshot and isolated restore verified | Application health/bootstrap checked with the required private keys preserved |
| Retired ClimateControl SQLite | Verified consistent migration snapshots retained | Historical isolated application restore was verified; no active snapshot hook remains |
| Home Assistant configuration/state | Included, with a consistent migration Recorder snapshot and integrity check | Integrity is verified; a whole-platform restore is not established |
| Other live PostgreSQL, MariaDB and application databases | Files within selected roots are mirrored | Equivalent consistent exports and isolated restores have not been established for every service |
| Seafile shared payload tree | Excluded, including configuration inside that shared tree | Separate database/deployment files are covered; library recovery is incomplete from this mirror alone |
| Immich photo/video payload tree | Excluded | Covered metadata cannot reconstruct missing original files |
| External media and synchronized device payloads | Outside the selected source roots | A separate backup policy would be required |
| Docker images, full OS filesystem and general logs | Outside this mirror's scope | Rebuild/reinstall inputs are separate from selected-state restoration |

The mirror synchronizes deletions. It does not provide versioned history,
bare-metal recovery, or a documented independent off-site copy. A second
filesystem on the same installation shares some failure risks with the host.

## Consistency and restoration

Use database-supported backup procedures for active stores. SQLite's online
backup mechanism can create a consistent snapshot while the app runs.
PostgreSQL and MariaDB need their supported dump/snapshot approach or another
documented consistency procedure.

A useful recovery exercise restores into an isolated destination, preserves
production data, uses compatible application versions and disables unintended
external actions. Integrity checks, health responses and representative reads
then test the recovered application. Passing one application's restore does
not establish recovery for every database on the server.

Before a production cutover, retain a fresh copy and a compatible rollback
target. A code rollback alone may be insufficient after a schema migration.
The [release guide](operations.md) explains the associated source/artifact record.
