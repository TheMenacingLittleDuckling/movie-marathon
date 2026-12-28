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
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
