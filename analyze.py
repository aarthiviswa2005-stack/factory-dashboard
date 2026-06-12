import json
from collections import defaultdict

with open('daikibo-telemetry-data.json') as f:
    data = json.load(f)

factory_downtime = defaultdict(int)
device_downtime = defaultdict(lambda: defaultdict(int))

for record in data:
    factory = record['location']['factory']
    device_type = record['deviceType']
    status = record['data']['status']
    if status == 'unhealthy':
        factory_downtime[factory] += 10
        device_downtime[factory][device_type] += 10

print("=== DOWNTIME PER FACTORY (minutes) ===")
for factory, mins in sorted(factory_downtime.items(), key=lambda x: -x[1]):
    print(f"{factory}: {mins} mins")

worst = max(factory_downtime, key=factory_downtime.get)
print(f"\n=== WORST FACTORY: {worst} ===")
for device, mins in sorted(device_downtime[worst].items(), key=lambda x: -x[1]):
    if mins > 0:
        print(f"  {device}: {mins} mins")
