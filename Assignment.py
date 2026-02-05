import json
import math
import os

# -----------------------------
# Euclidean distance
# -----------------------------
def euclidean(p1, p2):
    return ((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2) ** 0.5


def DeliveryAgentReport(i):
    print(f"Running test case {i}")

    # Build safe file path
    file_path = os.path.join(
        "Python Assignment(Delivery System Test Cases)",
        f"test_case_{i}.json"
    )

    with open(file_path, "r") as f:
        data = json.load(f)

    warehouses = data["warehouses"]   # dict
    agents = data["agents"]           # dict
    packages = data["packages"]       # list

    # -----------------------------
    # Initialize agent stats
    # -----------------------------
    agent_stats = {}
    for aid, pos in agents.items():
        agent_stats[aid] = {
            "position": pos,
            "packages_delivered": 0,
            "total_distance": 0.0
        }

    # -----------------------------
    # Assign and deliver packages
    # -----------------------------
    for pkg in packages:
        warehouse_pos = warehouses[pkg["warehouse"]]

        nearest_agent = None
        min_distance = float("inf")

        # Find nearest agent
        for aid, stats in agent_stats.items():
            d = euclidean(stats["position"], warehouse_pos)
            if d < min_distance:
                min_distance = d
                nearest_agent = aid

        agent = agent_stats[nearest_agent]

        # Distance calculations
        dist_agent_to_warehouse = euclidean(agent["position"], warehouse_pos)
        dist_warehouse_to_dest = euclidean(warehouse_pos, pkg["destination"])

        total_trip = dist_agent_to_warehouse + dist_warehouse_to_dest

        # Update agent stats
        agent["total_distance"] += total_trip
        agent["packages_delivered"] += 1
        agent["position"] = pkg["destination"]

    # -----------------------------
    # Generate report
    # -----------------------------
    report = {}
    best_agent = None
    best_efficiency = float("inf")

    for aid, stats in agent_stats.items():
        delivered = stats["packages_delivered"]
        total_dist = round(stats["total_distance"], 2)
        efficiency = round(total_dist / delivered, 2) if delivered else 0

        report[aid] = {
            "packages_delivered": delivered,
            "total_distance": total_dist,
            "efficiency": efficiency
        }

        if delivered and efficiency < best_efficiency:
            best_efficiency = efficiency
            best_agent = aid

    report["best_agent"] = best_agent

    # Save output
    output_file = f"report_test_case_{i}.json"
    with open(output_file, "w") as f:
        json.dump(report, f, indent=4)

    print(f"Report generated: {output_file}\n")


# -----------------------------
# Run test cases
# -----------------------------
for i in range(1, 11):
    DeliveryAgentReport(i)
