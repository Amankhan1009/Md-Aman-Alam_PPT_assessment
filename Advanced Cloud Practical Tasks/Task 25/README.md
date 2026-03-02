# 🌍 Task 1 — Multi-Region Highly Available Web Application (AWS)

## 📌 Project Objective

The objective of this project is to design and deploy a highly available, fault-tolerant, and scalable web application across multiple Availability Zones in AWS using:

- Amazon VPC
- Public & Private Subnets
- Internet Gateway (IGW)
- NAT Gateway
- Amazon EC2
- Application Load Balancer (ALB)
- Auto Scaling Group (ASG)
- Amazon S3
- Amazon CloudWatch

---

# 🏗️ Architecture Overview

User  
⬇  
Application Load Balancer (Public Subnets)  
⬇  
Target Group  
⬇  
EC2 Instances (Private Subnets across 2 AZs)  
⬇  
NAT Gateway → Internet  

Static Assets → Amazon S3  
Monitoring → Amazon CloudWatch  
Scaling → Auto Scaling Group  

---

# 🛠️ Implementation Steps

---

## 1️⃣ Create Custom VPC

- VPC Name: `My-VPC`
- CIDR Block: `10.0.0.0/16`
- Tenancy: Default

---

## 2️⃣ Create Subnets

### Public Subnets
| Subnet Name | CIDR | AZ |
|-------------|-------|----|
| Public-Subnet-1 | 10.0.1.0/24 | AZ-a |
| Public-Subnet-2 | 10.0.2.0/24 | AZ-b |

### Private Subnets
| Subnet Name | CIDR | AZ |
|-------------|-------|----|
| Private-Subnet-1 | 10.0.3.0/24 | AZ-a |
| Private-Subnet-2 | 10.0.4.0/24 | AZ-b |

---

## 3️⃣ Configure Internet Gateway (IGW)

- Created `My-IGW`
- Attached to `My-VPC`
- Public Route:
  - `0.0.0.0/0 → Internet Gateway`

---

## 4️⃣ Configure NAT Gateway

- Created in Public Subnet
- Allocated Elastic IP
- Private Route:
  - `0.0.0.0/0 → NAT Gateway`
- Associated with Private Subnets

---

## 5️⃣ Launch EC2 Instances

- AMI: Amazon Linux 2
- Instance Type: t2.micro
- Deployed in Private Subnets
- Public IP: Disabled

### Security Groups

**ALB Security Group**
- HTTP (80) → 0.0.0.0/0

**EC2 Security Group**
- HTTP (80) → ALB Security Group
- SSH (22) → My IP

---

## 6️⃣ Create Target Group

- Target Type: Instances
- Protocol: HTTP
- Port: 80
- Registered both EC2 instances
- Health Check: Passed

---

## 7️⃣ Create Application Load Balancer

- Type: Internet-facing
- Subnets: Public-Subnet-1 & Public-Subnet-2
- Listener: HTTP (Port 80)
- Attached to Target Group

---

## 8️⃣ Configure Auto Scaling Group

### Launch Template
- Amazon Linux 2
- Instance Type: t2.micro
- Security Group: Web-SG

### User Data Script

```bash
#!/bin/bash
yum update -y
yum install httpd -y
systemctl start httpd
echo "Hello from Auto Scaling Instance" > /var/www/html/index.html
```

### Auto Scaling Configuration

- Minimum Instances: 2
- Desired Capacity: 2
- Maximum Instances: 4
- Attached to Target Group
- Deployed in Private Subnets

Ensures high availability and automatic scaling under load.

---

## 9️⃣ Create Amazon S3 Bucket

- Bucket Name: `my-static-assets`
- Region: Same as VPC
- Uploaded static files (CSS, images, JS)
- Used for storing static web content

---

## 🔟 Configure CloudWatch Alarm

- Metric: EC2 CPUUtilization
- Condition: Greater than 70%
- Used for performance monitoring

CloudWatch monitors instance performance and triggers alerts.

---

# 🧪 Testing the Application

- Copied ALB DNS Name
- Opened it in browser
- Verified application loads successfully
- Confirmed load balancing between instances
- Verified target group health status

---

# 🔐 Security Design

- EC2 instances deployed in Private Subnets
- No Public IP assigned to instances
- Access allowed only through ALB
- NAT Gateway used for secure outbound internet
- Security Groups restrict inbound traffic

---

# ⚡ High Availability Features

✔ Multi-AZ deployment  
✔ Load Balancing  
✔ Auto Scaling  
✔ Health Checks  
✔ Private Networking  
✔ Monitoring & Alerts  

---

# 📊 Component Summary

| Service | Purpose |
|----------|----------|
| VPC | Isolated network environment |
| Subnets | Resource segregation |
| IGW | Public internet access |
| NAT Gateway | Private outbound internet |
| EC2 | Web servers |
| ALB | Traffic distribution |
| Target Group | Health monitoring |
| ASG | Automatic scaling |
| S3 | Static storage |
| CloudWatch | Monitoring & alerts |

---

# 🎓 Learning Outcomes

- Designed multi-tier AWS architecture
- Implemented high availability across AZs
- Configured secure networking
- Implemented load balancing
- Configured auto scaling
- Integrated monitoring and storage services

---

# 📌 Conclusion

This project successfully demonstrates the deployment of a highly available, scalable, and secure web application on AWS using industry best practices. The architecture ensures minimal downtime, efficient load distribution, secure access, and automated scaling based on demand.

This setup reflects real-world production cloud architecture design.

---

# 🚀 End of Project