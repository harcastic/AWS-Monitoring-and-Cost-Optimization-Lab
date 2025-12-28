# High CPU Alert Runbook

## Purpose
Step-by-step instructions to respond to High CPU alerts on an AWS EC2 instance, ensuring quick resolution and documentation.

---

## 1. Receive Alert
- Check CloudWatch alarms or notifications.
- Confirm which EC2 instance triggered the alert.

---

## 2. Connect to EC2
```bash
ssh -i <KEY>.pem ec2-user@<INSTANCE_PUBLIC_IP>
```
## 3. Run Diagnostics
``` bash 
top  #shows CPU usage per process
df -h #shows disk usage
journalctl -xe  #shows recent system logs/errors
```
## 4. Corrective actions to fix the problem:
```bash
1. kill <PID> #terminate a rogue process
2. systemctl restart <service>  #restart a stuck service
```