# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []

    for row in range(len(chart)):
        for seat in range(len(chart[row])):
            if chart[row][seat] == "O":
                seats.append((row + 1, seat + 1))

    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    spots = []

    for row in range(len(chart)):
        for seat in range(len(chart[row]) - size + 1):
            spot = []
            available = True

            for i in range(size):
                if chart[row][seat + i] != "O":
                    available = False

                spot.append((row + 1, seat + i + 1))

            if available:
                spots.append(spot)

    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def best_spot(chart, size):
    spots = all_spots(chart, size)

    best = None
    best_distance = None

    middle_row = (len(chart) + 1) / 2
    middle_seat = (len(chart[0]) + 1) / 2

    for spot in spots:
        row = spot[0][0]
        first_seat = spot[0][1]
        last_seat = spot[-1][1]

        if first_seat > 1:
            if chart[row - 1][first_seat - 2] != "O":
                continue

        if last_seat < len(chart[row - 1]):
            if chart[row - 1][last_seat] != "O":
                continue

        group_middle = (first_seat + last_seat) / 2

        distance = abs(row - middle_row) + abs(group_middle - middle_seat)

        if best is None or distance < best_distance:
            best = (row, first_seat)
            best_distance = distance

        elif distance == best_distance:
            if row > best[0] or (row == best[0] and first_seat < best[1]):
                best = (row, first_seat)

    return best

# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    new_chart = []

    for row in chart:
        new_chart.append(list(row))

    seated = {}
    waitlist = []
    group_sizes = {}

    for event in events:
        action = event[0]
        name = event[1]

        if action == "book":
            size = event[2]
            group_sizes[name] = size

            spot = best_spot(
                ["".join(row) for row in new_chart], size
            )

            if spot == None:
                waitlist.append(name)
            else:
                row = spot[0] - 1
                seat = spot[1] - 1

                seated[name] = spot

                for i in range(size):
                    new_chart[row][seat + i] = "X"
        elif action == "cancel":
            if name in seated:
                spot = seated[name]
                row = spot[0] - 1
                seat = spot[1] - 1
                size = group_sizes[name]

                for i in range(size):
                    new_chart[row][seat + i] = "O"

                del seated[name]
                del group_sizes[name]

            elif name in waitlist:
                waitlist.remove(name)
                del group_sizes[name]

            remaining = []

            for waiting_name in waitlist:
                size = group_sizes[waiting_name]

                spot = best_spot(
                    ["".join(row) for row in new_chart], size
                )

                if spot == None:
                    remaining.append(waiting_name)
                else:
                    row = spot[0] - 1
                    seat = spot[1] - 1

                    seated[waiting_name] = spot

                    for i in range(size):
                        new_chart[row][seat + i] = "X"

            waitlist = remaining

    final_chart = []

    for row in new_chart:
        final_chart.append("".join(row))

    return final_chart, seated, waitlist
# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    if len(shows) == 0:
        return []

    all_options = []
    all_distances = []

    for show in shows:
        chart = show[1]
        spots = all_spots(chart, size)

        valid_spots = []
        distances = []

        middle_row = (len(chart) + 1) / 2
        middle_seat = (len(chart[0]) + 1) / 2

        for spot in spots:
            row = spot[0][0]
            first_seat = spot[0][1]
            last_seat = spot[-1][1]

            if first_seat > 1:
                if chart[row - 1][first_seat - 2] != "O":
                    continue

            if last_seat < len(chart[row-1]):
                if chart[row - 1][last_seat] != "O":
                    continue

            group_middle = (first_seat + last_seat) / 2

            distance = abs(row - middle_row) + abs(group_middle - middle_seat)

            valid_spots.append((row, first_seat))
            distances.append(distance)

        if len(valid_spots) == 0:
            return None

        all_options.append(valid_spots)
        all_distances.append(distances)

    plans = []

    for i in range(len(all_options[0])):
        plans.append([
            [all_options[0][i]],
            0,
            all_distances[0][i]
        ])

    for show_index in range(1, len(shows)):
        new_plans = []

        for i in range(len(all_options[show_index])):
            spot = all_options[show_index][i]

            best_plan = None
            best_moves = None
            best_distance = None

            for old_plan in plans:
                path = old_plan[0]
                moves = old_plan[1]
                distance = old_plan[2]

                if path[-1] != spot:
                    moves += 1

                distance = distance + all_distances[show_index][i]

                if best_plan == None:
                    best_plan = path + [spot]
                    best_moves = moves
                    best_distance = distance

                elif moves < best_moves:
                    best_plan = path + [spot]
                    best_moves = moves
                    best_distance = distance

                elif moves == best_moves and distance < best_distance:
                    best_plan = path + [spot]
                    best_moves = moves
                    best_distance = distance

            new_plans.append([
                best_plan,
                best_moves,
                best_distance
            ])

        plans = new_plans

    best_plan = None
    best_moves = None
    best_distance = None

    for plan in plans:
        if best_plan == None:
            best_plan = plan[0]
            best_moves = plan[1]
            best_distance = plan[2]

        elif plan[1] < best_moves:
            best_plan = plan[0]
            best_moves = plan[1]
            best_distance = plan[2]

        elif plan[1] == best_moves and plan[2] < best_distance:
            best_plan = plan[0]
            best_moves = plan[1]
            best_distance = plan[2]

    return best_plan


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
