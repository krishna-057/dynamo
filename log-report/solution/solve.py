import json
import re
from collections import Counter

paths, statuses, methods, ips, total = Counter(), Counter(), Counter(), set(), 0
with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        total += 1
        parts = line.split()
        ips.add(parts[0])
        statuses[parts[-2]] += 1
        m = re.search(r'"([A-Z]+) (\S+) ', line)
        if m:
            methods[m.group(1)] += 1
            paths[m.group(2)] += 1

top_path, top_path_requests = paths.most_common(1)[0]

with open("/app/report.json", "w") as out:
    json.dump(
        {
            "total_requests": total,
            "unique_ips": len(ips),
            "top_path": top_path,
            "top_path_requests": top_path_requests,
            "status_counts": dict(sorted(statuses.items())),
            "method_counts": dict(sorted(methods.items())),
        },
        out,
    )
print("wrote /app/report.json")
