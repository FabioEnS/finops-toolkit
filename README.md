# FinOps Toolkit

Project four of my cloud/DevOps portfolio. A small set of scripts that answer one question: where is my AWS money going, and is anything running that shouldn't be?

## Goal

Turn the manual checks I do at the end of every session into repeatable tools, so costly leftovers get caught automatically.

## Planned Tools

1. Stray-resource finder: lists NAT gateways, Elastic IPs, and EKS clusters that are still running.
2. Daily spend report: pulls my AWS costs by day so I can spot unexpected charges.
3. Combined report: puts both together in one short summary.

## Status

FinOps Toolkit
Project four of my cloud/DevOps portfolio. A small set of Python scripts that answer one question: where is my AWS money going, and is anything running that shouldn't be?
I built it because I kept doing the same manual checks at the end of every session. The toolkit turns those checks into one command.
The Tools
Script
What it does
find_strays.py
Counts NAT gateways that are running, Elastic IPs that are allocated, and EKS clusters in us-east-1. These are the things that quietly keep costing money.
daily_spend.py
Asks AWS Cost Explorer for my cost on each of the last 14 days, prints one line per day, and adds up a total.
report.py
Runs both scripts one after the other under a dated header, so one command gives the full picture.
Setup
1.  Install Python 3.12 and the AWS library: python -m pip install boto3
2.  Sign in to AWS with SSO: aws sso login
3.  Tell the terminal which profile to use (PowerShell): $env:AWS_PROFILE = "your-sso-profile"
The scripts use the credentials from the environment, so no keys or profile names are stored in the code.
How to Run
python report.py
Or run a single tool: python find_strays.py or python daily_spend.py.
Sample Output
This is from a real run on my account. Everything is $0.00 except November 29, the day I ran a short EKS session for my observability project. The stray-resource counts are all zero because I destroy everything at the end of each session.
![Output of report.py](screenshots/report-output.png)
Permissions and Cost
The scripts only read from AWS. They do not create, change, or delete anything. Cost Explorer charges about one cent per API request, so running the report a few times costs next to nothing.
Issues Hit and How I Fixed Them
1. Python was not installed
Symptom: Typing python --version showed a Microsoft Store message instead of a version.
Fix: Installed Python with winget install Python.Python.3.12, then fully closed and reopened VS Code so the new command was found. A dropped internet connection interrupted the first download, so I ran the same command again. It reported the package was already installed.
2. pip was blocked by Windows
Symptom: pip failed with "application control policy has blocked this file".
Cause: A Windows security policy blocked the pip.exe file.
Fix: Ran pip through Python instead, with python -m pip install boto3, which works without that file.
3. Terminal forgot the AWS profile
Symptom: The scripts could not find credentials in a fresh terminal window.
Cause: The profile setting only lasts for the terminal window it was set in.
Fix: Set the profile again in each new terminal before running the scripts.
What I Would Add Next
• Check more regions, not only us-east-1.
• Flag idle load balancers, unattached storage volumes, and old snapshots.
• Warn when the daily spend goes over a set amount.
• Run the report automatically on a schedule and send the result by email.
Status
All three tools are built and working. No cloud resources are running.