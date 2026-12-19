# E-447: TP-37 parts priced from published lists

AI safety gate not yet passed; human review required (DR-25). **This is a price check only: nothing is bought and no spending is approved.**

**Decision:** DR-170. Instrument: inputs_E447.json and run_E447.py, frozen in FROZEN_E447.txt before the roll-up. DR-136 inputs rule: PASS.

## Plain-language summary
- **Building and running TP-37 would cost about $1,170 to $2,850.**
  - Six seed cassettes are $720 to $1,670, about $120 to $280 each.
  - Shared equipment is $450 to $1,180: a dehydrator, a small fridge, a precise scale, two grow lights, and pots and substrate.
- **About 15 to 18% of that is my allowance, not a published price** [CL]: cassette enclosures, valves, wiring, substrate and pots.
- **The scale makes the biggest difference** to the total: $99 for a basic 0.001 g scale, up to $560 for an Ohaus.
- **I couldn't find a price for Apogee wheat seed.** It is a registered variety (PI 592742), but getting it may mean contacting a seed bank or Utah State. That needs your permission, since outreach is on hold (DR-108).

## Prices
| Item | Qty | Low | High | Source |
|---|---|---|---|---|
| SHT45 temperature and humidity sensor | 6 | $12.50 | $17.65 | DigiKey; Jameco |
| TEC1-12706 cooler kit with fan | 6 | $7.87 | $27.21 | eBay 3-pack; eBay single kit |
| ESP32-S3 controller | 6 | $17.50 | $40.75 | Adafruit Feather; FeatherS3[D] |
| 12 V peristaltic pump | 6 | $24.95 | $31.55 | Adafruit 1150; Jameco |
| 12 V 50 W heater pad | 6 | $18.95 | $77.41 | PMD Way; Zoro |
| 12 V 100 W power supply | 6 | $17.70 | $24.50 | Mean Well via Jameco |
| Enclosure, valve, wiring, substrate | 6 | $20 | $60 | [CL] unsourced allowance |
| Dehydrator (lowest setting 35 C, matching the published 35 C method) | 1 | $96.27 | $99.99 | Nesco FD-75PR |
| Compact fridge, 4 C | 1 | $80 | $148 | Walmart listings |
| Balance, 0.001 g | 1 | $98.99 | $560 | U.S. Solid; Ohaus SPX123 |
| 100 W LED grow light | 2 | $62.99 | $109.99 | Spider Farmer SF1000D; SF1000 |
| Pots, trays, substrate, nutrients | 1 lot | $50 | $150 | [CL] unsourced allowance |
| Apogee seed | 1 lot | not found | not found | permission needed to ask |

**Total: $1,168 to $2,852.** Sourced items only: $998 to $2,342.

## Limits
- Prices were retrieved on 2026-12-18 from retailer and marketplace listings, and they change.
- Tax and shipping are not included.
- The heater pad's price range is wide because the cheapest pad is a hobby part. The final pick depends on the safety rating needed.
