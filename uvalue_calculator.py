"""
Composite Wall U-value Calculator
---------------------------------
A command-line tool to compute the total thermal resistance (R-value)
and U-value of a multi-layer wall. The user enters each layer's name,
thickness, and thermal conductivity. Surface resistances can be
customised or left at standard values (R_si=0.13, R_se=0.04).

Usage:
    python uvalue_calculator.py
"""

from typing import List, Dict, Tuple

# Standard surface resistances (m²K/W) according to ISO 6946
DEFAULT_R_SI = 0.13
DEFAULT_R_SE = 0.04


def get_layers() -> List[Dict]:
    """
    Ask the user to define the wall layers interactively.

    Returns
    -------
    list of dict
        Each dict has keys 'name', 'thickness', 'conductivity'.
    """
    while True:
        try:
            n = int(input("Enter the number of layers: "))
            if n < 1:
                print("Number of layers must be at least 1.")
                continue
            break
        except ValueError:
            print("Please enter a valid integer.")

    layers = []
    for i in range(n):
        print(f"\n--- Layer {i+1} ---")
        name = input("Name: ").strip()
        while name == "":
            print("Name cannot be empty.")
            name = input("Name: ").strip()

        # Get thickness (must be positive)
        while True:
            try:
                thickness = float(input("Thickness (m): "))
                if thickness <= 0:
                    print("Thickness must be positive.")
                    continue
                break
            except ValueError:
                print("Invalid number. Try again.")

        # Get conductivity (must be positive)
        while True:
            try:
                conductivity = float(input("Conductivity (W/m.K): "))
                if conductivity <= 0:
                    print("Conductivity must be positive.")
                    continue
                break
            except ValueError:
                print("Invalid number. Try again.")

        layers.append({
            "name": name,
            "thickness": thickness,
            "conductivity": conductivity
        })

    return layers


def get_surface_resistances() -> Tuple[float, float]:
    """
    Obtain inside and outside surface resistances from the user.

    Returns
    -------
    tuple (R_si, R_se)
    """
    print("\nSurface resistances:")
    use_default = input(
        f"Use default values (R_si={DEFAULT_R_SI}, R_se={DEFAULT_R_SE})? [Y/n]: "
    ).strip().lower()

    if use_default in ("", "y", "yes"):
        return DEFAULT_R_SI, DEFAULT_R_SE

    # Custom values
    while True:
        try:
            R_si = float(input(f"R_si (m²K/W) [default={DEFAULT_R_SI}]: ") or DEFAULT_R_SI)
            R_se = float(input(f"R_se (m²K/W) [default={DEFAULT_R_SE}]: ") or DEFAULT_R_SE)
            if R_si < 0 or R_se < 0:
                print("Resistances cannot be negative.")
                continue
            break
        except ValueError:
            print("Invalid number. Try again.")

    return R_si, R_se


def compute_results(layers: List[Dict], R_si: float, R_se: float) -> Tuple[float, float, List[float]]:
    """
    Calculate the total R-value and U-value of the wall.

    Parameters
    ----------
    layers : list of dict
    R_si : float
        Inside surface resistance.
    R_se : float
        Outside surface resistance.

    Returns
    -------
    tuple (R_total, U_value, layer_resistances)
    """
    layer_resistances = []
    sum_R = 0.0
    for layer in layers:
        R = layer["thickness"] / layer["conductivity"]
        layer_resistances.append(R)
        sum_R += R

    R_total = R_si + sum_R + R_se
    U_value = 1 / R_total if R_total != 0 else float("inf")
    return R_total, U_value, layer_resistances


def print_results(layers: List[Dict], R_si: float, R_se: float,
                  R_total: float, U_value: float, layer_resistances: List[float]) -> None:
    """Print a formatted summary of the calculation."""
    print("\n" + "=" * 50)
    print("RESULTS".center(50))
    print("=" * 50)
    print(f"{'Layer':<15} {'Thickness (m)':<15} {'Cond. (W/m.K)':<15} {'R (m²K/W)':<15}")
    print("-" * 50)
    for layer, R in zip(layers, layer_resistances):
        print(f"{layer['name']:<15} {layer['thickness']:<15.3f} {layer['conductivity']:<15.3f} {R:<15.3f}")
    print("-" * 50)
    print(f"{'Sum of layers':<15} {'':<15} {'':<15} {sum(layer_resistances):<15.3f}")
    print(f"{'R_si (inside)':<15} {'':<15} {'':<15} {R_si:<15.3f}")
    print(f"{'R_se (outside)':<15} {'':<15} {'':<15} {R_se:<15.3f}")
    print("=" * 50)
    print(f"Total R-value = {R_total:.3f} m²K/W")
    print(f"U-value       = {U_value:.3f} W/m²K")
    print("=" * 50)


def main():
    """Main program loop."""
    print("=" * 50)
    print(" COMPOSITE WALL U-VALUE CALCULATOR ".center(50, "="))
    print("=" * 50)

    while True:
        layers = get_layers()
        R_si, R_se = get_surface_resistances()
        R_total, U_value, layer_resistances = compute_results(layers, R_si, R_se)
        print_results(layers, R_si, R_se, R_total, U_value, layer_resistances)

        again = input("\nCalculate another wall? [y/N]: ").strip().lower()
        if again not in ("y", "yes"):
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()