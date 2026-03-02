# 🏗️ Task 4 — Hybrid Architecture Simulation (AWS)

## 🎯 Objective
Implement a secure hybrid cloud architecture using a Bastion Host to access a Private EC2 instance inside a VPC.

---

## 🧱 Architecture

Internet User  
↓  
Bastion Host (Public Subnet, Public IP)  
↓  
Private VM (Private Subnet, No Public IP)

---

## 🛠️ Implementation Steps

### 1️⃣ Create VPC
- Name: Hybrid-VPC  
- CIDR: 10.0.0.0/16  

### 2️⃣ Create Subnets
- Public-Subnet → 10.0.1.0/24 (Public IP enabled)  
- Private-Subnet → 10.0.2.0/24 (No Public IP)  

### 3️⃣ Attach Internet Gateway
- Create IGW  
- Attach to VPC  

### 4️⃣ Configure Route Table
- Associate Public-Subnet  
- Add route:  
  0.0.0.0/0 → Internet Gateway  

### 5️⃣ Launch Bastion Host
- Public-Subnet  
- Public IP enabled  
- Security Group:  
  SSH (22) → My IP  

### 6️⃣ Launch Private VM
- Private-Subnet  
- Public IP disabled  
- Security Group:  
  SSH (22) → Bastion Security Group  

---

## 🔐 Security Design

- Bastion accessible from user IP only  
- Private VM accessible only from Bastion  
- Private VM not exposed to internet  

---

## 🧪 Testing

SSH to Bastion:
```bash
ssh -i key.pem ec2-user@<Bastion-Public-IP>

From Bastion to Private VM:
ssh -i key.pem ec2-user@<Private-IP>


Direct access to Private VM should fail:
ssh ec2-user@<Private-IP>
```


---

## ✅ Result

- Secure jump-server architecture implemented  
- Private subnet isolation verified  
- Hybrid cloud access successfully simulated  

---