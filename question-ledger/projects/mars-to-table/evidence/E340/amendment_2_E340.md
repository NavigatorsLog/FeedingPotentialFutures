# E-340 amendment 2 (written before the S5 P10 run)

AI safety gate not yet passed; human review required (DR-25).

Plain-language summary: the aluminium cable inputs behind the drawn feeder schedule were never saved as a file. I rebuilt them from the public cable table and checked that they reproduce the saved aluminium result exactly. Only then are they used on the bigger crop plan.

- Finding: E-150's sensitivity script rewrote inputs_frozen.json in place and the original was restored; the aluminium inputs (sens_al160.json, DR-57) were not kept.
- Rebuild [CL]: NEC Table 310.16 75 C aluminium ampacities placed under the key names e150_run.py reads (amp75_cu, rho_cu_75, cu_density); resistivity 3.45e-8 ohm m (2.82e-8 at 20 C, +55 K at 0.00403/K); density 2,700 kg/m3. File: inputs_al160_reconstructed.json, sha256 bab97e1e030479baf16321560c43e7e712e0c3a88c56be925533218864d3e072.
- Control (replaces the S5 control in the preregistration): e150_run.py, unchanged, on the rebuilt inputs and the original E-049, E-058 and E-062 files must reproduce E150/sens_al160.json exactly.
- Discrimination check, run while rebuilding: resistivity 3.44e-8 and 3.46e-8 both fail (worst drop 1.02 vs 1.03, schedules differ); 3.45e-8 passes. Dropping 8 and 6 AWG from the table makes no difference.
- Sandbox change: copying E071 (8.9 GB) for a one-file swap nearly filled the disk. S5 and S6 now run in a small workspace that holds only the script and the files it opens; the script hash is checked before each run.
