#! /usr/bin/python3

waypoints = "roygbv"

def load_program(filename: str) -> str:
    with open(filename, "r") as f:
        return f.read().strip()

def distance(start, end):
    # travel through 'roygbv' wrapping around
    start_idx = waypoints.find(start)
    end_idx = waypoints.find(end)
    if end_idx > start_idx:
        return end_idx - start_idx, waypoints[end_idx]
    else:
        new_pos = (len(waypoints) - (1+start_idx)) + 1 + end_idx
        return  new_pos, waypoints[end_idx]

def main():
    program = load_program("day2_input.txt")
    total_distance = 0
    pos = waypoints[0]

    for c in program:
        d, pos = distance(pos, c)
        total_distance += d

    print(total_distance)

if __name__ == "__main__":
    main()