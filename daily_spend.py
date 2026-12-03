import boto3
from datetime import date, timedelta

ce = boto3.client("ce", region_name="us-east-1")

end = date.today()
start = end - timedelta(days=14)

response = ce.get_cost_and_usage(
    TimePeriod={"Start": start.isoformat(), "End": end.isoformat()},
    Granularity="DAILY",
    Metrics=["UnblendedCost"],
)

total = 0.0
for day in response["ResultsByTime"]:
    amount = float(day["Total"]["UnblendedCost"]["Amount"])
    total += amount
    print(day["TimePeriod"]["Start"], f"${amount:.2f}")

print("Total for the period:", f"${total:.2f}")