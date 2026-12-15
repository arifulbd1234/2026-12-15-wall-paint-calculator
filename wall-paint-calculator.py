# Day 70 - 2026-12-15 - Wall Paint Calculator
# Repo: 2026-12-15-wall-paint-calculator
# What it does: room er lomba, chowra ar uchchota (metre e) dile
# deyal er mot area hisab kore, dorja-janalar area bad diye, koy
# coat rong lagbe ar proti litre e koto square metre jay seta dile
# mot koto litre rong kinte hobe bole dey. Rong er dam dile mot
# khoroch o hisab kore.
# Useful for: basha rong korar age dokane giye kom-beshi rong kena
# erate, ar budget age theke jante.
#
# Usage:
#   python3 wall-paint-calculator.py --length 4 --width 3 --height 3 --openings 2 --coats 2
#       -> 4x3 metre room, 3 metre uchu, dorja-janala 2 sqm, 2 coat
#   python3 wall-paint-calculator.py --length 4 --width 3 --height 3 --price 900
#       -> litre proti dam dile mot khoroch o dekhabe
#   python3 wall-paint-calculator.py --test
#   python3 wall-paint-calculator.py   (interactive)
#
# Note: --coverage er default 10 sqm/litre ekta starting estimate;
# asol number ta rong er can er gaye lekha thake, seta diye change
# kore nile hisab aro sothik hobe.

import math
import sys


def wall_area(length, width, height, openings=0):
    """Deyal er area (sqm), dorja-janalar area bad diye."""
    if length <= 0 or width <= 0 or height <= 0:
        raise ValueError("room er map 0 er beshi hote hobe")
    if openings < 0:
        raise ValueError("dorja-janalar area negative hote parbe na")
    area = 2 * (length + width) * height - openings
    if area <= 0:
        raise ValueError("dorja-janalar area deyal er cheye beshi hoye geche")
    return area


def paint_litres(area, coats=2, coverage=10):
    """Koy litre rong lagbe: area x coat / proti litre coverage."""
    if coats <= 0:
        raise ValueError("coat kompokkhe 1 hote hobe")
    if coverage <= 0:
        raise ValueError("coverage 0 er beshi hote hobe")
    return area * coats / coverage


def show(length, width, height, openings=0, coats=2, coverage=10, price=None):
    area = wall_area(length, width, height, openings)
    litres = paint_litres(area, coats, coverage)
    print(f"Room: {length:g} x {width:g} metre, uchchota {height:g} metre")
    print(f"Rong korar deyal: {area:.1f} square metre"
          + (f" (dorja-janala {openings:g} sqm bad diye)" if openings else ""))
    print(f"{coats:g} coat er jonno lagbe: motamuti {litres:.1f} litre rong "
          f"({coverage:g} sqm/litre hishebe)")
    print(f"Kenar somoy {math.ceil(litres)} litre nile nirapod hobe.")
    if price:
        print(f"Litre proti {price:g} taka hole mot khoroch: "
              f"motamuti {litres * price:.0f} taka.")


def run_test():
    assert wall_area(4, 3, 3) == 42
    assert wall_area(4, 3, 3, openings=2) == 40
    assert paint_litres(40, coats=2, coverage=10) == 8
    assert paint_litres(40, coats=1, coverage=10) == 4
    assert math.ceil(paint_litres(42, coats=2, coverage=10)) == 9
    try:
        wall_area(4, 3, 3, openings=50)
        raise AssertionError("beshi openings e error howa uchit chilo")
    except ValueError:
        pass
    print("Sob test pass")


def ask_number(prompt):
    return float(input(prompt).strip())


def main(argv):
    if "--test" in argv:
        run_test()
        return
    opts = {}
    i = 1
    while i < len(argv):
        if argv[i].startswith("--") and i + 1 < len(argv):
            opts[argv[i][2:]] = float(argv[i + 1])
            i += 2
        else:
            i += 1
    if "length" in opts and "width" in opts and "height" in opts:
        show(opts["length"], opts["width"], opts["height"],
             openings=opts.get("openings", 0), coats=opts.get("coats", 2),
             coverage=opts.get("coverage", 10), price=opts.get("price"))
        return
    print("Wall Paint Calculator")
    length = ask_number("Room er lomba (metre): ")
    width = ask_number("Room er chowra (metre): ")
    height = ask_number("Room er uchchota (metre): ")
    openings = ask_number("Dorja-janalar mot area (sqm, na thakle 0): ")
    coats = ask_number("Koy coat rong diba (sadharonoto 2): ")
    show(length, width, height, openings=openings, coats=coats)


if __name__ == "__main__":
    main(sys.argv)
