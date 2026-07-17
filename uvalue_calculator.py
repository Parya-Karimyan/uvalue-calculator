"""
Composite Wall U-value Calculator
---------------------------------
A command-line tool that calculates the thermal transmittance (U-value)
of a multi-layer wall. The user enters each layer's material, thickness,
and thermal conductivity.

Usage:
    python uvalue_calculator.py
"""

# ----------------------------------------------------------------------
# Default surface resistances (m²K/W)
# ----------------------------------------------------------------------
R_SI = 0.13    # inside surface resistance
R_SE = 0.04    # outside surface resistance


def get_positive_number(prompt, allow_zero=False):
    """Keep asking until the user enters a valid positive number."""
    while True:
        try:
            value = float(input(prompt))
            if value < 0:
                print("  Value cannot be negative.")
                continue
            if not allow_zero and value == 0:
                print("  Value must be positive (not zero).")
                continue
            return value
        except ValueError:
            print("  Invalid number. Try again.")


def get_layers():
    """Ask the user for each layer of the wall and return a list of dictionaries."""
    while True:
        try:
            n = int(input("Number of layers in the wall: "))
            if n < 1:
                print("  Please enter at least 1.")
                continue
            break
        except ValueError:
            print("  Invalid number. Try again.")

    layers = []
    for i in range(n):
        print(f"\n--- Layer {i+1} ---")

        name = input("  Name: ").strip()
        while name == "":
            print("  Name cannot be empty.")
            name = input("  Name: ").strip()

        thick_mm = get_positive_number("  Thickness (mm): ", allow_zero=False)
        conductivity = get_positive_number("  Thermal conductivity (W/m·K): ", allow_zero=False)

        layers.append({
            "name": name,
            "thickness_m": thick_mm / 1000.0,   # convert mm → m
            "conductivity": conductivity
        })
    return layers


def get_surface_resistances():
    """Return the inside and outside surface resistances."""
    use_default = input("Use standard values (R_si=0.13, R_se=0.04)? [Y/n]: ").strip().lower()
    if use_default in ("", "y", "yes"):
        return R_SI, R_SE

    r_si = get_positive_number(f"  R_si (inside) [default={R_SI}]: ", allow_zero=True)
    r_se = get_positive_number(f"  R_se (outside) [default={R_SE}]: ", allow_zero=True)
    return r_si, r_se


def print_results(layers, r_si, r_se):
    """Calculate U-value and print a nicely formatted table."""
    sum_r_layers = 0.0

    print("\n" + "=" * 50)
    print("  RESULTS")
    print("=" * 50)
    print(f"{'Layer':<20} {'Thick (mm)':<12} {'λ (W/mK)':<12} {'R (m²K/W)':<12}")
    print("-" * 50)

    for layer in layers:
        r = layer["thickness_m"] / layer["conductivity"]
        sum_r_layers += r
        print(f"{layer['name']:<20} {layer['thickness_m']*1000:<12.1f} "
              f"{layer['conductivity']:<12.3f} {r:<12.3f}")

    print("-" * 50)
    print(f"{'Sum of layers':<20} {'':<12} {'':<12} {sum_r_layers:<12.3f}")
    print(f"{'R_si (inside)':<20} {'':<12} {'':<12} {r_si:<12.3f}")
    print(f"{'R_se (outside)':<20} {'':<12} {'':<12} {r_se:<12.3f}")

    r_total = r_si + sum_r_layers + r_se
    u_value = 1.0 / r_total

    print("=" * 50)
    print(f"Total R-value = {r_total:.3f} m²K/W")
    print(f"U-value       = {u_value:.3f} W/m²K")
    print("=" * 50)


# ----------------------------------------------------------------------
# Main program
# ----------------------------------------------------------------------
print("=" * 50)
print("  COMPOSITE WALL U-VALUE CALCULATOR")
print("=" * 50)

layers = get_layers()
r_si, r_se = get_surface_resistances()
print_results(layers, r_si, r_se)