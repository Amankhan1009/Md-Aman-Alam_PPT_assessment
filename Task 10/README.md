# 🌐 Task 10: VPC 3-Tier Architecture

## 📌 Project Overview

This project demonstrates how to design and implement a 3-Tier Architecture in AWS using a custom VPC. The architecture consists of Public and Private subnets with proper routing, Internet Gateway (IGW), NAT Gateway, and security configurations.

The objective is to understand AWS networking components including VPC, Subnets, Route Tables, NAT Gateway, and secure communication between tiers.

---

## 🎯 Objective

- Create a custom VPC
- Design Public and Private subnets
- Configure Internet Gateway (IGW)
- Configure NAT Gateway
- Create and associate Route Tables
- Launch EC2 instances in different tiers
- Understand secure network architecture

---

## 🛠️ AWS Services Used

- Amazon VPC
- Amazon EC2
- Internet Gateway (IGW)
- NAT Gateway
- Route Tables
- Security Groups

---

# 🏗️ 3-Tier Architecture Design

```
            Internet
                │
        Internet Gateway (IGW)
                │
        Public Subnet (Web Tier)
                │
            NAT Gateway
                │
        Private Subnet (App Tier)
                │
        Private Subnet (DB Tier)
```

---

# 🚀 Implementation Steps

---

## ✅ Step 1: Create VPC

- Name: `task10-vpc`
- CIDR Block: `10.0.0.0/16`

---

## ✅ Step 2: Create Subnets

### Public Subnet (Web Tier)
- CIDR: `10.0.1.0/24`
- Auto-assign Public IP: Enabled

### Private App Subnet
- CIDR: `10.0.2.0/24`

### Private DB Subnet
- CIDR: `10.0.3.0/24`

---

## ✅ Step 3: Create and Attach Internet Gateway

1. Create IGW
2. Attach IGW to `task10-vpc`
3. Add route in Public Route Table:
   ```
   0.0.0.0/0 → Internet Gateway
   ```

---

## ✅ Step 4: Configure Public Route Table

- Create Route Table
- Add route:
  ```
  0.0.0.0/0 → IGW
  ```
- Associate with Public Subnet

---

## ✅ Step 5: Create NAT Gateway

- Create NAT in Public Subnet
- Allocate Elastic IP (Automatic)
- Wait until status = Available

---

## ✅ Step 6: Configure Private Route Table

- Create Private Route Table
- Add route:
  ```
  0.0.0.0/0 → NAT Gateway
  ```
- Associate with:
  - Private App Subnet
  - Private DB Subnet

---

## ✅ Step 7: Launch EC2 Instances

### Web Server (Public Subnet)
- Public IP: Enabled
- Security Group:
  - SSH (22) → My IP
  - HTTP (80) → Anywhere

### App Server (Private Subnet)
- No Public IP
- SSH allowed only from Web Server SG

### DB Server (Private Subnet)
- No Public IP
- MySQL (3306) allowed only from App Server SG

---

# 📸 Proof of Completion

- Screenshot 1: VPC and Subnets
- Screenshot 2: Route Tables (Public & Private)
- Screenshot 3: NAT Gateway and Internet Gateway

---

# 📚 Key Concepts Learned

- CIDR Block planning
- Public vs Private subnets
- Internet Gateway vs NAT Gateway
- Route Table associations
- Security group configurations
- 3-Tier application architecture

---

# 🔥 IGW vs NAT Gateway

| Feature | Internet Gateway | NAT Gateway |
|----------|------------------|-------------|
| Used By | Public Subnet | Private Subnet |
| Traffic | Inbound + Outbound | Outbound only |
| Public IP Required | Yes | Yes |
| Security | Direct internet access | Secure internal access |

---

# 🔐 Security Architecture

- Web tier exposed to internet
- App tier isolated in private subnet
- DB tier fully private
- Controlled traffic using security groups
- NAT used for secure outbound internet access

---

# ✅ Conclusion

Successfully implemented a 3-Tier Architecture in AWS using a custom VPC with proper subnet segmentation, routing, NAT configuration, and secure access control. This project demonstrates strong understanding of AWS networking fundamentals and production-level architecture design.