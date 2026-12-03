# Habitat Life: fact check of the first six strips (images v1)

AI safety gate not passed; human review required (DR-25). Checked by Claude [CL] on 2026-12-03 against the record and the series bible. Images were made by Christopher in Gemini.

**Plain-language summary.** All six strips have the right words. Every speech bubble matches the script. Five strips have a picture detail that teaches something false, and one has a typo. These matter because the pictures teach as much as the words. A reader who sees soil floating upward, or an open flame in the kitchen, learns the wrong thing about life there. Each fix is one short edit prompt.

**Must fix** means the picture contradicts the physics or the design. **Minor** means it is worth fixing, but nothing false is taught.

| Strip | Words | Must fix | Minor |
|---|---|---|---|
| MOON 1, A Sixth of a Toe | correct | Panel 3: soil and seedlings rise and float around Dave, as if weightless. On the Moon things fall, just slowly. Panel 2: the tool chest has wheels, so a kick would roll it away; the joke needs it fixed in place. | Plant racks line the corridor; the crops grow in the growth rooms, not the corridors. Seedlings sit in brown soil, but the record says there is no soil (the roots grow in growing media). |
| MOON 2, The Sun Is Just a Guy | correct | Panels 1 to 3: Earth hangs high in the sky. At the base Earth never climbs more than a few degrees above the horizon (Moon page), so it should sit on the horizon line. | Rosa and Marg do not match their character sheet: Rosa should have a silver bob and glasses, Marg red hair and freckles. |
| MOON 3, Every Fart Is a Line Item | correct | Panel 1: an open flame burns under the pressure cooker. There is no open flame in a cabin with 34 to 36% oxygen; the galley machines are electric, each with its power rating (E-146, D-510 to D-512), and concept art is checked for "no flame" (E-087). | none |
| MARS 1, Campfire for Peppers | correct | Panel 3: the rooms sit exposed in an open trench; they are buried under the ground. The burners are open campfires in the open air, but Mars air cannot keep a flame alive. Each burner is a closed heater on the room, burning stored methane with its own stored oxygen. | Tank labels are garbled ("MET THANE"). |
| MARS 2, Blue Hour | correct | Panel 1: the whole sky is pale blue like Earth's. A Martian sky is butterscotch. Only the glow right around the setting Sun is blue, and that contrast is the joke. | Ines's name tag is garbled. |
| EARTH 1, A Dish Not Eaten Feeds Nobody | correct | Panel 3: the paper reads "SCONECARD"; it should say "SCORE CARD". | Only four of the ten panelists are in view, which is fine for framing. |

**Across all six (your call):** the crew wear US flag patches. The design is offered to any space agency or company (DR-08), so a flag says something the record does not. Removing the patches keeps the crews unaffiliated.

## Edit prompts (paste into Gemini with the strip attached)

**MOON 1**
> Edit this comic strip. Keep everything else, including all text, exactly the same. Panel 2: remove the wheels from the steel tool chest; it is bolted to the floor. Panel 3: the soil and seedlings must be falling slowly downward toward the floor, not floating or rising; show them lower, with motion lines pointing down. Seedling trays hold a light tan growing medium, not dark soil. Remove the US flag patches.

**MOON 2**
> Edit this comic strip. Keep all text exactly the same. In every window view, the Earth must sit low, just above the horizon line, never high in the sky; it is about as high as the Sun, both skimming the ridge. Panel 1 and 3: Rosa has a silver bob and reading glasses on a cord. Panel 4: Marg has red hair in a messy bun and freckles. Remove the US flag patches.

**MOON 3**
> Edit this comic strip. Keep all text exactly the same. Panel 1: the pressure cooker sits on a flat electric cooktop with no flame at all, no fire anywhere. Remove the US flag patches.

**MARS 1**
> Edit this comic strip. Keep all text exactly the same. Panel 3: the cylindrical growth rooms are fully buried under a mound of red Martian soil, with only a hatch end and a small boxy heater unit showing on each one. The heater is an enclosed metal box with a small glowing window, fed by two pipes from buried tanks. No open flames anywhere, because Mars air cannot keep a flame alive. Tank labels read "METHANE" and "OXYGEN". Remove the US flag patches.

**MARS 2**
> Edit this comic strip. Keep all text exactly the same. Panel 1: the sky through the window is a dusty butterscotch-tan color, and only a soft blue glow surrounds the small setting Sun. The rest of the sky is not blue. Remove the US flag patches.

**EARTH 1**
> Edit this comic strip. Keep everything else exactly the same. Panel 3: the paper on the table reads "SCORE CARD".

## Lessons for the next prompts (added to the prompt sheet)

- Name what must not appear: "no open flames", "nothing floats upward", "Earth on the horizon", "no flags".
- Repeat each character's look in every prompt, not only in the cast list.
- State the sky color for each world in every outdoor or window panel.
