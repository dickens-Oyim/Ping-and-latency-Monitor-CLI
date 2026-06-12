import subprocess
import requests
import platform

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
    # Look for 'time=' or 'time<' in output (covers all OS formats)
    for line in output.splitlines():
        if "time=" in line or "time<" in line:
            try:
                # Extract latency value (remove 'ms' if present)
                latency_str = line.split("time=")[1].split(" ")[0].replace("ms", "")
                latency = float(latency_str)
            except:
                latency = None

    return {"latency": latency, "packet_loss": 0}


def get_host_location(ip):
    ip="197.248.224.217"
    """
    Get the city and country of a host using ipinfo.io API.
    """
    url = f"https://ipinfo.io/{ip}/json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        city = data.get("city", "Unknown")
        country = data.get("country", "Unknown")
        return f"{city}, {country}"
    else:
        return "Location not found"
