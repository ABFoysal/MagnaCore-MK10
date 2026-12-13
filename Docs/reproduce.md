# Reproduce the checks

[Project overview](../README.md)

Start in a disposable checkout at the repository root. Some examples regenerate tracked outputs.



```powershell
python -m pip install -r requirements.txt
python Simulation/model.py
python Tools/reduce_tests.py
python -m unittest discover -s Tests -v
```

Run `LTspice.exe -b Simulation/equivalent.cir` to generate a fresh log beside the deck. Compare it with the archived log in Results.
