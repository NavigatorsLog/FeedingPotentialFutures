# E-569, amendment 3 (written 2027-01-02, before the last list and the sum for the cooler are run)
AI safety gate not yet passed; human review required (DR-25). [CL] = Claude's choice.

1. **Things that get no shape of their own, because the sheet says where they are** (A1, group 1): coil HX-Gn-E and the dampers BDD-Gn-A and -B sit inside the cooler's case; trace heat HTT-Gn and its thermostat TSL-Gn-340 lie on the pipes under their foam. D-430 says so.
2. **Sum for the cooler:** the three coils and the fans must fit into its case of 0.50 m. Inputs: `inputs_E569_A3.json`. It passes if they need less than 0.50 m.
3. **The last list** (list569b.py) takes the tags that below.json draws, plus the two groups above, and is run with two planted tags taken out.
