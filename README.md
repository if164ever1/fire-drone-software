# Fire Drone Software Lab

Simulation-only software development environment for an autonomous fire-reconnaissance drone.

This repository is the software lab for Phase 1 of the Fire Drone project. The goal is to build and test the software foundation before using any physical drone, real incident coordinates, live fireground environment, or operational deployment.

Phase 1 is limited to simulation, local development, controlled software testing, documentation, and safety-oriented design.

---

## Project Purpose

The long-term goal of this project is to support fire service operations with a budget-conscious drone software platform that can assist with:

- fireground size-up support;
- scene reconnaissance;
- building observation;
- live video transmission research;
- telemetry logging;
- future computer vision experiments;
- future fire/smoke detection research.

The system is intended to help firefighters evaluate hazardous scenes without immediately placing personnel in high-risk areas.

At the current stage, this repository is **not** an operational emergency-response tool. It is a software development and simulation lab.

---

## Current Phase

### Phase 1 — Simulation-Only Development

Phase 1 focuses on building and testing the software stack using simulation tools.

Current Phase 1 scope includes:

- Ubuntu-based local development environment;
- Python 3.10 virtual environment;
- dependency management with `pip`;
- ArduPilot SITL preparation;
- MAVProxy preparation;
- MAVLink / pymavlink planning;
- simulated coordinate-based flight planning;
- simulated building-orbit behavior planning;
- mission API planning;
- telemetry and logging design;
- safety supervisor design;
- manual override concept design;
- video streaming research;
- computer vision research.

Phase 1 does **not** include:

- physical drone flight;
- live emergency deployment;
- real incident coordinates;
- autonomous operation over people or property;
- live fireground use;
- beyond-visual-line-of-sight operations;
- payload delivery;
- fire suppression operations;
- any code treated as field-ready.

---

## Safety and Legal Boundary

This repository must remain simulation-only until the software is tested, reviewed, and paired with a legally compliant drone platform.

Before any real-world flight, the project would require review of:

- FAA drone regulations;
- local fire department policy;
- department risk-management rules;
- incident command procedures;
- remote pilot certification requirements;
- airspace restrictions;
- privacy requirements;
- operational safety procedures;
- manual override behavior;
- lost-link behavior;
- geofence behavior;
- fail-safe behavior.

No code in this repository should be treated as ready for emergency operations.

---

## Target System Concept

The future fire-reconnaissance drone software platform is expected to include these major layers.

### 1. Flight Simulation Layer

Purpose: test flight logic without a physical drone.

Planned components:

- ArduPilot SITL;
- simulated aircraft model;
- MAVProxy;
- MAVLink telemetry;
- mission behavior testing.

### 2. Mission Control Layer

Purpose: send and manage flight commands in simulation.

Planned components:

- coordinate-based movement;
- takeoff commands;
- landing commands;
- waypoint navigation;
- simulated orbit around a structure or target area;
- return-to-launch logic;
- mission abort logic.

### 3. Safety Supervisor Layer

Purpose: prevent unsafe mission behavior during software testing.

Planned components:

- manual override concept;
- altitude limit checks;
- geofence awareness;
- simulated battery checks;
- link-loss behavior;
- emergency stop logic;
- mission-state validation.

### 4. Video and Vision Layer

Purpose: prepare for future visual reconnaissance and computer vision experiments.

Planned components:

- local video input testing;
- video stream pipeline experiments;
- fire/smoke detection research;
- object detection research;
- future thermal-camera integration planning;
- dataset limitation documentation.

### 5. Logging Layer

Purpose: record what the simulated drone and software are doing.

Planned components:

- flight logs;
- telemetry logs;
- error logs;
- mission reports;
- test results.

---

## Development Environment

Primary development environment:

- Ubuntu 22.04 LTS virtual machine;
- Python 3.10;
- Python virtual environment in `.venv`;
- Git and GitHub;
- future ArduPilot SITL installation;
- future MAVProxy installation;
- future MAVLink / pymavlink dependencies.

Recommended local project path:

```bash
~/Documents/Drone/fire-drone-software
```

---

## Current Verified Python Environment

The following state was verified during setup:

```text
Python: 3.10.12
pip: 25.3
setuptools: 79.0.1
wheel: imports successfully
Virtual environment: .venv
```

Important project rule:

Use `setuptools<80` for now because `colcon-core` may require `setuptools<80`. This matters if ROS-style tooling is installed on the same machine.

---

## Initial Setup

Move into the project folder:

```bash
cd ~/Documents/Drone/fire-drone-software
```

Update Ubuntu packages:

```bash
sudo apt update
sudo apt upgrade -y
```

Install the required Python virtual environment packages:

