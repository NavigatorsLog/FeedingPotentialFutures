# E-381 preregistration: crop tolerance to loss of nutrient flow (OI-519, DR-121)

AI safety gate not yet passed; human review required (DR-25). Written and hashed before any search.

## Question
When the nutrient pumps stop, for how long does each grown crop in the P10 plan tolerate it before lasting harm sets in? Is that shorter than the 5.6 h a Mars module stays above 5 degC with no power (E-376)?
- **Crops:** wheat, white potato, sweet potato, peanut, dry bean, lettuce, pepper and kale.
- **Mushroom** grows on substrate with no nutrient flow, so it is out of scope (N/A).

## Design condition being matched (from the record)
- **Trays:** D-300 draws the trays as open channels, with the lines falling back to their tanks, so the channels drain when the pump stops. The closest culture is the nutrient film technique (NFT). The lights are shed in a power loss (dark), and the air fans stop when the batteries do.
- **Two failure modes are searched:**
  - (M1) drying of roots in a drained channel;
  - (M2) low oxygen in solution left standing (hypoxia).
- The design case is M1. M2 is reported for any standing solution.

## Instrument (fixed now)
- **Sources:** PubMed and the open web (WebSearch, standard mode), plus Consensus if the first two leave a crop with nothing.
- **Fixed query families:**
  - (Q1) NFT or hydroponic pump failure, or interruption of solution flow, and recovery;
  - (Q2) root-zone hypoxia or anoxia in hydroponics, with the time to damage;
  - (Q3) waterlogging or flooding tolerance by crop, in hours.
  - Each family is run once across crops, then by crop name for any crop still empty. Searches stop when every crop has a class A or B source, or after 30 searches in all.
- **Evidence classes:**
  - A: a direct study stopping flow in NFT or recirculating culture;
  - B: hydroponic hypoxia or anoxia, or root drying, with a stated time to harm;
  - C: waterlogging or flooding in soil (indicative only, since it is a different medium).
- **Extraction form, one row per source:** crop; mode (M1 or M2); class; conditions (light, temperature); the shortest exposure with harm and the longest without; what harm (wilting, root death, yield); citation.

## Decision rule (fixed now)
For each crop, take the shortest exposure with documented lasting harm from a class A or B source for M1 (M2 if no M1 source exists).
- **CROP-LIMITED:** harm at less than 5.6 h. The crops set a shorter deadline than freezing on Mars.
- **NOT LIMITING ON MARS:** at least 5.6 h without lasting harm, from class A or B.
- **UNKNOWN:** no class A or B source. Class C alone is reported as indicative only.
- **Moon:** the same numbers are compared against its 105 h hold.

## Controls
- **Positive control (the search must recover a known ranking):** rice tolerates root-zone low oxygen much longer than wheat (rice has aerenchyma). If the sources found disagree, the search is treated as unreliable and reported that way.
- **Second look with a decoy:** an independent reviewer (a separate agent) gets the extraction table and the cited sources. It re-checks every number against its source, blind to my classifications.
  - One planted wrong number goes into the table. It must be caught, or the second look does not count.
  - A crop's class stands only if the reviewer confirms its deciding number.

## Prediction [CL]
- Few crops will have a class A source.
- Leafy greens in NFT show wilting within hours, though dark conditions slow it.
- Most crops end UNKNOWN or indicative only. OI-519 stays open.

## Scope
A literature desk study, maturity 1 at most. No design change follows from this alone; any drawing or answer change is decided afterwards and reported.
