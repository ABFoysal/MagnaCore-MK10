# MagnaCore-MK10

**Single-phase transformer study**

140 VA historical design, winding calculations and equivalent circuit.

![Project output](curves.png)

Calculated and simulated results; historical raw measurements incomplete.

## Project files

[LTspice](equivalent.cir) · [Calculations](model.py) · [Results](load.csv) · [Simulation log](equivalent.log)

<details>
<summary>Technical notes and reproduction instructions</summary>

Abul Bashar Foysal · Single-phase transformer reconstruction

![Calculated response](curves.png)

## What can be reconciled
Historical notes report 35 V, 4 A, 140 VA, about 722 and 115 turns, 3 W core loss and 25 W copper loss. The product of the two secondary ratings is consistent. Primary voltage, frequency, test currents, temperature, power factor and original raw readings are missing. Assuming 220 V and 50 Hz, the ratio predicts 35.04 V **at no load**. If 25 W was measured at 4 A, referred series resistance is 1.5625 Ω. Its drop alone is 6.25 V. The notes cannot establish 35 V at full load. At 230 V the ideal secondary would instead be 36.63 V. The familiar 140/(140+28) = 83.33% assumes 140 W actually delivered. The curves compute output from loaded voltage.

## Proposed construction model
Assume laminated silicon steel EI, 35 × 40 mm gross center section, stacking factor 0.893 and effective area 12.5 cm². Sine flux density is V/(4.44 f N A). Select a bobbin with at least 1,360 mm² usable winding window per side at assumed 35% copper fill. Check the actual lamination drawing and bobbin before accepting this combination. At 2 A/mm² nominal, 0.637 A primary and 4 A secondary need 0.319 and 2.0 mm². Evaluate AWG 22 and 14 enamelled copper with assumed mean lengths per turn of 240 and 280 mm. Copper resistivity 0.01724 Ω mm²/m at 20 °C, temperature coefficient 0.00393/K, assumed winding temperature 75 °C. Referred resistance is Rs + Rp/a². These geometry assumptions predict less loss than reported. Original wire size, mean length, temperature and test conditions would help resolve this. A regulated 35 V full-load target requires revisiting turns, fill and losses together. Insulation, thermal rise and saturation are unverified. Analytical study only.

## Equivalent circuit and test reduction
The primary shunt is Rc || jXm. The ideal transformer feeds R + jX on the secondary. Assume 60 mA magnetizing current and 0.4 Ω leakage reactance for sensitivity analysis. Neither is measured. For an open-circuit record use Rc = V²/P and Xm = V/sqrt(I²−(P/V)²). For a primary short-circuit test record use Z = V/I, R = P/I² and X = sqrt(Z²−R²), then divide each by a². Reject impossible records where P exceeds VI. The printed OC and SC cases are model predictions. No new mains tests were performed.

Run `python model.py > calculated.txt` with Matplotlib. The phasor solution resolves series drop parallel and perpendicular to terminal voltage. Regulation is 100(E/Vload−1). Compare the LTspice batch measurements from `LTspice.exe -b equivalent.cir` with the last unity-PF reported-loss row in load.csv. Expected real input is output plus 28 W. The linear approximation omits inrush, harmonics and excitation current through primary resistance.

[LTspice results](equivalent.log) · [Calculated values](calculated.txt) · [Load sweep](load.csv)

### Reduce historical test records

Run `python reduce_tests.py` to invert a synthetic pair of records. With independent primary-side data, supply `--oc V A W --sc V A W` using RMS voltage, RMS current and real power for each record. The script uses the historical turns ratio and rejects nonpositive and nonfinite inputs or unity and impossible power factors. The model assumes a nonzero reactive component. A round trip checks the algebra only. It cannot recover the missing historical test conditions.

The tests independently recompute the phasor magnitude for the reported-loss case and check voltage, current and input power against the LTspice log.

## Source checks

Install Python 3.12 or later. Run `python -m unittest discover -v` in this directory. The [GitHub workflow](.github/workflows/checks.yml) runs the same host checks. Hardware verification is separate.

</details>