```bash
sudo apt install -y python3.10 python3.10-venv python3-pip
```

Create the Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

After activation, the terminal should show `(.venv)` at the beginning of the prompt.

Verify Python and pip:

```bash
which python
which pip
python --version
python -m pip --version
```

Expected path pattern:

```text
/home/if16/Documents/Drone/fire-drone-software/.venv/bin/python
/home/if16/Documents/Drone/fire-drone-software/.venv/bin/pip
```

Upgrade Python packaging tools inside the virtual environment using the project-safe version limits:

```bash
python -m pip install --upgrade --no-cache-dir "pip<26" "setuptools<80" wheel
```

Verify the environment:

```bash
python -m pip --version

python - <<'PY'
import setuptools
import wheel
print("setuptools:", setuptools.__version__)
print("wheel imported successfully")
PY
```

Run the dependency health check:

```bash
python -m pip check
```

Expected result:

```text
No broken requirements found.
```

---

## Requirements File

The current `requirements.txt` is intentionally minimal because the project is still in the setup phase.

Current baseline:

```text
packaging==26.2
```

Later, after each package is installed and tested successfully, dependencies should be added to `requirements.txt`.

Do not add large drone, computer vision, or simulation dependencies before they are actually installed and verified.

Future likely dependencies may include:

- `pymavlink`;
- `MAVProxy`;
- `opencv-python`;
- `numpy`;
- `fastapi`;
- `uvicorn`;
- `pytest`.

These should be added only when the project reaches the relevant step.

---

## Virtual Environment Troubleshooting

### Problem: `.venv` creation was interrupted

If `python3 -m venv .venv` was interrupted with `Ctrl+C`, the `.venv` folder may be incomplete.

Fix:

```bash
cd ~/Documents/Drone/fire-drone-software
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
```

### Problem: `ensurepip` failed

Example error:

```text
Error: Command '['/home/if16/Documents/Drone/fire-drone-software/.venv/bin/python3', '-m', 'ensurepip', '--upgrade', '--default-pip']' returned non-zero exit status 1.
```

This usually means Ubuntu's Python virtual environment bootstrap components are damaged, missing, or partially installed.

Repair sequence:

```bash
cd ~/Documents/Drone/fire-drone-software
rm -rf .venv

sudo dpkg --configure -a
sudo apt --fix-broken install -y
sudo apt update

sudo apt install --reinstall -y python3.10 python3.10-venv python3.10-distutils python3-pip-whl python3-setuptools-whl python3-pip

python3 -m venv .venv
source .venv/bin/activate

which python
which pip
python --version
python -m pip --version

python -m pip install --upgrade --no-cache-dir "pip<26" "setuptools<80" wheel
```

If the same error appears again, run this diagnostic command and save the full output:

```bash
rm -rf .venv
python3 -m venv .venv --without-pip
.venv/bin/python3 -m ensurepip --upgrade --default-pip -v
```

### Problem: `pip` crashes inside the virtual environment

If `pip --version` or `python -m pip install ...` crashes with unusual Python internal errors, test system Python outside the project folder:

```bash
deactivate 2>/dev/null || true
cd /tmp

python3 - <<'PY'
import sys
import re
import urllib.parse
import collections
import html.entities

print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("re file:", re.__file__)
print("urllib.parse file:", urllib.parse.__file__)
print("collections file:", collections.__file__)

print("Regex test:", re.compile("abc|def"))
print("URL test:", urllib.parse.urljoin("https://pypi.org/simple/", "pip/"))
print("ParseResult subclass test:", issubclass(urllib.parse.ParseResult, tuple))

print("SYSTEM PYTHON BASIC TEST PASSED")
PY
```

If this passes, system Python is likely healthy. Rebuild the project virtual environment:

```bash
cd ~/Documents/Drone/fire-drone-software

rm -rf .venv
unset PYTHONPATH
unset PYTHONHOME

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade --no-cache-dir "pip<26" "setuptools<80" wheel
python -m pip check
```

### Problem: local files shadow Python standard library modules

Check for dangerous filenames:

```bash
cd ~/Documents/Drone/fire-drone-software

find . -maxdepth 4 -type f \( -name "re.py" -o -name "sre_compile.py" -o -name "urllib.py" -o -name "parse.py" -o -name "collections.py" -o -name "html.py" -o -name "typing.py" -o -name "enum.py" -o -name "site.py" -o -name "pip.py" \)
```

If this command prints files, review them before continuing because they may interfere with Python imports.

---

## Recommended Repository Structure

The repository may be organized like this as the project grows:

