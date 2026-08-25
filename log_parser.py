import re
import json
from pathlib import Path
from datetime import datetime

def analyze_logs(log_path: str, output_path: str):
    log_file = Path(log_path)
    if not log_file.exists():
        print(f"Error: Log file not found at {log_path}")
        return

    print(f"Reading logs from {log_path}...")
    
    summary = {
        "scan_timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_lines_scanned": 0,
        "error_count": 0,
        "warning_count": 0,
        "info_count": 0,
        "critical_events": []
    }

    log_pattern = re.compile(r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) \[(INFO|WARNING|ERROR)\] (.*)")

    with open(log_file, "r") as f:
        for line in f:
            summary["total_lines_scanned"] += 1
            match = log_pattern.match(line.strip())
            if match:
                timestamp, level, message = match.groups()
                if level == "INFO":
                    summary["info_count"] += 1
                elif level == "WARNING":
                    summary["warning_count"] += 1
                    summary["critical_events"].append({"timestamp": timestamp, "level": level, "message": message})
                elif level == "ERROR":
                    summary["error_count"] += 1
                    summary["critical_events"].append({"timestamp": timestamp, "level": level, "message": message})

    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    with open(out_file, "w") as f:
        json.dump(summary, f, indent=4)

    print(f"Analysis complete! Incident report saved to {output_path}")

if __name__ == "__main__":
    analyze_logs("logs/sample_system.log", "output/incident_report.json")
