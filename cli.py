import argparse
from utils.ping_tool import ping_host, get_host_location
from utils.file_handler import load_results, save_results
from colorama import Fore, Style
from tabulate import tabulate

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
        print(Fore.RED + f" Host {args.host} added.  Location: {location}" + Style.RESET_ALL)
    else:
        print(Fore.RED + " Please provide a host with --host" + Style.RESET_ALL)
        
# PING command - run ping test on a saved host
elif args.command == "ping":
    if args.host and args.host in results:
        res = ping_host(args.host)
        results[args.host].append(res)
        save_results(results)
        print(Fore.YELLOW + f" Pinged {args.host}: {res['latency']} ms, Packet Loss: {res['packet_loss']}%" + Style.RESET_ALL)
    else:
        print(Fore.RED + " Host not found. Add it first." + Style.RESET_ALL)
        
# REPORT command - show average latency & packet loss for all hosts
elif args.command == "report":
    table = []
    for host, tests in results.items():
        if tests:
            avg_latency = sum(t["latency"] for t in tests if t["latency"] is not None) / len(tests)
            avg_loss = sum(t["packet_loss"] for t in tests) / len(tests)
            location = get_host_location(host)
            table.append([host, location, f"{avg_latency:.2f} ms", f"{avg_loss:.1f}%"])
        else:
            table.append([host, "Unknown", "-", "-"])
    print(Fore.CYAN + tabulate(table, headers=["Host", "Location", "Avg Latency", "Avg Packet Loss"]) + Style.RESET_ALL)
    
# REMOVE command - delete a host from results
elif args.command == "remove":
    if args.host and args.host in results:
        del results[args.host]
        save_results(results)
        print(Fore.RED + f" Host {args.host} removed." + Style.RESET_ALL)
    else:
        print(Fore.BLACK + " Host not found." + Style.RESET_ALL)

# LIST command - show all saved hosts with location
elif args.command == "list":
    if results:
        print(Fore.CYAN + " Current Hosts:" + Style.RESET_ALL)
        for host in results.keys():
            location = get_host_location(host)
            print(Fore.RED + f" - {host} ({location})" + Style.RESET_ALL)
    else:
        print(Fore.YELLOW + " No hosts saved yet." + Style.RESET_ALL)
