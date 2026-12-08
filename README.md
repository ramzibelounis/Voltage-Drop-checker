# Voltage Drop Calculator

Recommends a copper cable section for a single-phase circuit,
keeping the voltage drop at or below 3%.

## How to run
Requires Python 3.

    python voltage_drop.py

## Example
Input: 230 V, 16 A, 40 m
Result: recommended section 4 mm² or higher

## Limitations
- Learning project, not for real installations
- Checks voltage drop only, not current capacity
- Single-phase copper, resistivity at 20 °C, reactance ignored
