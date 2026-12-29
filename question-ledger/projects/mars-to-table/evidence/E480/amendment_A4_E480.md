# E-480 amendment A4 (2026-12-28, after the layout run, while building the model)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**An error of mine:** the layout script turned the leaf's thickness the wrong way. With the hinge pin at the jamb, an open leaf stands in the doorway, not beside it, and takes 61 mm plus 75 mm of lever off the clear width. The 1.02 m opening would then not be clear for a repair crew in suits. The first layout results are kept in results_layout_first.json and are not used.

**Fix:** the geometry is corrected, the hinge pin may sit out from the jamb on brackets, and one rule is added.

| Rule | Pass |
|---|---|
| N5 | with the door open at 90 degrees, at least 1.016 m stays clear, counting the lever that stands 75 mm off the leaf |

N1 to N4 stay as they were. The script now tries pin offsets of 0, 50, 80, 110 and 130 mm and neck radii from 1.22 to 1.40 m, and takes the smallest neck that passes, then the smallest offset. **Control:** offset 0 must fail N5.
