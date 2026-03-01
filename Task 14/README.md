# 📊 CloudWatch Alarm (70% CPU → Auto Stop + Email)

## 📌 Project Overview

This project demonstrates automated monitoring and infrastructure control using AWS CloudWatch.

If EC2 CPU utilization exceeds 70%, the system automatically:
- Sends an email alert
- Stops the EC2 instance

---

## 🎯 Objective

To understand AWS monitoring and automation using:

- Amazon EC2
- Amazon CloudWatch
- Amazon SNS

---

## 🏗 Architecture

EC2 (CPU > 70%)
        ↓
CloudWatch Metric
        ↓
CloudWatch Alarm
        ↓
SNS (Email Alert)
        ↓
EC2 Stop Action

---

## 🛠 AWS Services Used

- **Amazon EC2** – Virtual server being monitored
- **CloudWatch** – Monitors CPU usage
- **Amazon SNS** – Sends email notification

---

## 🔄 Working Flow

1. CloudWatch continuously monitors EC2 CPU utilization.
2. If CPU usage exceeds 70%, the alarm state changes to ALARM.
3. SNS sends an email notification.
4. CloudWatch automatically stops the EC2 instance.

---

## 🔐 Alarm Configuration

- Metric: CPUUtilization
- Statistic: Average
- Period: 1 minute
- Threshold: Greater than 70%
- Action 1: Send SNS notification
- Action 2: Stop EC2 instance

---

## 📷 Proof of Implementation

- Screenshot 1: CloudWatch Alarm Configuration
- Screenshot 2: EC2 Stopped + Email Alert

---

## 🎓 Key Concepts Learned

- Infrastructure monitoring
- CloudWatch metrics
- Automated EC2 control
- Alarm-based actions
- AWS automation

---

## ✅ Conclusion

This project successfully demonstrates how AWS CloudWatch can automate infrastructure management. 

By monitoring CPU usage and triggering automatic stop actions, this setup helps prevent system overload and reduces unnecessary cloud costs.