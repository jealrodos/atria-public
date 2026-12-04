# Networking and access

The server has local network routes, container-to-container routes and a
Cloudflare Tunnel path for selected remote services. These paths have different
dependencies and access responsibilities.

## Request paths

![Network request paths](../assets/diagrams/network-paths.svg)

Remote browser requests reach Cloudflare's edge, then a configured tunnel
route and its origin service. The cloudflared connector maintains the tunnel
outbound. Selected routes use Cloudflare Access; the target application may
also have its own login. The host inventory does not establish the full
account-side policy configuration or router exposure.

Local browsers can reach services through their LAN bindings. A published host
port describes a socket binding, not proof that the router forwards it to the
Internet. A LAN path may bypass an edge identity policy. Any service relying on
an ingress or network boundary requires that boundary to be maintained.

## Container connectivity

| Network pattern | Use in the documented platform | Consequence |
| --- | --- | --- |
| Per-stack bridge networks | Most application stacks and their databases/workers | Service discovery and shared connectivity are scoped to the connected stack |
| Shared ingress network | Tunnel connector and selected origins | Selected services can be reached through the tunnel without universal host-port publication |
| Host networking | Home Assistant, Plex, Pi-hole, WatchYourLAN and the Beszel agent | These services share the host network namespace rather than receiving an isolated bridge endpoint |
| Internal backend network | Guacamole database/protocol stack | Backend connectivity is separated from ordinary ingress connectivity |
| Host service endpoints | Telemetry adapters, report relay and mirror status | Container consumers reach a host-side integration with explicitly configured bindings |

A bridge network by itself is not a complete isolation policy. Authorization,
published ports, shared networks and privileged integrations must be considered
together. Services attached to host networking share the host's network scope.

## Naming and routing

Portal links, public browser routes, Docker service discovery and host bindings
are separate layers of naming. Changing a portal link does not update a DNS
record, tunnel route, identity application or an upstream callback.

HomeDashboard reaches HA through its server-side native adapter. Climate links
open the native HA view directly; remote HomeDashboard controls use the same
HA scripts. The owner selected public native-HA navigation with its existing
authentication and edge policies. Seafile's Caddy proxy
serves that stack; it is not the sole ingress controller for the whole server.

## Authentication boundaries

| Boundary | Responsibility |
| --- | --- |
| Edge identity policy | Controls access to the specific routes to which it is applied |
| Application authentication | Owns service sessions, users and application permissions where supported/configured |
| Network boundary | Restricts reachability for services without an independent login layer |
| Runtime integration credentials | Authorize server-side calls to automation, budgeting or import providers |
| Administrative capability | Governs Docker management, remote desktop targets and host maintenance |

The portal provides navigation, not a shared sign-in implementation for every
service. Administrative tools and integrations with Docker access have a wider
scope of authority than read-only status widgets.

## Static artwork and Safari

Favicons and Apple home-screen icons are public artwork. Safari's icon retrieval
can be a different request from an authenticated application page load.
The deployment therefore keeps app metadata with its app and provides a
dedicated non-sensitive artwork mirror on an existing static route.

This separates artwork retrieval from application data access. It does not
remove authentication from app pages, APIs or manifests. Each web app keeps
its own icon set and installation identity. Existing installed shortcuts can
retain cached artwork; physical-device installation is a separate check from
an HTTP asset check.
