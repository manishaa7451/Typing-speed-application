# Typing Speed Test

A simple desktop typing test built with Python and Tkinter. Type the displayed paragraph, then see your words per minute (WPM), accuracy, and mistakes during a 60-second test.

## Features

- Randomly selected practice paragraphs
- 60-second countdown that starts with your first keystroke
- Live WPM, accuracy, and mistake statistics
- Results are frozen when the test ends
- Restart and Exit buttons
- Built with Python's standard library; no third-party packages required

## Technologies

- Python 3
- Tkinter for the graphical interface
- `time` for the countdown and elapsed-time calculations
- `random` for selecting practice paragraphs

## Installation

1. Install Python 3.10 or later from [python.org](https://www.python.org/downloads/). On Windows, enable **Add Python to PATH** during installation.
2. Clone this repository or download and extract the project files.
3. Open the project folder in Visual Studio Code.
4. (Optional) Create and activate a virtual environment:

	```powershell
	py -m venv .venv
	.venv\Scripts\Activate.ps1
	```

Tkinter is included with most standard Python installations. On some Linux distributions, install the system package `python3-tk` if Tkinter is missing. There are no pip packages to install.

## Run the application

From the project folder, run:

```powershell
py main.py
```

On macOS or Linux, use `python3 main.py` if `python` is not mapped to Python 3.

The timer begins when you enter your first character. Type the paragraph shown in the sample card. The test ends automatically after 60 seconds; choose **Restart Test** to try another paragraph.

## Project structure

```text
Typing-Speed-Test/
├── main.py
├── README.md
└── requirements.txt
```

## Project screenshots

Add screenshots of the running application here before publishing. For example:

```markdown
![Typing Speed Test application](screenshots/typing-speed-test.png)
```

## GitHub upload

Create an empty repository on GitHub, then run these commands from the project folder (replace the URL with your repository URL):

```powershell
git init
git add main.py README.md requirements.txt
git commit -m "Build typing speed test application"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Typing-Speed-Test.git
git push -u origin main
```