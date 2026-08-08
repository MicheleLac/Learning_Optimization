"""
Solution for: store_schedule
"""

from ortools.sat.python import cp_model


def main():
    # 1. Initialize the model
    model = cp_model.CpModel()

    # 2. Define Variables
    employees = {
        "Phil": ["Restocker"],
        "Emma": ["Cashier", "Restocker"],
        "David": ["Cashier", "Restocker"],
        "Rebecca": ["Cashier"],
    }

    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]

    shifts = ["Morning", "Afternoon", "Evening"]

    roles = ["Cashier", "Restocker"]

    schedule = {
        e: {
            r: {
                d: {s: model.new_bool_var(f"schedule_{e}_{r}_{d}_{s}") for s in shifts}
                for d in days
            }
            for r in roles
        }
        for e in employees
    }

    # 3. Define Constraints
    # There has to be a cashier scheduled at all times
    for d in days:
        for s in shifts:
            model.add(sum(schedule[e]["Cashier"][d][s] for e in employees) == 1)

    # For the restocking task we only need to schedule an employee for a single shift every day.
    for d in days:
        model.add(
            sum(schedule[e]["Restocker"][d][s] for e in employees for s in shifts) == 1
        )

    # This [restocking] can be any shift, but two restocking shifts cannot be scheduled one after the other.
    # Meaning that there is no restocking both in the evening and in the morning
    # So for each pair of evening-morning shifts the restocking shif sum has to be at most one
    for i in range(len(days) - 1):
        model.add(
            sum(
                schedule[e]["Restocker"][days[i]]["Evening"]
                + schedule[e]["Restocker"][days[i + 1]]["Morning"]
                for e in employees
            )
            <= 1
        )

    # An employee that is qualified in both roles can still only be assigned to one role per shift.
    for e in employees:
        for d in days:
            for s in shifts:
                model.add(sum(schedule[e][r][d][s] for r in roles) <= 1)

    # Some employees are qualified to do either role, but others can only be a cashier, or a restocker.
    for e in employees:
        for r in roles:
            for d in days:
                for s in shifts:
                    if r not in employees[e]:
                        model.add(schedule[e][r][d][s] == 0)

    # Employees cannot work more than 8 hours per day, which is 2 shifts. If they do work 2 shifts in a day, we must ensure that there is no idle time between these shifts—in other words, we can’t schedule them on both the morning and the evening shifts of the same day, as they would be idle for 4 hours during the afternoon shift.
    for e in employees:
        for d in days:
            model.add(
                sum(
                    schedule[e][r][d]["Morning"] + schedule[e][r][d]["Evening"]
                    for r in roles
                )
                <= 1
            )

    # 4. Define Objective (Optional)
    # model.Maximize(x)

    # 5. Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    # 6. Print Results
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(f"Solution found!")
        print(solver.value(schedule["Phil"]["Restocker"]["Monday"]["Afternoon"]))
    else:
        print("No solution found.")


if __name__ == "__main__":
    main()
