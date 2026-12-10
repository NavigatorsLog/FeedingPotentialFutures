# WW-D-008: Test data manager, end of a test week (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough, not part of the design record (walkthrough/PROTOCOL.md). Role WW-R-031. Site: twin and labs. Written by Claude [CL].

## 1. Arrive
The manager keeps the test-run record: raw-data hashes, procedure hash, article and configuration IDs, exclusions with reasons [OI-298]. That record's form is still open [OI-298] (WW-N-0053).

## 2. To-do list
Take in this week's files from the conductor, chemist, operator and growth technician (WW-H-0005, WW-H-0009, WW-H-0019, WW-H-0023). Keep blinding keys apart from the data until scoring is done [common rule 5] (WW-N-0009).

## 3. Tools and materials
Storage for minute-by-minute logs over a 13-month run [TP-20, TP-21] with backups; where it lives and who pays is not stated (WW-N-0054).

## 4. Team talk
- **Electrician:** which runs an outage touched (WW-H-0015).
- **Qualified human reviewer:** receives the complete record before any hold closes [common rule 6, DR-25] (WW-N-0011).

## 5. The work
Each result must reach the ledger as evidence for a hold [common rule 6]. The route from a signed test-run record to a closed hold, and who may close it, is not written for twin tests (WW-N-0055).

## 6. Interfaces
If skipped: results exist without the hashes that let anyone check them, which [CL consequence] breaks the record's own rule of fixing and hashing before scoring [common rule 1].

## 7. Hand-over and log
Weekly summary to the conductor and facility manager (WW-H-0025).
