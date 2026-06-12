# Ping & Latency Monitor CLI

A lightweight command-line tool for monitoring network latency and packet loss across multiple hosts. The application supports **Linux**, **macOS**, and **Windows**, storing results locally for easy reporting and analysis.

---

## Overview

Ping & Latency Monitor CLI helps system administrators, developers, and network engineers track the availability and performance of network hosts. It allows users to save hosts, run latency tests, view reports, and manage monitored endpoints from a simple command-line interface.

---

## Features

### Add Hosts

Save IP addresses or domain names that you want to monitor.

### Ping Hosts

Measure:

* Average latency (ms)
* Packet loss (%)
* Host availability

### List Hosts

Display all saved hosts along with their location information.

### Generate Reports

View monitoring results in clean Rich-powered tables for easy analysis.

### Remove Hosts

Delete hosts that are no longer needed from your monitoring list.

### Local Data Storage

All monitoring data is stored locally in JSON format for quick access and portability.

---

## Project Structure

```text
Ping-Latency-Monitor/
│
├── cli.py
│   └── Main entry point that handles user commands using argparse.
│
├── utils/
│   ├── ping_tool.py
│   │   └── Core logic for pinging hosts and retrieving location data
│   │      using the ipinfo.io API.
│   │
│   └── file_handler.py
│       └── Reads and writes monitoring data to results.json.
│
├── data/
│   └── results.json
│       └── Stores host information, latency measurements,
│           and packet loss statistics.
│
└── venv/
    └── Virtual environment containing project dependencies.
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ping-latency-monitor.git
cd ping-latency-monitor
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

### Add a Host

```bash
python cli.py add --host google.com
```

### Ping a Saved Host

```bash
python cli.py ping --host google.com
```

### List Saved Hosts

```bash
python cli.py list
```

### Generate a Report

```bash
python cli.py report
```

### Remove a Host

```bash
python cli.py remove --host google.com
```

---

## Example Report

```text
                    Ping Report
┏━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┓
┃ Host        ┃ Location      ┃ Avg Latency ┃ Avg Packet Loss ┃
┡━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━┩
│ google.com  │ United States │     24.00 ms│            0.0% │
│ github.com  │ United States │     35.00 ms│            0.0% │
│ example.com │ Canada        │     48.00 ms│            5.0% │
└─────────────┴───────────────┴─────────────┴─────────────────┘
```

---

## Data Storage

Results are stored in:

```text
data/results.json
```

Example:

```json
{
    "google.com": [
        {
            "latency": 24,
            "packet_loss": 0
        }
    ]
}
```

---

## Libraries Used

| Library      | Function                                         |
| ------------ | ------------------------------------------------ |
| `argparse`   | Handles CLI commands and arguments.              |
| `subprocess` | Executes system ping commands.                   |
| `platform`   | Detects OS type to choose the correct ping flag. |
| `requests`   | Fetches host location data from ipinfo.io.       |
| `rich`       | Formats monitoring data and status messages as styled terminal tables. |

---

## Technologies Used

* Python 3.x
* argparse
* subprocess
* platform
* requests
* tabulate
* colorama
* JSON
* ipinfo.io API

---

## Future Improvements

* Add timestamps for each ping result.
* Include average latency over multiple tests.
* Export reports to CSV or JSON formats.
* Add color-coded latency indicators (green/yellow/red).
* Schedule automatic monitoring intervals.
* Track historical latency trends and uptime statistics.
* Create a web dashboard for monitoring results.
* Add email or SMS alerts for host failures.

---

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push to your branch.
5. Open a Pull Request.

---

## License

This project is licensed under the MIT License.

---

## Author

**Elly Oyim**



## Acknowledgements

Special thanks to:

* The Python community for providing powerful open-source libraries.
* ipinfo.io for IP geolocation services.
* Moringa School for supporting hands-on software engineering projects.

---

### Why This Project?

Network reliability is critical for modern applications and services. This project provides a simple, lightweight, and cross-platform solution for monitoring host availability, latency, and packet loss directly from the command line. It demonstrates practical Python skills including API integration, file handling, system commands, data persistence, and CLI application development.
