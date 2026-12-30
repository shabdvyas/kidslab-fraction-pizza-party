"""KidsLab Fraction Pizza Party - fractions you can almost taste."""
from fractions import Fraction

def pizza_picture(eaten, total):
    """Draw a pizza as slices: X = eaten, O = still there."""
    slices = ["X" if i < eaten else "O" for i in range(total)]
    return "[" + " | ".join(slices) + "]"

def describe(fraction):
    names = {2: "halves", 3: "thirds", 4: "quarters", 6: "sixths", 8: "eighths"}
    unit = names.get(fraction.denominator, f"{fraction.denominator}ths")
    return f"{fraction.numerator} of the {unit} ({fraction})"

def share_pizza(pizzas, friends):
    """Each friend's fair share as a Fraction of one pizza."""
    return Fraction(pizzas, friends)

def compare(a, b):
    if a == b:
        return f"{a} and {b} are equal"
    bigger = a if a > b else b
    return f"{bigger} is bigger ({a} vs {b})"

def equivalent(fraction, multiplier):
    return Fraction(fraction.numerator * multiplier,
                    fraction.denominator * multiplier)

def main():
    print("=== KidsLab Fraction Pizza Party ===")
    print("One pizza cut into 8 slices, 3 eaten:")
    print(" ", pizza_picture(3, 8), " You ate", describe(Fraction(3, 8)))
    print("\nAdding slices:")
    total = Fraction(1, 4) + Fraction(2, 4)
    print(f"  1/4 + 2/4 = {total}  (three quarters of a pizza)")
    total = Fraction(1, 2) + Fraction(1, 3)
    print(f"  1/2 + 1/3 = {total}  (find a common denominator: 6)")
    print("\nSame amount, different slices:")
    half = Fraction(1, 2)
    print(f"  1/2 = {equivalent(half, 2)} = {equivalent(half, 4)} (before simplifying)")
    print(f"  4/8 simplifies to {Fraction(4, 8)}")
    print("\nWhich is more?")
    print(" ", compare(Fraction(3, 4), Fraction(2, 3)))
    print(" ", compare(Fraction(2, 4), Fraction(1, 2)))
    print("\nSharing fairly:")
    for pizzas, friends in [(1, 4), (2, 4), (3, 6)]:
        print(f"  {pizzas} pizza(s) between {friends} friends: "
              f"each gets {share_pizza(pizzas, friends)} of a pizza")
    print("\nQuiz (answers shown):")
    print(f"  Q: 1/4 + 1/4 = ?  Answer: {Fraction(1, 4) + Fraction(1, 4)}")
    print("  Q: Half a pizza in eighths?  Answer: 4/8")

def extra_practice():
    """Mixed numbers, decimals, ordering and recipe scaling."""
    print("\n--- Extra Practice ---")
    def mixed_number(fraction):
        whole, rest = divmod(fraction.numerator, fraction.denominator)
        return f"{whole} and {rest}/{fraction.denominator}" if rest else str(whole)
    for fraction in [Fraction(7, 4), Fraction(9, 8), Fraction(6, 3)]:
        print(f"  {fraction} = {mixed_number(fraction)}")
    print("\nFractions as decimals:")
    for fraction in [Fraction(1, 2), Fraction(1, 4), Fraction(3, 4), Fraction(1, 5)]:
        print(f"  {fraction} = {float(fraction):.2f}")
    ordered = sorted([Fraction(2, 3), Fraction(1, 4), Fraction(5, 6), Fraction(1, 2)])
    print("\nSmallest to largest:", ", ".join(str(f) for f in ordered))
    print("\nScaling a recipe (double the ingredients):")
    recipe = {"flour (cups)": Fraction(3, 4), "milk (cups)": Fraction(1, 2),
              "sugar (cups)": Fraction(1, 4)}
    for item, amount in recipe.items():
        print(f"  {item}: {amount} -> doubled {amount * 2}")
    print("\nNumber line from 0 to 1 in quarters:")
    print("  0 ---- 1/4 ---- 1/2 ---- 3/4 ---- 1")
    print("Halfway between 0 and 1 is 1/2, also written as 2/4 or 4/8.")
    print("Quiz (answers shown):")
    print(f"  Q: 3/8 + 5/8 = ?  Answer: {Fraction(3, 8) + Fraction(5, 8)} (one whole pizza!)")
    print(f"  Q: Which is more, 5/6 or 2/3?  Answer: {compare(Fraction(5, 6), Fraction(2, 3))}")
    print("Great work, pizza mathematician!")

if __name__ == "__main__":
    main()
    extra_practice()
