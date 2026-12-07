# BTIS — reviewer evidence repository

**When Adaptation Conceals Retention Loss: A Controlled Read–Write Audit of Contextual Learning**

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

## Versioned archive and newer evidence

- [Historical reviewer archive V13.1 (pinned commit)](https://github.com/bnssaanirudh/BTIS/blob/525f1d04d80293e1324fbfe6f5ba27d6afda5c52/archives/BTIS_Reviewer_Release_V13_1.zip): transferred on 5 December 2026.
- [V22 aggregate computational evidence index](results/V22/README.md): updated benchmark completion, deterioration counts, diagnostic sensitivity and scope limitations.

The newer full audit evidence and scripts are supplied separately in Online Resource 2 for author review pending rights and ethics clearance. Some notebooks require external data. No archival DOI has been assigned. Do not redistribute raw or participant-level human data or unlicensed upstream code.

Original datasets: [Avraham 2022](https://github.com/guyavr/AssociativeMotorAdaptation), [Avraham and Ivry 2025](https://github.com/guyavr/InterferenceRelearningMotorAdaptation), [Rezaei et al.](https://doi.org/10.5281/zenodo.18613054). Upstream models: [COIN MATLAB](https://github.com/jamesheald/COIN), [COIN Python](https://github.com/changmin-yu/COIN_Python), [NeuraGEM](https://github.com/hummosa/neuragem), pinned revision 10e52ec9e08247333af1e3f4db231f5db1e9c604.

COIN numerical repair is partially verified in later technical reruns; native MATLAB decoder verification is unavailable and independent raw neural preprocessing is unresolved. The historical V16 release did not include final NeuraGEM weights. The findings do not demonstrate biological storage damage or universal optimizer superiority. V1–V4 historical raw evidence is unavailable. See the claim register for limits.
