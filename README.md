# Give-code-face
CS 111 Assignment: Give Your Code a Face -Betty Quansah

Betty Paintsiwah Quansah, Cohort A, Grade Checker

How to run main.py.
   1.Open `main.py` in Python (for example, in Thonny) or in your terminal.
   2. Run the file (`python main.py` in terminal, or press **Run** in your editor).
   3. Type in the three course scores when asked.

Link to live app: https://three-score-grade-checker.lovable.app

## Test Results (Python vs. Live App)

| Test # | Input Type | Test Inputs (3 Course Scores) | `main.py` Output | Web App Output | Do they Match? |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Normal | `75, 82, 68` | Grades: B, A, B; Avg: 75.0; Overall: Pass | Grades: B, A, B; Avg: 75.0; Overall: Pass | Yes |
| 2 | Normal | `40, 45.3, 38` | Grades: F, F, F; Avg: 41.1; Overall: Fail | Grades: F, F, F; Avg: 41.1; Overall: Fail | Yes |
| 3 | Boundary | `50, 50, 50` | Grades: C, C, C; Avg: 50.0; Overall: Pass | Grades: C, C, C; Avg: 50.0; Overall: Pass | Yes |
| 4 | Boundary | `90, 80, 49` | Grades: A, B, F; Avg: 73.0; Overall: Pass | Grades: A, B, F; Avg: 73.0; Overall: Pass | Yes |
| 5 | Bad input | `-5, 70, 80` | Invalid score entered. Please crosscheck your scores. | Invalid score entered. Please crosscheck your scores. | Yes |

Part 3 Reflection
1. Kept vs. changed: Most logic—inputs, conditions, and checks—remains recognizable, while the interface changed from terminal text to a colourful, interactive web app.
2. Differences: The app never gave a different answer from my Python code during testing.
3. AI extras: The AI picked green and white colours unprompted, which was neither wrong nor unnecessary.
4. Users & changes needed: University students could use it, though I would make subject names flexible and adjust progression verdict rules to fit different university policies.
   
Optional challenge:
Yes the app still worked. Switching to PyScript worked with a brief initial "Loading Python…" load time.
