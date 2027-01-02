cd /home/claude/e569w; export SKIP=CREW,suit
(for g in G1 G2; do python3 reach_low.py /tmp/dl_569 low_all.json low_after_$g.json $g; done; for g in G1 G2; do HATCH=0 python3 reach_low.py /tmp/dl_568 low_old.json low_before_$g.json $g; done) > low_a.log 2>&1 &
(for g in G3 G4; do python3 reach_low.py /tmp/dl_569 low_all.json low_after_$g.json $g; done; for g in G3 G4; do HATCH=0 python3 reach_low.py /tmp/dl_568 low_old.json low_before_$g.json $g; done) > low_b.log 2>&1 &
wait; echo done > low_done
