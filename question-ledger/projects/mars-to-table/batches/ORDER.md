# Batch order

Run batches in name order (b001 ... b010, then b011_fix). A later batch supersedes an earlier answer to the same question.
b011_fix.py holds the corrections after blind review packets P010 to P018 and a self-sweep for the same faults; its
docstring lists the lessons. Never rerun an older batch alone without rerunning every later one after it.
b012_fix follows b011_fix.
b013_e222 records four answers for release E-222 (after carry_forward from E-221).
