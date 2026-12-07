# V17–V22 computational evidence index (manuscript V22)

This is an aggregate-only update for *When Adaptation Conceals Retention Loss: A Controlled Read–Write Audit of Contextual Learning*. It does not replace the full Online Resource 2 supplied separately for author review. No participant-level human data, upstream source code, trained weights, raw datasets, or private audit archives are included.

## Shared-network benchmark completion

Original protocol: 212/330 completed (30 HAR, 60 Split-MNIST, 60 Split-Fashion-MNIST, 60 Split-CIFAR-10, 2 Split-CIFAR-100). Remaining: 58 Split-CIFAR-100, 30 Permuted-MNIST, 30 Rotated-MNIST. Supplemental CPU protocol: 30 Permuted-Digits and 30 Rotated-Digits runs. Total audited: 272 runs, 1,038 task transitions. The two incomplete CIFAR-100 runs (18 transitions) are excluded from the complete-configuration table below.

The following counts reproduce the archived V22 audit output complete_benchmark_counts.csv. All numerators refer to active-task improvement alongside old-task deterioration; the 2 pp columns require both changes to reach at least two percentage points.

| Benchmark | Transitions | Probe deterioration (any) | Task-masked deterioration (any) | Probe ≥2 pp | Masked ≥2 pp |
|---|---:|---:|---:|---:|---:|
| HAR | 60 | 38 | 41 | 7 | 32 |
| PermutedDigits | 120 | 60 | 99 | 1 | 88 |
| RotatedDigits | 120 | 29 | 80 | 0 | 69 |
| SplitCIFAR10 | 240 | 145 | 167 | 58 | 114 |
| SplitFashionMNIST | 240 | 155 | 166 | 8 | 82 |
| SplitMNIST | 240 | 133 | 151 | 8 | 79 |
| Total | 1020 | 560 | 704 | 82 | 464 |

Transitions within runs are correlated. In domain-incremental Digits, task-masked and ordinary classification are identical because the classes are shared. A refitted feature probe is not direct evidence of preserved storage.

## Controlled diagnostic audit

The feature pairs (native loss change, oracle loss change) and (oracle loss change, native minus oracle loss change) are invertibly related. Original classifier advantages (V19 1.22 pp; V20 2.16 pp at C=1) shrink to 0.09 pp and 0.07 pp respectively at C=100. These are retrospective regularization sensitivities, not independent confirmatory results. V20's artificial intervention controls expose privileged labels through near-zero quantities; they do not establish a superior deployable detector.

## Verification and scope

The V22 audit checked 245 mathematical configurations and 525 evidence checksums; nine generated audit outputs were reproduced exactly in the subsequent manuscript audit. These are archive/numerical checks, not independent full retraining. V17 technical reruns reuse V16 seeds. Independent raw neuroimaging preprocessing and native MATLAB decoder verification remain unresolved. The full newer computational evidence and scripts are supplied privately in Online Resource 2 pending rights/ethics review. The historical reviewer archive is pinned at [525f1d0](https://github.com/bnssaanirudh/BTIS/tree/525f1d04d80293e1324fbfe6f5ba27d6afda5c52/archives). No archival DOI has been assigned.
