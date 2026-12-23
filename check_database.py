
from utils.database import get_all_scans

records = get_all_scans()

print("\nSCAMSHIELD DATABASE CHECK")
print("=========================")

print("Total saved scans:", len(records))

for record in records:
    print(record)
