# Environmental monitoring

ClimateControl extends the existing Home Assistant connection, navigation and
Atria design system. It uses Home Assistant states for current values, Recorder
state history for recent detail, and hourly long-term statistics for older
periods. It does not create a second archive of live temperature/RH readings.
The application database retains settings, annotations, decisions and derived
energy accounting. Detailed retention follows Recorder configuration.

Room comparison supports 6-hour, 24-hour, 7-day and 30-day periods. Measured
temperature/RH remain distinct from calculated dew point and absolute humidity.
Hourly calculations from paired means are approximate; gaps and unavailable
values are not interpolated into measurements. CSV export includes raw values,
display values and resolution. Per-device offsets begin at zero and apply only
to the display, with corrected RH bounded to 0–100%.

For temperature T in °C and humidity RH in percent, the Magnus approximation is:

```
gamma = ln(RH/100) + 17.62*T/(243.12+T)
dew_point_C = 243.12*gamma/(17.62-gamma)
vapour_pressure_hPa = RH/100 * 6.112 * exp(17.62*T/(243.12+T))
absolute_humidity_g_m3 = 216.7*vapour_pressure_hPa/(273.15+T)
```

[NPL documents the Magnus relation](https://www.npl.co.uk/resources/q-a/dew-point-and-relative-humidity).
Ambient dew point can indicate potential condensation risk if surfaces are cold
enough; it cannot establish actual condensation without surface temperatures.

Diagnostics distinguish the physical measurement, device report, integration
state write, HA update and recorded state change. A timestamp is labelled only
with the event actually observed. Physical reporting intervals and cloud
communication times remain unknown when the integration does not expose them.
Last known values retain a data-quality flag through service restarts. Freshness
limits are configurable, and unchanged values alone do not confirm disconnection.

Hardware readiness distinguishes operational monitoring, awaiting integration,
manual controls, pending hardware and disabled automation. Individual enclosure
revisions and preliminary comparisons are documented privately. Improved airflow
in one device does not establish another device's revision or calibration.

Collect at least seven days in permanent locations before reviewing overnight
temperature decline, humidity peaks/recovery, cross-room moisture movement and
equipment energy correlation. Manual annotations provide context; humidity rises
are candidate events, not confirmed showers. Smart-plug consumption does not
establish an air conditioner's operating mode.

Future IR controls require learned commands and feedback reconciliation. A shared
dehumidifier combines independent room demand so one dry room cannot stop drying
for another. Hysteresis, minimum run/rest intervals, overrides and verified
equipment capabilities must be commissioned before execution. Portable heating
remains advisory; independent equipment protections are still required.

This public document deliberately omits household readings, family identifiers,
private entity mappings, device identifiers, internal addresses and credentials.
