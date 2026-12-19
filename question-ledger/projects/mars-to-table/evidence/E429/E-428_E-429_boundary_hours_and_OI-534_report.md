# E-428 and E-429: boundary upkeep hours (OI-550) and where OI-534 stands

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-157. Christopher, 2026-12-18 15:57: "OI-550 then OI-534"

## Plain-language summary
- **The two uncounted boundary jobs now have hours (E-428, frozen before the run):**
  - **Water treatment (UB-06): 0.26 to 0.41 h a week.** This covers the silver-removal media changes, the condensate filter and the condensate UV lamp. The media change interval is still unknown because the media itself isn't chosen (HOLD 150), so I ran 30 and 90 days.
  - **Heater gas banks (UB-07): 0.47 h a week** to read and log the 8 gauges every day, plus 5.12 h for each refill after the heater has been used. How often that happens is not known.
- **My first readings, for you to confirm or change [CL]:**
  - water treatment as crop care, because it exists for the plants' silver limit;
  - the heater as base maintenance, following your thermal-mass call (DR-156), because both carry the crops through a power loss.
- **Plant care now reads, by the both-ways rule:**

| How it's counted | Plant care | Over the 47.4 h allowance by |
|---|---|---|
| As decided, if water treatment is already inside EDEN's maintenance categories | 48.64 h/week | 1.24 h |
| As decided, water treatment added | 48.9 to 49.05 h/week | 1.50 to 1.65 h |
| Every boundary job as crop care | 49.8 to 49.9 h/week | 2.38 to 2.53 h |

- **OI-534 is down to one thing: the blanket workmanship test (TP-33).** Everything else in it is decided:
  - placement P1 with P2 as the fallback (DR-145);
  - Mars aerogel at 50 mm with the gas-bank changeover (DR-146, DR-148);
  - tank construction (DR-154).
- **TP-33 can't be priced the way TP-35 was.** It needs a liquid-nitrogen boil-off calorimeter, and none has a published price. NASA's Cryostat-100 is a licensable design, and a lab that runs such tests would need outreach, which is on hold (DR-108).
  - The cheap parts are cheap: liquid nitrogen is about $0.23 to $2.14 a litre.
  - Fabricated spacecraft-style blanket sections are dear, roughly $150 to $600 a square foot (a cost-aggregator figure, weak).
- **Until TP-33 runs, the design has a real fork:**
  - at the 2x target, the under-floor water (P1) couples and the Moon holds 158 to 180 h;
  - at the 3x figure the design has always assumed, P1 does not couple (3.6 K against the 3 K limit), the hold is 105 to 120 h, and the wall jacket (P2) would be needed.
  - So every result that depends on the blanket should be quoted both ways, the same rule you set for upkeep.

## E-428 detail (frozen prereg; inputs rule PASS)
| Item | Hours a week | Basis |
|---|---|---|
| F-W-Gn media change, 15 min per room [CL] | 0.08 (every 90 days) to 0.23 (every 30 days) | HOLD 150 open |
| Condensate filter, 10 min per room a month [CL] | 0.15 | E-187 |
| UV-CD-Gn lamp, one swap per room per stay, 10,000 h life [CL] | 0.03 | as E-426 |
| **UB-06 total** | **0.26 to 0.41** | |
| Gas-bank gauges, 8 banks, 30 s each per sol [CL] | 0.47 | DR-150 rule, E-418 |
| Gas-bank refill after use | 5.12 h per event | E-417 |

**Double-count check (fixed in advance):** E-407 scaled its maintenance from EDEN ISS categories that include water and nutrient delivery, so UB-06 may already be inside the 48.64 h. Both cases are reported.

## Options for TP-33 (no spending or outreach approved)
- **A. Ask a cryogenic test lab** that already runs ASTM C1774 tests. This needs outreach, so your permission first.
- **B. Build a small comparative calorimeter** (the ASTM C1774 comparative annexes). Its cost isn't known, and it is spending.
- **C. Park TP-33** and carry both blanket cases in every dependent result until it runs. This costs nothing; the design stays forked.

## Limits
- The time allowances are mine [CL].
- The MLI price comes from a cost aggregator, not a vendor quote.
- No calorimeter price exists in public.
- Maturity 1.

## Sources
- SRC-251 University of Florida Physics cryogenics rates: liquid nitrogen $0.23 per liquid litre from bulk.
- SRC-252 University of Washington Chemistry bulk chemical pricing: liquid nitrogen from dispensers $2.14 per litre.
- SRC-253 LatestCost, multilayer insulation price: fabricated aerospace MLI blanket about $150 to $600+ per sq ft.
- SRC-254 NASA Technology Transfer KSC-TOPS-79, Cryostat-100: licensable; no price.
- SRC-255 NTRS 20250005690: the KSC Cryogenics Test Laboratory's Cryostat-100 boiloff calorimeter measures 100 mW to 100 W per ASTM C1774 Annex A1.
