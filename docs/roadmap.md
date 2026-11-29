# Engineering roadmap

Proposed next steps, not implemented capabilities or committed delivery dates. Priority reflects architectural risk rather than feature count.

| Priority | Proposal | Evidence of completion |
| --- | --- | --- |
| P1 | Versioned, independent backup copies for critical state and irreplaceable payloads | Encrypted independent copy; documented retention; deletion recovery tested |
| P1 | Database-consistent backup and isolated restoration for remaining critical stores | Representative restore for PostgreSQL, MariaDB and other stores, with compatible versions and payloads |
| P1 | Review local and remote reachability and administrative authority | Private route/access matrix; explicit review of host networking, published bindings, identity policy and privileged interfaces |
| P2 | Define recovery time and recovery point objectives per service tier | Owner-approved targets and recorded restore exercises compared with targets |
| P2 | Measure capacity and contention | Private baseline for CPU, RAM, disk throughput and workload peaks; resource thresholds based on observations |
| P2 | Harden autonomous device execution | Verified hardware suitability, stale sensor rejection, independent safeguards, maximum runtime and safe shutdown tests |
| P3 | Detect documentation drift | Sanitized catalog comparison against private deployment inventory; reviewed diffs without publishing raw inventory |
| P3 | Review update and dependency policy | Documented pinned/automatic update choices, rollback paths and health verification per workload |

## Recovery priorities

Start with irreplaceable household data and application records, then configuration and deployment definitions, then replaceable media. Separate metadata restoration from payload restoration. Define recovery objectives before choosing retention schedules or buying additional infrastructure.

## Success criteria

The next architecture review should establish what survives deletion, disk failure and host loss; which services can be restored independently; and what evidence exists for those claims. A green endpoint or successful mirror run alone is insufficient.

Current limitations and evidence are recorded in [storage and recovery](storage-and-recovery.md), [networking](networking.md) and [observability](observability.md).
