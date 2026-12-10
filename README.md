# CheetahGroup
Simple Countdown Timer
## Development Team

| Name | NIM | Role | Contribution |
| --- | --- | --- | --- |
| Dhea Anastasya Lova Makadada | 260211060092 | Project Maintainer | Reviewing and merging Pull Requests, `README.md`, and repository integration |
| Maylaf Chantika Eugenia Najoan | 260211060068 | Contributor | Documenting and validating `input_waktu.py` |
| Annette Mary Aurelie | 260211060059 | Contributor | Documenting countdown logic and team contributions |

## Description
CheetahGroup is a command-line Python countdown timer application designed for students and everyday users who need a straightforward timer in the terminal. Users enter a duration in minutes and seconds, have their input validated, and watch the countdown run until completion.

## Features
- Accepts user input for countdown duration (minutes and seconds)
- Validates numeric and non-negative time values before starting
- Displays real-time countdown progress in the terminal
- Modular code structure separating time input, countdown execution, and program entry point

## Prerequisites
- **Python:** Python 3.x installed on your system
- **Dependencies:** None (uses Python standard library modules only)

## How to Run
Run the following commands in your terminal:

```bash
git clone https://github.com/lova-anastasya/CheetahGroup.git
cd CheetahGroup
python main.py
```
## Solution Reasoning

### Problem
Users running the terminal countdown timer need a clear, reliable way to enter minutes and seconds, catch invalid or zero/negative durations, and watch time count down second by second until completion without crashing or confusing output.

### Idea
Split the countdown timer into focused modules with clear responsibilities—handling input and validation separately from formatting and counting down—coordinated by a single entry point (`main.py`).

### Steps
1. `main.py` starts the program and calls the input logic to get a valid total duration in seconds.
2. `input_waktu.py` prompts the user for minutes and seconds, validates the values, and converts them into total seconds (re-prompting or rejecting invalid/non-positive inputs).
3. `countdown_timer.py` formats remaining seconds as `MM:SS`, prints updates each second, and displays a completion message when finished.

### Reasoning
* **Separation of concerns:** Keeping input validation (`input_waktu.py`) separate from display and loop timing (`countdown_timer.py`) makes each part easier to read, test, and maintain.
* **Predictable formatting:** Formatting remaining time consistently (such as `MM:SS`) makes countdown ticks easy to scan in the terminal.
* **Guardrails on invalid time:** Rejecting non-numeric, negative, or `00:00` durations prevents infinite loops or immediate no-op timers.

### Evidence and Limitations
* **Evidence:** Manual terminal runs with valid inputs, boundary values, and invalid inputs confirm prompts, countdown ticks, and final completion output behave as expected.
* **Limitations:** Terminal `time.sleep(1)` timing can experience minor drift under heavy system load, and the CLI interface does not support pause/resume or graphical notifications.

| Test Case | Input (Minutes, Seconds) | Expected Result | Actual Result |
| :--- | :--- | :--- | :--- |
| Standard countdown | `0`, `5` | Counts down `00:05` to `00:00` and shows finished message | Matches expected |
| Minutes + seconds | `1`, `30` | Starts at `01:30` and counts down each second to `00:00` | Matches expected |
| Zero total time | `0`, `0` | Rejected / prompted again instead of starting a 0-second timer | Matches expected |
| Negative value | `-1`, `10` | Rejected / prompted again | Matches expected |
| Non-numeric input | `abc`, `5` | Handled safely without an unhandled crash | Matches expected |