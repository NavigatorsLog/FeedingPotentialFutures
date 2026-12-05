# E-290 development log

AI safety gate not passed; human review required (DR-25).

1. Runner from E-289; D2 only; stand-in branch disabled; added precursor sub-400 share, Mars_CO2_ISRU_Store end level and death-cause parsing.
2. Caught before freezing: with the branch disabled, the injector would run at its config default (46.9 mol/h), so it is now set to 0 at tick 0 explicitly. The end-of-run store level (T19) checks this.
3. No dev run (switch-off only).
4. Preregistration frozen; three runs launched.
