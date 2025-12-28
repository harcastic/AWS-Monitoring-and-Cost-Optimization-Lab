# Standard Operating Procedure (SOP)  
## High CPU Alert on AWS EC2 Instances

---

### Version: 1.0  
### Author: Harsh Raj  
### Date: [28/12/2025]  
### Purpose:
This SOP provides a standardized, step-by-step procedure to respond to high CPU utilization alerts on AWS EC2 instances. It ensures consistent diagnosis, corrective actions, and documentation, minimizing downtime and operational impact.

---

## Scope
Applies to all EC2 instances monitored by AWS CloudWatch with CPU utilization alerts configured. This procedure covers:  
- Detection of high CPU usage  
- Diagnostics and analysis  
- Corrective actions  
- Documentation and reporting  

---

## Responsibilities
- **SRE / DevOps Engineer:** Execute the SOP steps to resolve the alert.  
- **Team Lead / Manager:** Review incident documentation and ensure adherence to SOP.

---

## Required Tools
- AWS Console with CloudWatch access  
- SSH access to EC2 instances  
- Python 3 with `boto3` (optional for automation)  
- Terminal / command-line interface  

---

## Procedure

### Step 1: Receive Alert
1. Monitor CloudWatch alarms or notifications (email, SNS, or Slack).  
2. Confirm which EC2 instance triggered the high CPU alert.  

### Step 2: Access the Instance
1. Connect via SSH using the key associated with the instance:
```bash
ssh -i <KEY>.pem ec2-user@<INSTANCE_PUBLIC_IP>
```
### Step 3: Run Diagnostics
```bash
#Check real-time CPU usage:
top

#Check disk usage:
df -h

#Check system logs for errors:
journalctl -xe
```
### Step 4: Identify Root Cause

Identify processes consuming high CPU from top.
Note the PID and process name.
Determine if process is expected (cron job, backup) or unexpected (stuck process).

### Step 5: Corrective Actions
```bash
#Terminate rogue process:
sudo kill -9 <PID>

#Restart stuck service:
sudo systemctl restart <service-name>

#Free disk space if necessary:
sudo rm /path/to/large/file
```
### Step 6: Verification

Confirm CPU utilization has normalized using top or CloudWatch metrics.
Ensure all critical services are running.

### Step 7: Documentation
---
1. Record the following details:
    Date & time of alert
    EC2 instance ID
    Root cause
    Actions taken
    Outcome & final CPU utilization
2. Save this in the incident log or append to this SOP for auditing.
---