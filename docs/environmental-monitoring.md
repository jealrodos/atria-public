# Environmental monitoring

Home Assistant owns current environmental state, detailed Recorder history and
native long-term statistics. Native templates calculate room metrics and store
hourly snapshots of cached values with their source HA timestamps and quality.
Taking a snapshot does not poll a physical sensor or make an old reading fresh.
The retired ClimateControl database is archived without importing its history.

Room cards show temperature, relative humidity, dew point, absolute humidity,
measured trends, comfort, battery and freshness. Comparison charts retain room
colours. Individual dual-axis history offers short and longer periods, with
shape-preserving curves, distinguishable held/stale readings and unavailable
gaps. Heater activity uses HA relay feedback; AC activity is explicitly last
commanded because IR has no physical acknowledgement. Energy analysis stays in
the existing Energy dashboard.

For temperature T in degrees Celsius and humidity RH in percent, the Magnus
approximation is:

```
gamma = ln(RH/100) + 17.62*T/(243.12+T)
dew_point_C = 243.12*gamma/(17.62-gamma)
vapour_pressure_hPa = RH/100 * 6.112 * exp(17.62*T/(243.12+T))
absolute_humidity_g_m3 = 216.7*vapour_pressure_hPa/(273.15+T)
```

[NPL documents the Magnus relation](https://www.npl.co.uk/resources/q-a/dew-point-and-relative-humidity).
Ventilation advice compares valid indoor and outdoor moisture. These are comfort
indicators; ambient dew point cannot establish actual surface condensation.
Measured warming/cooling rates and completed heating summaries describe observed
change, without establishing appliance efficiency or causality.

Freshness distinguishes integration reports from physical measurement time.
Where Tuya does not expose a physical timestamp, it remains unknown. Unchanged
values do not prove disconnection. Heating uses a stricter freshness gate than
monitoring; battery reports have a separate cadence. Detailed Recorder retention
is bounded, while native long-term statistics remain available.

Bedroom manual controls and fixed schedules use native scripts, timers and
persistent deadlines. Manual activation remains available and warns through
Telegram when automatic conditions are unmet. Its timer still expires, and
repeated ON preserves that deadline. Automatic runs retain commissioning,
freshness, temperature and Away checks. Explicit relay/type/room approval
prevents reassignment from inheriting an old schedule. Failed OFF retains intent
and retries. Missed schedule starts do not catch up; returning Home starts nothing.

The water heater stays under its existing HA automation and direct native relay
commands. Atria does not adopt its runs, impose a timer or issue automatic OFF.
Its prior ownership/deadline helpers are retained only for compatibility.

The existing bedroom equipment has owner approval for its fixed schedules.
Future bathroom heating and shared dehumidification remain uncommissioned and
disabled. Prepared drying logic requires valid readings from both bathrooms,
hysteresis and bounded run/rest intervals. Software does not establish physical
heater suitability or device-local protection.

Native incident automations use the existing authenticated notification relay
with persistence, duplicate suppression, reminders and recovery. No separate
collector, climate database, scheduled climate report or predictive/adaptive
controller remains active.

This public document omits household readings, names, schedules, thresholds,
entity mappings, internal addresses and credentials.
