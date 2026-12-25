# Three-Phase Power Calculator

A three-phase power calculator by **Sumant Kumar**, Electrical Engineer, for conversions between kW, kVA, kVAR, line current, and power factor — the calculations used daily for motors, feeders, transformers, and industrial loads.

## Power Triangle

```
        kVA (apparent power)
       /|
      / |
     /  | kVAR (reactive power)
    /___|
    kW (active power)

Power factor = kW / kVA = cos(phi)
```

- **kW** does useful work (motors turning, heaters heating).
- **kVAR** magnetises motors and transformers but does no useful work.
- **kVA** is what cables, transformers, and DG sets must be sized for.

## Formulas

```
kVA  = sqrt(3) x V x I / 1000
kW   = kVA x PF
kVAR = sqrt(kVA^2 - kW^2)
I    = kW x 1000 / (sqrt(3) x V x PF)
```

## How to Run

Requires Python 3. No external packages are needed.

```bash
python three_phase_power.py
```

Choose to calculate from voltage/current/PF, or from kW/voltage/PF to find line current. Example: 415 V, 100 A, PF 0.85 gives 71.9 kVA, 61.1 kW, 37.9 kVAR. A 50 kW load at 415 V, PF 0.85 draws about 81.8 A.

## Practical Notes

- Low power factor increases current, cable losses, and electricity penalties — see the power factor correction calculator in my [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit).
- For motor shaft power, divide by motor efficiency to get electrical input kW.
- Always size cables and protection for kVA/current, not just kW.

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India, working in electrical maintenance and facility operations.

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE).
