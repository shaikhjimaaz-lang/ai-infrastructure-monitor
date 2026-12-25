# AI Infrastructure Monitor

A Python-based infrastructure monitoring tool that collects CPU, RAM, and disk usage on Linux/WSL systems.

## Features

- Collects CPU usage.
- Monitors RAM usage and available memory.
- Monitors disk usage and free space.
- Saves timestamped metrics in metrics.csv.
- Generates alerts when CPU, RAM, or disk usage exceeds 85%.
- Saves alert history in alerts.csv.
- Runs continuously until stopped with CTRL+C.

## Technologies

- Python 3
- psutil
- CSV
- Linux / WSL
- Git and GitHub

## Installation

Clone this repository and enter its directory.

Create a virtual environment:

    python3 -m venv venv

Activate it:

    source venv/bin/activate

Install dependencies:

    python3 -m pip install -r requirements.txt

## Run the Project

    python3 monitor.py

Press CTRL+C to stop monitoring.

## Generated Files

- metrics.csv: Stores system measurements.
- alerts.csv: Stores threshold alerts.

These files are generated locally and excluded from Git.

## Current Limitations

- Uses rule-based threshold monitoring, not implemented AI analysis.
- Alerts may repeat while usage remains above 85%.
- Monitors the Linux/WSL environment, not the entire Windows host.
- No graphical dashboard currently.

## Future Improvements

- Alert cooldown and recovery detection.
- Infrastructure health analysis.
- Dashboard and visualization.
- AI-assisted analysis where it adds measurable value.
