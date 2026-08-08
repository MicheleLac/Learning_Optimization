# Constraint Programming & Optimization Portfolio
   

![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Google OR-Tools](https://img.shields.io/badge/Google_OR--Tools-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active_Learning-success?style=for-the-badge)

Welcome to my Constraint Programming (CP) portfolio. I built this repository to document my journey from solving basic logic puzzles to modeling complex, real-world scheduling and routing problems. 

<!-- This is a living portfolio of **"Learning in Public,"** showcasing my ability to translate ambiguous business requirements into strict mathematical constraints and executable code. -->

---

## 🧠 Tech Stack & Tools
* **Languages:** Python
* **Solvers & Libraries:** Google OR-Tools, CP-SAT Solver, Gurobi
* **Data Handling:** Pandas, NumPy
* **Architecture:** Custom scaffolding scripts for automated environment setup

---

## 📂 Repository Structure

My work is divided into increasing levels of complexity:

| Directory | Theme | Description |
| :--- | :--- | :--- |
| `📁 00_basic_concepts`| **Knowledge base** | Here I'll collect books' summaries, personal notes and blog posts that I consider useful and provide basic understanding of the math behind the models|
| `📁 01_logic_puzzles` | **Foundations** | Classic constraint problems (Sudoku, N-Queens, Graph Coloring) to master solver syntax and basic variable declaration. |
| `📁 02_scheduling` | **Resource Allocation** | Real-world business cases like employee shift scheduling, minimizing overtime, and ensuring fair weekend distributions. |
| `📁 03_routing_packing` | **Logistics** | Knapsack problems, bin packing, and vehicle routing optimization. |

---

<!-- ## 🚀 Highlights & Featured Models

Here are a few of the most interesting models in this repository:

### 1. The Nurse Scheduling Problem
* **Objective:** Assign shifts to a pool of nurses.
* **Constraints:** No back-to-back shifts (e.g., night shift followed by morning shift), everyone gets at least one weekend off per month, and total hours must be balanced across the staff.
* **Link:** [View the Notebook](./02_scheduling/nurse_scheduling) *(Update this link later)*

### 2. The Diet Optimization Problem
* **Objective:** Minimize the cost of a daily diet while hitting exact macronutrient and vitamin requirements.
* **Constraints:** Calories $\ge 2000$, Protein $\ge 150g$, while keeping total grocery cost as low as mathematically possible.
* **Link:** [View the Notebook](./03_routing_packing/diet_problem) *(Update this link later)* -->

---

## ⚙️ (Automatic) Scaffolding

The structure of the repo is standardized and is created by the custom CLI scaffolding tool. 

Whenever I start a new problem, I run:
```bash
python new_task.py <problem_name>