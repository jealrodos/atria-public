# Applications

The public catalog covers eight interfaces. An interface may be an original
application or a customized entry point into an upstream service.

| Interface | Technology or integration layer | Main responsibility | Source |
| --- | --- | --- | --- |
| HomePage | Homepage configuration, CSS and JavaScript | Navigation, health/status summaries and app discovery | [Upstream Homepage](https://github.com/gethomepage/homepage) |
| FamilyHub | Python, Flask, SQLite, browser JavaScript and an optional worker | Calendar, recurring tasks, maintenance, groceries and reviewed finance workflows | Architecture documented here; authored source maintained separately |
| HomeDashboard | Python/Flask and browser JavaScript | Weather, energy status, service readings and defined home controls | Architecture documented here; authored source maintained separately |
| ClimateControl | Python, SQLite, browser JavaScript and a background worker | Comfort demands, environmental history and climate routines | Architecture documented here; authored source maintained separately |
| BeachWatch | Python/Flask, provider collectors and a process cache | Combined environmental conditions for configured locations | [Public source](https://github.com/jealrodos/beach-dashboard) |
| HomeAssistant | Native dashboard resources, theme and a custom header component | Devices, automations and energy views | [Upstream Home Assistant](https://github.com/home-assistant/core) |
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

ClimateControl has its own interface, worker and persistent state. It separates
simulated examples from live observations, and distinguishes a requested comfort
demand from confirmed device operation. Equipment execution requires explicit
commissioning and appropriate capabilities. Learned estimates depend on valid
observations; unavailable or unmapped inputs remain visible as unavailable.

Environmental monitoring uses Home Assistant as the authoritative source of
current measurements and Recorder history. Recent state changes and hourly
long-term statistics remain distinct. ClimateControl applies optional display
offsets without overwriting raw measurements, and calculates dew point and
absolute humidity for room comparisons. Diagnostics separate integration state
writes from physical sensor reporting; unchanged values do not prove a device
has disconnected. Readiness indicators distinguish installed monitoring from
pending equipment and disabled automation.

The initial baseline is passive. Device enclosure revisions are recorded
individually; exploratory comparisons do not establish calibration error.
Shared dehumidification is prepared as independent room demands combined with
hysteresis and operating intervals, pending verified hardware. IR commands
require learned codes and state reconciliation. The monitoring architecture,
data quality rules and baseline review are documented in
[environmental monitoring](environmental-monitoring.md).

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
| Browser interfaces | 7 |
| Windows interfaces | 1 |
| Custom applications | 5 |
| Customized upstream applications | 3 |

The counts describe the documentation's application catalog. They do not
describe workload size, infrastructure capacity or usage.
