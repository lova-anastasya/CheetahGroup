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
## Project Structure

| File | Role |
| :--- | :--- |
| `main.py` | Program entry point that coordinates input and starts the countdown timer |
| `input_waktu.py` | Prompts for minutes and seconds, validates input, and calculates total seconds |
| `countdown_timer.py` | Formats remaining time and runs the countdown loop in the terminal |
| `README.md` | Project overview, setup instructions, usage example, structure, and reasoning |

```mermaid
flowchart TD
    A["Start (main.py)"] --> B["Prompt minutes & seconds (input_waktu.py)"]
    B --> C{"Valid input & total > 0?"}
    C -- "No" --> D["Show message / prompt again"]
    D --> B
    C -- "Yes" --> E["Format & count down each second (countdown_timer.py)"]
    E --> F["Display remaining time"]
    F --> G{"Remaining time == 00:00?"}
    G -- "No" --> E
    G -- "Yes" --> H["Show finished message & exit"]
```
    ## Usage Example

Run the program from the project root:

```text
python main.py
Masukkan jumlah menit : 0
Masukkan jumlah detik : 5

Timer dimulai...
Sisa waktu: 00:05
Sisa waktu: 00:04
Sisa waktu: 00:03
Sisa waktu: 00:02
Sisa waktu: 00:01
Sisa waktu: 00:00
Waktu habis!
```