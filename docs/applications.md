# Applications

The public catalog covers seven interfaces. An interface may be an original
application or a customized entry point into an upstream service.

| Interface | Technology or integration layer | Main responsibility | Source |
| --- | --- | --- | --- |
| HomePage | Homepage configuration, CSS and JavaScript | Navigation, health/status summaries and app discovery | [Upstream Homepage](https://github.com/gethomepage/homepage) |
| FamilyHub | Python, Flask, SQLite, browser JavaScript and an optional worker | Calendar, recurring tasks, maintenance, groceries and reviewed finance workflows | Architecture documented here; authored source maintained separately |
| HomeDashboard | Python/Flask and browser JavaScript | Weather, energy status, service readings and defined home controls | Architecture documented here; authored source maintained separately |
| BeachWatch | Python/Flask, provider collectors and a process cache | Combined environmental conditions for configured locations | [Public source](https://github.com/jealrodos/beach-dashboard) |
| HomeAssistant | Native entities, YAML, dashboard resources, theme and custom frontend cards | Devices, climate monitoring/timers/schedules, automation and energy views | [Upstream Home Assistant](https://github.com/home-assistant/core) |
| ActualBudget | Native theme variables and a web-shell appearance layer | Budgeting and financial records | [Upstream Actual Budget](https://github.com/actualbudget/actual) |
| DesktopLauncher | Python/Tk and Windows APIs | User-managed shortcuts, categories, search and local launching | [Public source](https://github.com/jealrodos/desktop-launcher) |

## How the interfaces work together

HomePage is the main service portal. The Atria app directory groups the branded
interfaces, and the small **part of atria** signature opens that directory.
The directory also carries project resources such as the brand guide.

HomeAssistant's portal tile can show current power with the tariff and
change time beneath it. HomeDashboard remains a broader glance at home, with
weather, status and controls. The two interfaces serve different navigation
needs while using the same underlying automation and status sources.

FamilyHub owns shared planning and review workflows. Optional integration jobs
run on the server, with their authorization and state kept alongside private
application data. ActualBudget retains the budgeting model and ledger.

HomeAssistant owns climate integration, native room dashboards, environmental
history, timers, fixed schedules and notifications. HomeDashboard invokes the
same scripts through its server-side adapter and hides controls when HA is
unavailable. The Climate app-directory entry now opens the native climate view;
it represents a native HA view, not a separate application. The former
ClimateControl backend, worker and database are retired and archived.

Equipment commissioning, report freshness and relay feedback remain distinct
from an IR command. Pending equipment stays disabled. See
[environmental monitoring](environmental-monitoring.md) for the monitoring,
history and control boundaries.

BeachWatch presents collected conditions for operator-configured locations.
Source availability and freshness can vary independently. A process health
response establishes liveness; it does not establish that every provider returned
fresh data.

DesktopLauncher runs on Windows. It opens local shortcuts and can open the Atria
directory in the default browser when the parent signature is activated.
Its saved pins and preferences belong to the local installation.

## What the profile chart measures

![Application profile](../assets/charts/application-profile.svg)

The chart is generated from [applications.json](../data/applications.json):

| Measure | Count |
| --- | ---: |
| Browser interfaces | 6 |
| Windows interfaces | 1 |
| Custom applications | 4 |
| Customized upstream applications | 3 |

The counts describe the documentation's application catalog. They do not
describe workload size, infrastructure capacity or usage.
