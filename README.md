# MagnaCore-MK10 · Transformer voltage regulation

Can the historical winding and loss figures support 35 V at 4 A? This study checks the claim against a phasor model and a separate transient simulation.

## Hardware and software

Historical winding notes, Python, Matplotlib and LTspice. The model assumes 220 V at 50 Hz and 722 primary turns to 115 secondary turns.

## Working principle

The ratio gives 35.04 V at no load. If copper loss is 25 W at 4 A, the effective secondary resistance is 1.5625 Ω. The resistive drop alone is 6.25 V.

## System design

The [equivalent circuit](Simulation/equivalent.cir) combines a magnetizing branch, an ideal transformer and secondary series impedance. The sweep compares two winding assumptions at two power factors.

## Results

At 4 A and unity power factor the phasor model predicts about 28.76 V. LTspice gives 28.752 V RMS. The 35 V figure is plausible at no load.

![Calculated loaded voltage, efficiency and regulation](Results/curves.png)

## Project files

[Assumptions and equations](Simulation/design.md) · [Python model](Simulation/model.py) · [Sweep](Results/load.csv) · [LTspice log](Results/equivalent.log) · [Test reduction](Tools/reduce_tests.py)

## How to run

```powershell
python -m pip install -r requirements.txt
python Simulation/model.py
python Tools/reduce_tests.py
python -m unittest discover -s Tests -v
```

Run `LTspice.exe -b Simulation/equivalent.cir` to generate a fresh log beside the deck. Compare it with the archived log in Results.

## Validation status and limitations

The tests check 404 sweep rows and a synthetic open-circuit and short-circuit example. The original operating conditions and raw measurements are incomplete. This study does not establish insulation safety, thermal margin or full-load rating.

[Automated checks](.github/workflows/checks.yml) · [Tests](Tests/)
