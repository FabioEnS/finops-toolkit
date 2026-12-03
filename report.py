import subprocess
import sys
from datetime import date

print("FinOps report for", date.today().isoformat())
print()

print("== Stray resources (us-east-1) ==")
subprocess.run([sys.executable, "find_strays.py"])

print()
print("== Daily spend, last 14 days ==")
subprocess.run([sys.executable, "daily_spend.py"])