# Mars to Table Official Challenge Rules (January 2026, rev. 2026-05-13): extract

AI safety gate not passed; human review required (DR-25). Transcribed by Claude [CL], 2026-12-03, from six phone screenshots Christopher took of the rules PDF (pages 1 to 17 of 20) and the deepspacefood.org deliverables page. The screenshots are in evidence/rules_2026/, hashed in SHA256.txt. Pages 18 to 20 (Appendix B, Table 3, and Appendix C, Table 4, "Performance Criteria and Scoring System") were not captured, so **the point split for scoring is not known from the source**. This extract is the fixed reference for any check of the project against the rules.

## Mission
- **Crew and duration.** 15 crew on the Mars surface for 500 Martian sols (513.75 Earth days).
- **Earth food limit:** "Food items from Earth account for less than half of your food system input (based on calories), while the majority of food items will be produced, grown, processed, prepared, and stored at the Martian base."
  - The challenge objectives say the same thing as no more than half of the total food system calories.
  - **The basis is calories, not mass.** This settles the old question Q-03.
  - The rules do not say steady state or whole stay; "total food system calories" reads as the whole stay.

## Nutrition
- **Energy:** each crewmember averages 12,698 kJ (3,035 kcal) per day, plus 837 kJ (200 kcal) per EVA hour (quoting STD-3001).
- **Ingredients:** for every ingredient, say:
  - where and how it is sourced;
  - how it is cooked or prepared;
  - whether excess can be stored or preserved;
  - how waste is managed.
- **Nutrient degradation over storage** must be considered.
- **Crew variation:** crew differ in age, gender and activity level.

## Deliverables
1. **Solution Summary.**
   - Title of at most 10 words.
   - At most 5 pages plus 1 page of references, letter size, 1-inch margins, single-spaced Arial 11, PDF.
   - An abstract of at most 250 words and a one-page team and affiliations page.
   - It must cover what the solution is, how it is novel and sustainable, how it progresses food systems toward Earth independence, and how it improves food security on Earth.
   - It must state intellectual property ownership.
2. **14-Sol Meal Plan** on the official template.
   - Meals for 14 sols, with up to 2 supplemental items per sol.
   - Nutrition and serving sizes for all food items.
   - Ingredient detail.
3. **Concept of Operations**, as a slide deck plus an appendix. Required elements:
   - operational protocols, including start-up, normal operations, contingency, maintenance and shutdown;
   - production methodology;
   - input requirements;
   - safety, reliability and resilience;
   - human factors and usability;
   - monitoring and control;
   - resource management;
   - scalability and evolvability.

   The appendix justifies the slides and gives the expected sizes of input and output streams.
4. **Design Layout:** a visual, habitat-scale layout. Table 2 asks for:
   - overall habitat size;
   - resource management;
   - control and operations;
   - production;
   - food processing;
   - the human interface.
5. **Walkthrough Video:** at most 10 minutes, with narration and captions, as a YouTube or Vimeo link.
6. **Simulation Model Code:** "a functional Python-based model of their proposed solution components", compatible with the BioSim library (github.com/scottbell/biosim), for testing under mission scenarios: crew size, power, resource constraints and off-nominal conditions.

## AI policy ("Human-in-the-Loop" mandate)
- **Verification:** all AI-generated outputs must be rigorously reviewed, verified and validated by human team members.
- **Accountability:** AI errors count as the team's own errors.
- **Originality:** the core innovation, system architecture and strategic approach must come from the team.
- **Disclosure:** the Solution Summary must state the AI tools used and what they were used for.

## Judging and prizes
- **Scoring:** the panel scores against Appendix C, Table 4 (not captured). Top teams get a live Q&A, and the winners are chosen on total score plus a qualitative rank.
- **U.S. prizes:**
  - first place up to $300,000;
  - second and third places up to $200,000 and $100,000;
  - up to three category awards of $50,000 (for example Crew Experience, Transformational Innovation, Terrestrial Potential).
- **Eligibility:** the team leader must be a U.S. citizen or permanent resident, aged 18 or over.

## Dates (as printed)
- **Final submission:** the Table 1 calendar says August 14, 2026, while the registration text on page 7 says August 21, 2026 at 6 p.m. ET. The rules contradict each other; this is recorded, not resolved.
- **Winners:** September 2026.

## Contact (as given by Christopher)
Jennifer Edmunson, Acting Program Manager, Marshall Space Flight Center: hq-stmd-centennialchallenges@mail.nasa.gov
