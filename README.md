# BTIS — reviewer evidence repository

**Hidden Memory Deterioration during Successful Adaptation: A Read–Write Theory of Contextual Learning and Brain-Inspired Intelligence**

Sole author: Badampudi Agasthya Anirudh, Vellore Institute of Technology, Vellore. No research funding; no competing interests declared.

## Evidence currently deposited
- [V14](results/V14): COIN local interventions, NeuraGEM switch diagnostics, and aggregate neural prediction results.
- [V15](results/V15): pilot gates, factorial interventions, context-return records, numerical warning inventory, mathematical identities, and sensitivity summaries.
- [V16](results/V16): confirmatory seed–condition gates, 140 arm-level records, 3,340 return records (835 distinct events), 1,400 functional probe records, paired contrasts and summaries.
- [Human behavioral aggregate results](results/human): secondary-analysis means and counts; no individual participant records.
- [Notebooks](notebooks): V6, V7, V8, V12 and the NeuraGEM-only V16 reviewer rerun.
- [Claim register](docs/Claim_Evidence_Register.md), [permissions review](docs/Release_Rights_and_Deposit.md) and [bibliography audit](docs/Reference_Audit_V12.csv).

## Verify the deposited numerical summaries

```bash
python -m pip install -r requirements.txt
python audit/verify_tables.py
```

This recalculates the saved V16 table summaries and 450 mathematical identities. It is not a new training run or an independent raw-array audit.

The confirmatory primary comparison is weight-only minus both-enabled full-run MSE in the reference configuration: all 20 fresh seeds improved (mean paired difference −0.015839, 95% paired t interval [−0.018764, −0.012914], exact two-sided sign-test p = 1.90735e−6). Longer context blocks reverse the advantage in all five sensitivity seeds; sensitivity results are exploratory.

## Remaining transfer and clearance

The full reviewer archive, including the V5–V8, V11, V15 and V16 numerical ZIPs and manuscript/figure files, has been prepared separately but has not yet been transferred here. Some notebooks require these archives or external data. No archival DOI has been assigned. Institutional ethics determination and final author/release clearance remain outstanding. Do not redistribute raw or participant-level human data or unlicensed upstream code.

Original datasets: [Avraham 2022](https://github.com/guyavr/AssociativeMotorAdaptation), [Avraham and Ivry 2025](https://github.com/guyavr/InterferenceRelearningMotorAdaptation), [Rezaei et al.](https://doi.org/10.5281/zenodo.18613054). Upstream models: [COIN MATLAB](https://github.com/jamesheald/COIN), [COIN Python](https://github.com/changmin-yu/COIN_Python), [NeuraGEM](https://github.com/hummosa/neuragem), pinned revision 10e52ec9e08247333af1e3f4db231f5db1e9c604.

COIN repair remains unexecuted; native MATLAB decoder verification is unavailable; neural preprocessing is not fold-independent; final NeuraGEM weights were not saved. The findings do not demonstrate biological storage damage or universal optimizer superiority. V1–V4 historical raw evidence is unavailable. See the claim register for limits.
