# 🚨 Website Down Alert using Lambda (Canary) + SNS

## 📌 Project Overview
This project demonstrates automated website monitoring and alerting using AWS CloudWatch Synthetics (Canary) and Amazon SNS.

If a website becomes unavailable, an email alert is automatically sent.

---

## 🎯 Objective
To understand automated monitoring and alerting in AWS using:

- CloudWatch Synthetics (Canary)
- CloudWatch Alarms
- Amazon SNS
- AWS Lambda (used internally by Canary)

---

## 🏗 Architecture

Canary (Website Check)
        ↓
CloudWatch Metric
        ↓
CloudWatch Alarm
        ↓
SNS Topic
        ↓
Email Alert

---

## 🛠 AWS Services Used

- CloudWatch Synthetics – Website monitoring
- CloudWatch Alarms – Detect failures
- Amazon SNS – Send alert notifications
- AWS Lambda – Runs Canary scripts internally

---

## 🔄 Working Flow

1. Canary runs every 1 minute.
2. It checks website availability.
3. If website fails, CloudWatch records failure metric.
4. Alarm is triggered when failure > 0.
5. SNS sends an email alert.

---

## 📷 Proof of Implementation

- Screenshot 1: SNS Topic and Email Subscription
- Screenshot 2: Canary Running
- Screenshot 3: CloudWatch Alarm Created

---

## 🎓 Key Concepts Learned

- Synthetic monitoring
- Automated alerting
- CloudWatch metrics
- Event-driven notifications
- AWS monitoring architecture

---

## ✅ Conclusion

This project successfully implements an automated website monitoring system using AWS services.

If the monitored website becomes unavailable, the system automatically detects the failure and sends an alert email, ensuring high availability and proactive monitoring.