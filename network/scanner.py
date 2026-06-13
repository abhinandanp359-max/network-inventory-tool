import socket
import json
import csv
from datetime import datetime

COMMON_PORTS = {
    80: "HTTP",
    443: "HTTPS",
    22: "SSH"
}

def check_host(host):
    result = {"host": host, "reachable": False, "services": []}

    try:
        socket.gethostbyname(host)
        result["reachable"] = True

        for port, service in COMMON_PORTS.items():
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)

            if s.connect_ex((host, port)) == 0:
                result["services"].append(
                    {"port": port, "service": service}
                )

            s.close()

    except Exception:
        pass

    return result


def save_json(data):
    filename = f"report_{datetime.now():%Y%m%d_%H%M%S}.json"

    with open(filename, "w") as f:
        json.dump(data, f, indent=2)

    return filename


def save_csv(data):
    filename = f"report_{datetime.now():%Y%m%d_%H%M%S}.csv"

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(
            ["Host", "Reachable", "Port", "Service"]
        )

        for host in data:
            if host["services"]:
                for svc in host["services"]:
                    writer.writerow([
                        host["host"],
                        host["reachable"],
                        svc["port"],
                        svc["service"]
                    ])
            else:
                writer.writerow([
                    host["host"],
                    host["reachable"],
                    "",
                    ""
                ])

    return filename


if __name__ == "__main__":
    targets = input(
        "Enter hosts separated by commas: "
    ).split(",")

    results = []

    for target in targets:
        results.append(
            check_host(target.strip())
        )

    print(json.dumps(results, indent=2))

    print("JSON:", save_json(results))
    print("CSV :", save_csv(results))