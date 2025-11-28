import matplotlib.pyplot as plt
import json
import os
from datetime import datetime


class PerformanceVisualizer:
    def __init__(self, log_file="performance_log.json"):
        self.log_file = log_file

    def load_logs(self):
        """Reads all log entries from the log file."""
        if not os.path.exists(self.log_file):
            raise FileNotFoundError("❌ Log file not found. Run monitoring first.")

        with open(self.log_file, "r") as f:
            return [json.loads(line) for line in f.readlines()]

    def plot_metric(self, metric_name):
        """Plots the selected metric from log file."""
        logs = self.load_logs()

        timestamps = []
        metric_values = []

        for entry in logs:
            timestamps.append(datetime.strptime(entry["timestamp"], "%Y-%m-%d %H:%M:%S"))
            metric_values.append(entry[metric_name])

        plt.figure(figsize=(10, 5))
        plt.plot(timestamps, metric_values, linewidth=2)

        plt.title(f"{metric_name.upper()} Usage Over Time")
        plt.xlabel("Time")
        plt.ylabel(metric_name.upper())
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def plot_all(self):
        """Plots CPU, memory, and disk usage together."""
        logs = self.load_logs()

        timestamps = [datetime.strptime(e["timestamp"], "%Y-%m-%d %H:%M:%S") for e in logs]

        cpu = [e["cpu"] for e in logs]
        memory = [e["memory"] for e in logs]
        disk = [e["disk"] for e in logs]

        plt.figure(figsize=(12, 6))
        plt.plot(timestamps, cpu, label="CPU", linewidth=2)
        plt.plot(timestamps, memory, label="Memory", linewidth=2)
        plt.plot(timestamps, disk, label="Disk", linewidth=2)

        plt.title("System Performance Over Time")
        plt.xlabel("Time")
        plt.ylabel("Usage (%)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()
