import subprocess
import requests
import platform
import re

def ping_host(address):
    """
    Ping a host once and return latency + packet loss.
    Works on Linux
    """
    # Pick correct flag for your OS
    count_flag = "-n" if platform.system().lower() == "windows" else "-c"

    # Run ping once
    result = subprocess.run(["ping", count_flag, "1", address], capture_output=True, text=True)
    output = result.stdout

    # If ping fails, return 100% packet loss
    if result.returncode != 0:
        return {"latency": None, "packet_loss": 100}

    latency = None
    # Look for 'time=' or 'time<' in output (covers common OS formats)
    for line in output.splitlines():
        match = re.search(r"time[=<]\s*([0-9.]+)\s*ms?", line)
        if match:
            latency = float(match.group(1))
            break

    return {"latency": latency, "packet_loss": 0}


def get_host_location(ip):
    """
    Get the city and country of a host using ipinfo.io API.
    """
    url = f"https://ipinfo.io/{ip}/json"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            data = response.json()
            city = data.get("city", "Unknown")
            country = data.get("country", "Unknown")
            return f"{city}, {country}"
    except requests.RequestException:
        pass

    return "Location not found"
