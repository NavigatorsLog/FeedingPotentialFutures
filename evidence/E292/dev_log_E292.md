# E-292 development log

AI safety gate not passed; human review required (DR-25).

1. Runner from E-291; collector rate set to 0 at tick 0 (connections untouched); T21 replaces T20 with a 0.05 kg/d threshold.
2. No dev run. Frozen and launched.
3. First launch failed before any result: REST set_consumer on O2_From_Growth_Rooms returned HTTP 400 (with and without connections; the source is the growth-room atmosphere, not a store module). Changed to config v0.6.5-noag (collector rate 0); prereg amended (noted in its text); re-frozen and relaunched.
