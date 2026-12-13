# MagnaCore-MK10 · Transformer load regulation

Can a historical 35 V, 4 A transformer rating be reconciled with the winding ratio and reported losses? This study compares a phasor calculation with a transient model.

**LTspice · Python · AC circuit analysis**

![Linear equivalent at 50 Hz. The LTspice deck implements the ideal ratio with dependent sources.](Images/equivalent.svg)

*Linear equivalent at 50 Hz. The LTspice deck implements the ideal ratio with dependent sources.*

## Results

At unity power factor and 4 A, the calculation gives 28.755 V and LTspice gives 28.752 V RMS. Their close agreement validates the implementation under shared assumptions. The historical data cannot establish 35 V at full load.

![Calculated terminal voltage, regulation and efficiency for two winding assumptions and two power factors.](Results/curves.png)

*Calculated terminal voltage, regulation and efficiency for two winding assumptions and two power factors.*

## Key specifications

| Parameter | Design basis |
|---|---|
| Excitation | 220 V RMS at 50 Hz assumed |
| Turns | 722 primary and 115 secondary, approximate |
| Loss inputs | 3 W core and 25 W copper at assumed 4 A |
| Secondary impedance | 1.5625 Ω + j0.4 Ω |

## Working principle

The turns ratio gives 220 × 115 / 722 = 35.04 V unloaded. At 4 A the inferred copper resistance alone drops 6.25 V. The phasor solution also accounts for leakage reactance. Regulation uses the loaded voltage as denominator, and efficiency uses actual output power.

At the modeled operating point, output is 28.755 × 4 = 115.02 W. With 25 W copper loss and 3 W core loss, η = 115.02 / 143.02 = 80.42%. Regulation is (35.04 / 28.755 − 1) × 100 ≈ 21.86%. The 3 W assumption implies a shunt resistance of 220² / 3 ≈ 16.13 kΩ. See [assumptions](Simulation/design.md).

## Engineering files

[Assumptions and equations](Simulation/design.md) · [Python model](Simulation/model.py) · [Sweep](Results/load.csv) · [LTspice circuit](Simulation/equivalent.cir) · [LTspice log](Results/equivalent.log) · [Test reduction](Tools/reduce_tests.py) · [Tests](Tests/)

[Reproduction instructions](Docs/reproduce.md) · [Automated checks](.github/workflows/checks.yml)

## Verification and limitations

The earlier transformer was physically tested, but the raw readings and operating conditions are incomplete. Python checks 404 sweep rows and cross-checks LTspice. The linear model omits inrush, saturation and thermal rise.
