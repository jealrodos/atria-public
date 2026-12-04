# Design system

Atria shares an identity across separate web and Windows interfaces. The style
uses Solarized colors, outlined marks and lowercase product names with two
weights.

![Atria brand](../assets/branding/atria-banner.svg)

## Parent identity

The custom rune is preserved as a vector with rounded stroke caps and joins.
It accompanies a small **part of** label and the lowercase Atria wordmark.
The complete signature opens the app directory.

| Element | Specification |
| --- | --- |
| Rune | View box `0 0 32 44`; stroke `3.2`; rounded caps and joins |
| Wordmark | Josefin Sans Regular, lowercase, tracking `0.3em` |
| Wordmark size | 18px desktop; 16px at smaller widths |
| Signature label | 9px, weight 500; muted |
| Signature gap | 7px desktop; 5px at smaller widths |
| Product names | System interface font; weights 650 / 350; cream |
| Product title size | 24px desktop, reduced for smaller viewports |
| Card corners | 12px radius |

## Palette

| Role | Color |
| --- | --- |
| Canvas | `#00242d` |
| Card | `#052d37` |
| Inset surface | `#0a3640` |
| Soft border | `#244751` |
| Main text | `#93a1a1` |
| Muted text | `#839496` |
| Emphasis and names | `#eee8d5` |
| Rune and interaction accent | `#2aa198` |
| Blue | `#268bd2` |
| Green | `#859900` |
| Yellow | `#b58900` |
| Orange | `#cb4b16` |
| Red | `#dc322f` |
| Violet | `#6c71c4` |

Existing semantic colors can retain their meaning in upstream applications.
For example, device charts keep device-specific colors rather than assigning
every series the same brand accent.

## Application marks

| Interface | Mark |
| --- | --- |
| HomePage | Existing custom rune |
| FamilyHub | Its own house-and-dot geometry in Atria colors |
| HomeDashboard | Dashboard layout outline |
| Native Climate entry | Climate mark linking to Home Assistant climate views |
| BeachWatch | Waves outline |
| HomeAssistant | House outline with a circuit insert |
| DesktopLauncher | Existing custom rune |

The custom rune is in [the branding assets](../assets/branding/).
The included Josefin Sans font retains its [SIL Open Font License](../assets/branding/OFL.txt).
Application names and upstream marks retain their respective owners.

## Asset distribution

The [branding distribution diagram](../assets/diagrams/branding-distribution.svg)
shows the path from canonical vectors and tokens to app bundles. Dedicated
favicon SVGs, 32px PNGs, 180px Apple icons, 192/512px PWA icons and per-app
manifests give web applications their own installation identity.

Transparent tile artwork and opaque installation artwork are separate exports.
Generating both from the same geometry keeps proportions and strokes consistent
while fitting their different uses.
