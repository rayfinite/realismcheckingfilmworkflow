#!/usr/bin/env python3
"""Where the sun stands in each daytime scene, and which way shadows fall.

  python3 scripts/sun.py --lat 37 --date 08-23 7:00 12:00 13:40
  python3 scripts/sun.py --lat 37 --date 08-23 --left north 7:00 13:40     # what is on the left of a plan that you read as a map
  python3 scripts/sun.py --lat 37 --date 08-23 --wall 3 12:00              # length of the shadow of a 3 m wall

Hours are sun time: 12:00 is when the sun is highest. Clock time can be up to two hours later, so for
an invented place use sun time everywhere. Southern latitudes are negative. Good to about one degree."""
import argparse
from datetime import date
from math import asin, atan2, cos, degrees, pi, radians, sin, tan

NAMES = "north,north-east,east,south-east,south,south-west,west,north-west".split(",")
name = lambda a: NAMES[int((a % 360 + 22.5) // 45) % 8]

def sun(lat, day, hour):
    d, L, H = radians(23.44 * sin(2 * pi * (284 + day) / 365)), radians(lat), radians(15 * (hour - 12))
    up = asin(sin(L) * sin(d) + cos(L) * cos(d) * cos(H))
    side = atan2(cos(d) * sin(H), cos(H) * cos(d) * sin(L) - sin(d) * cos(L))
    return degrees(up), (degrees(side) + 180) % 360

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("hours", nargs="+", help="sun time, for example 7:00 or 13:40")
    p.add_argument("--lat", type=float, required=True, help="latitude in degrees, south is negative")
    p.add_argument("--date", required=True, help="month-day, for example 08-23")
    p.add_argument("--wall", type=float, default=3, help="height in metres to work out a shadow for")
    p.add_argument("--left", choices=["north", "east", "south", "west"], help="the compass side at the left edge of your plan")
    a = p.parse_args()
    m, d = map(int, a.date.split("-"))
    day = date(2025, m, d).timetuple().tm_yday
    for h in a.hours:
        hh, _, mm = h.partition(":")
        up, side = sun(a.lat, day, int(hh) + int(mm or 0) / 60)
        if up <= 0:
            print(f"{h:>6}  the sun is down")
            continue
        s = (side + 180) % 360
        line = f"{h:>6}  sun in the {name(side)}, {up:.0f} degrees up. Shadows point {name(s)}; a {a.wall:g} m wall throws {a.wall / tan(radians(up)):.1f} m"
        if a.left:
            t = radians(s - {"north": 0, "east": 90, "south": 180, "west": 270}[a.left])
            x, y = -cos(t), sin(t)     # on the plan: right and up
            w = [n for v, n in ((y, "up"), (-y, "down"), (x, "right"), (-x, "left")) if v > .38]
            line += f". On the plan: {' and '.join(w)}"
        print(line)

if __name__ == "__main__":
    main()
