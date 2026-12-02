import boto3

REGION = "us-east-1"

ec2 = boto3.client("ec2", region_name=REGION)
eks = boto3.client("eks", region_name=REGION)

nat_gateways = ec2.describe_nat_gateways()["NatGateways"]
active_nats = [n for n in nat_gateways if n["State"] in ("available", "pending")]

addresses = ec2.describe_addresses()["Addresses"]
clusters = eks.list_clusters()["clusters"]

print("NAT gateways running:", len(active_nats))
print("Elastic IPs allocated:", len(addresses))
print("EKS clusters:", len(clusters))