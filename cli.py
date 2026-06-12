import argparse
from utils.ping_tool import ping_host, get_host_location
from utils.file_handler import load_results, save_results
from rich.console import Console
from rich.table import Table


console = Console()


def print_status(title, rows, style="cyan"):
    table = Table(title=title, title_style=f"bold {style}", header_style=f"bold {style}")
    table.add_column("Field", style="bold")
    table.add_column("Value")

    for field, value in rows:
        table.add_row(field, str(value))

    console.print(table)


def format_latency(latency):
    return "-" if latency is None else f"{latency} ms"

parser = argparse.ArgumentParser(description="Ping & Latency Monitor CLI")
parser.add_argument("command", choices=["add", "ping", "report", "remove", "list"])
parser.add_argument("--host", help="Host IP or domain")
# Parse the arguments from the command line
args = parser.parse_args()

# Load existing results from JSON file
results = load_results()

if args.command == "add":
    if args.host:
        results[args.host] = []
        save_results(results)
        location = get_host_location(args.host)
        print_status(
            "Host Added",
            [
                ("Host", args.host),
                ("Location", location),
            ],
            "green",
        )
    else:
        print_status("Missing Host", [("Message", "Please provide a host with --host")], "red")
        
# PING command - run ping test on a saved host
elif args.command == "ping":
    if args.host and args.host in results:
        res = ping_host(args.host)
        results[args.host].append(res)
        save_results(results)
        print_status(
            "Ping Result",
            [
                ("Host", args.host),
                ("Latency", format_latency(res["latency"])),
                ("Packet Loss", f"{res['packet_loss']}%"),
            ],
            "yellow",
        )
    else:
        print_status("Host Not Found", [("Message", "Host not found. Add it first.")], "red")
        
# REPORT command - show average latency & packet loss for all hosts
elif args.command == "report":
    table = Table(title="Ping Report", title_style="bold cyan", header_style="bold cyan")
    table.add_column("Host")
    table.add_column("Location")
    table.add_column("Avg Latency", justify="right")
    table.add_column("Avg Packet Loss", justify="right")

    for host, tests in results.items():
        if tests:
            successful_tests = [t for t in tests if t["latency"] is not None]
            avg_latency = (
                sum(t["latency"] for t in successful_tests) / len(successful_tests)
                if successful_tests
                else None
            )
            avg_loss = sum(t["packet_loss"] for t in tests) / len(tests)
            location = get_host_location(host)
            table.add_row(host, location, format_latency(avg_latency), f"{avg_loss:.1f}%")
        else:
            table.add_row(host, "Unknown", "-", "-")
    console.print(table)
    
# REMOVE command - delete a host from results
elif args.command == "remove":
    if args.host and args.host in results:
        del results[args.host]
        save_results(results)
        print_status("Host Removed", [("Host", args.host)], "green")
    else:
        print_status("Host Not Found", [("Message", "Host not found.")], "red")

# LIST command - show all saved hosts with location
elif args.command == "list":
    if results:
        table = Table(title="Current Hosts", title_style="bold cyan", header_style="bold cyan")
        table.add_column("Host")
        table.add_column("Location")
        table.add_column("Latest Latency", justify="right")
        table.add_column("Packet Loss", justify="right")

        for host, tests in results.items():
            location = get_host_location(host)
            latest_test = tests[-1] if tests else None
            latest_latency = format_latency(latest_test["latency"]) if latest_test else "-"
            packet_loss = f"{latest_test['packet_loss']}%" if latest_test else "-"
            table.add_row(host, location, latest_latency, packet_loss)
        console.print(table)
    else:
        print_status("Current Hosts", [("Message", "No hosts saved yet.")], "yellow")
