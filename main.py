#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt."""

import os

PITCH = (
    "Meet The Kilo Lift: a full 1kg high-protein pizza with ~175g protein, "
    "baked in a home oven. Crust (300g): 180g bread flour, 100g 0% Greek "
    "yogurt, 20g whey isolate — chewy, blistered, golden. Sauce (120g): "
    "tomato passata, garlic, oregano, chilli. Cheese (180g): 120g low-fat "
    "mozzarella + 60g cottage cheese for a bubbling pull. Toppings (400g): "
    "200g chicken breast, 100g lean turkey mince, 50g peppers, 50g red "
    "onion. Shop-bought, simple, huge. One 125g slice: ~22g protein. "
    "Pizza night, now a protein meal."
)


def main() -> None:
    if not 1 <= len(PITCH) <= 600:
        raise ValueError(f"pitch length {len(PITCH)} outside 1-600 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PITCH)


if __name__ == "__main__":
    main()
