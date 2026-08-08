import sys
from pathlib import Path


def create_cp_template(task_name):
    # 1. Create the new folder
    task_dir = Path(task_name)
    task_dir.mkdir(parents=True, exist_ok=True)

    # 2. Define the Problem Description Template
    markdown_content = f"""# {task_name.replace('_', ' ').title()}

## 1. Problem Description
[Explain what you are trying to solve in plain English]

## 2. Constraints & Variables
*   **Variables:** [What are we deciding?]
*   **Constraints:** [What are the rules/limits?]
*   **Objective:** [Are we maximizing profit, minimizing time, or just finding a valid solution?]

## 3. Results & Learnings
[What did you learn from this exercise? Paste a snippet of the output here.]
"""

    # 3. Define the Python Solution Template (Google OR-Tools boilerplate)
    python_content = f"""\"\"\"
Solution for: {task_name}
\"\"\"
from ortools.sat.python import cp_model

def main():
    # 1. Initialize the model
    model = cp_model.CpModel()

    # 2. Define Variables
    # x = model.NewIntVar(0, 10, 'x')

    # 3. Define Constraints
    # model.Add(x != 5)

    # 4. Define Objective (Optional)
    # model.Maximize(x)

    # 5. Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    # 6. Print Results
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(f"Solution found!")
        # print(f"x = {{solver.Value(x)}}")
    else:
        print("No solution found.")

if __name__ == '__main__':
    main()
"""

    # 4. Write the files to the new folder
    (task_dir / "problem_description.md").write_text(markdown_content)
    (task_dir / "solution.py").write_text(python_content)

    print(f"✅ Successfully created templates in: ./{task_name}")


if __name__ == "__main__":
    # Check if the user provided a folder name
    if len(sys.argv) < 2:
        print("Usage: python new_task.py <folder_name>")
        sys.exit(1)

    folder_name = sys.argv[1]
    create_cp_template(folder_name)