```text
fire-drone-software/
├── README.md
├── requirements.txt
├── .gitignore
├── docs/
│   ├── setup/
│   ├── architecture/
│   └── troubleshooting/
├── src/
│   ├── mission_control/
│   ├── safety_supervisor/
│   ├── telemetry/
│   ├── video_streaming/
│   └── computer_vision/
├── tests/
├── scripts/
├── logs/
└── simulations/
```

Folder purpose:

| Folder | Purpose |
|---|---|
| `docs/` | Setup notes, architecture diagrams, troubleshooting notes, and design decisions |
| `src/mission_control/` | Mission planning, waypoint commands, takeoff, landing, orbit logic |
| `src/safety_supervisor/` | Failsafe checks, manual override logic, geofence logic, emergency stop planning |
| `src/telemetry/` | MAVLink telemetry parsing and logging |
| `src/video_streaming/` | Video pipeline experiments |
| `src/computer_vision/` | Fire, smoke, object, and scene-detection experiments |
| `tests/` | Unit tests and simulation behavior tests |
| `scripts/` | Helper scripts for setup, launch, and diagnostics |
| `logs/` | Local generated logs; should usually be excluded from Git |
| `simulations/` | SITL mission files and simulation notes |

---

## Recommended `.gitignore`

The `.venv` folder must not be committed to GitHub.

Recommended `.gitignore` content:

```gitignore
# Python virtual environments
.venv/
venv/
env/

# Python cache
__pycache__/
*.py[cod]
*.pyo

# Environment variable files
.env
.env.*

# Logs and runtime files
logs/
*.log

# Test/cache output
.pytest_cache/
.mypy_cache/
.coverage
htmlcov/

# Build artifacts
build/
dist/
*.egg-info/

# IDE/editor files
.vscode/
.idea/

# OS files
.DS_Store
Thumbs.db
```

---

## First Python Smoke Test

After activating the virtual environment, run:

```bash
python -c "print('Fire Drone Software Lab environment is working')"
```

Expected output:

```text
Fire Drone Software Lab environment is working
```

---

## Development Workflow

Recommended workflow for each development session:

```bash
cd ~/Documents/Drone/fire-drone-software
source .venv/bin/activate
```

Confirm the active Python environment:

```bash
which python
python --version
python -m pip --version
```

When installing packages, use:

```bash
python -m pip install <package-name>
```

Avoid plain `pip install` while troubleshooting. `python -m pip` makes it clear which Python interpreter is being used.

When finished working:

```bash
deactivate
```

---

## Git Workflow

Check repository status:

```bash
git status
```

Stage the documentation and dependency files:

```bash
git add README.md requirements.txt .gitignore
```

Commit the changes:

```bash
git commit -m "Document Python environment setup"
```

Push to GitHub:

```bash
git push
```

---

## Roadmap

### Step 1 — Local Development Environment

- Create Python virtual environment.
- Verify Python and pip.
- Add `.gitignore`.
- Add `requirements.txt`.
- Document setup errors and fixes.
- Confirm the project can be recreated from a clean checkout.

### Step 2 — Simulation Foundation

- Install and verify ArduPilot SITL.
- Install and verify MAVProxy.
- Start a basic simulated vehicle.
- Confirm MAVLink telemetry output.
- Save setup notes and screenshots.

### Step 3 — Mission Control Prototype

- Connect to the simulated drone through MAVLink.
- Read vehicle state.
- Send basic guided-mode commands.
- Test takeoff and landing in simulation.
- Test waypoint movement in simulation.

### Step 4 — Safety Supervisor Prototype

- Add manual override concept.
- Add altitude limit checks.
- Add simulated battery checks.
- Add link-loss logic design.
- Add mission abort behavior.

### Step 5 — Video and Computer Vision Research

- Test local video input.
- Build a simple video-processing pipeline.
- Research smoke/fire detection models.
- Document dataset and model limitations.

### Step 6 — Documentation and Review

- Add setup screenshots.
- Add troubleshooting notes.
- Add architecture diagrams.
- Add simulation test results.
- Review safety boundaries before any physical testing.

---

## Important Notes for Beginners

A Python virtual environment is a private Python workspace for this project. It allows this drone project to have its own Python packages without damaging the system Python installation.

The `.venv` folder should not be uploaded to GitHub. It can always be recreated locally.

If `.venv` creation is interrupted with `Ctrl+C`, delete the broken folder and recreate it:

```bash
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
```

Always wait until the terminal prompt returns before running the next command.

---

## Project Status

Current status: early setup and simulation-lab preparation.

The project currently focuses on environment setup, documentation, and preparation for ArduPilot SITL-based software development.

No operational drone software has been validated for field use.

---

## License

License not selected yet.

Before public release or collaboration, choose an appropriate license such as MIT, Apache-2.0, or GPL-3.0 depending on the intended use and contribution model.
