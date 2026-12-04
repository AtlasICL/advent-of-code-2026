def distance_to(destination: str, start: str) -> int:
    """Returns the distance to the given marker from the start point."""
    LOOP = ['r', 'o', 'y', 'g', 'b', 'v']

    distance_travelled: int = 0
    match start:
        case 'r':
            start_idx = 0
        case 'o':
            start_idx = 1
        case 'y':
            start_idx = 2
        case 'g':
            start_idx = 3
        case 'b':
            start_idx = 4
        case 'v':
            start_idx = 5

    curr_idx = start_idx
    while True:
        curr_idx = (curr_idx + 1) % len(LOOP)
        distance_travelled += 1
        curr = LOOP[curr_idx]
        if curr == destination:
            return distance_travelled


def main():
    command: str = ""
    with open("day-02/input.txt", 'r') as f:
        command = f.readline().strip()

    curr_waypoint = 'r'
    total_travelled = 0
    for next_waypoint in command:
        total_travelled += distance_to(next_waypoint, curr_waypoint)
        curr_waypoint = next_waypoint

    print(total_travelled)

if __name__ == "__main__":
    main()