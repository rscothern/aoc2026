#! /usr/bin/python3
from map import Map, Pos


def count_squres(map: Map) -> int:
    squares = 0
    for ri, r in enumerate(map.map):
        for ci, c in enumerate(r):
            pairs = []
            if c == "#":
                seen = ci
                for j in range(ci+1, len(r)):
                    if r[j] == "#":
                        pairs.append((seen, j))

            for p in pairs:
                # find if each pair forms a square by transposing and checking
                tl = Pos(p[0], ri)
                tr = Pos(p[1], ri)
                width = tr.x - tl.x

                bl = Pos(tl.x, ri+width)
                br = Pos(tr.x, ri+width)

                if map.in_map(bl) and map.in_map(br) and map.get(bl) == "#" and map.get(br) == "#":
                    squares += 1

    return squares


def main():
    
    m = []
    with open("day3_input.txt", "r") as f:
        for line in f.readlines():
            row = line.strip()
            r = []
            for c in row:
                r.append(c)
            m.append(r)

    map = Map(m)
    map.draw()
    print(count_squres(map))

if __name__ == "__main__":
    main()