"""
Three-Phase Power Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Conversions between kW, kVA, kVAR, line current and power factor
for three-phase motors, feeders and industrial loads.

Formulas:
    kVA  = sqrt(3) x V x I / 1000
    kW   = kVA x PF
    kVAR = sqrt(kVA^2 - kW^2)
    I    = kW x 1000 / (sqrt(3) x V x PF)
"""

import math


def kva_from_current(voltage_v, current_a):
    return math.sqrt(3) * voltage_v * current_a / 1000


def kw_from_kva(kva, power_factor):
    return kva * power_factor


def kvar_from_kw_kva(kw, kva):
    return math.sqrt(max(kva ** 2 - kw ** 2, 0))


def current_from_kw(kw, voltage_v, power_factor):
    return kw * 1000 / (math.sqrt(3) * voltage_v * power_factor)


def power_factor(kw, kva):
    return kw / kva if kva else 0


def main():
    print("=== Three-Phase Power Calculator ===")
    print("1. From voltage, current and PF")
    print("2. From kW, voltage and PF (find current)")
    choice = input("Choose option [1]: ").strip() or "1"
    voltage = float(input("Line voltage (V) [415]: ") or 415)
    pf = float(input("Power factor [0.85]: ") or 0.85)

    if choice == "2":
        kw = float(input("Load (kW): "))
        current = current_from_kw(kw, voltage, pf)
        kva = kw / pf
    else:
        current = float(input("Line current (A): "))
        kva = kva_from_current(voltage, current)
        kw = kw_from_kva(kva, pf)

    kvar = kvar_from_kw_kva(kw, kva)
    print(f"\nApparent power : {kva:.2f} kVA")
    print(f"Active power   : {kw:.2f} kW")
    print(f"Reactive power : {kvar:.2f} kVAR")
    print(f"Line current   : {current:.2f} A")
    print(f"Power factor   : {power_factor(kw, kva):.2f}")


if __name__ == "__main__":
    main()
