# Task 20 – Azure Virtual Network (VNet) – Basic Networking Practical

## 📌 Objective
Create a Virtual Network (VNet), configure a Subnet, and verify the networking setup in Microsoft Azure.

---

# 🔹 Important Instructions

1. Login to Azure Portal: https://portal.azure.com  
   OR use Microsoft Learn Sandbox.
2. Ensure Resource Group `ppt-rg` already exists.
3. Use simple names:
   - Virtual Network: `ppt-vnet`
   - Subnet: `subnet1`
4. Take clear screenshots before deleting resources.
5. Do NOT delete resources until screenshots are captured.

---

# 🚀 Step 1: Login to Azure Portal

Login using your Microsoft account.

---

# 🌐 Step 2: Create Virtual Network

1. Search for **Virtual Networks**
2. Click **Create**
3. Fill in the following details:

- Resource Group: `ppt-rg`
- Virtual Network Name: `ppt-vnet`
- Region: Same as Resource Group

Click **Next** to configure IP settings.

---

# 🌍 Step 3: Configure Address Space

In the **IP Addresses** tab:

- Address Space:
  ```
  10.0.0.0/16
  ```

This provides 65,536 IP addresses within the Virtual Network.

---

# 🔹 Step 4: Create Subnet

Under Subnets section:

- Subnet Name: `subnet1`
- Subnet Address Range:
  ```
  10.0.1.0/24
  ```

This provides 256 IP addresses within the subnet.

Click **Add** (if required).

---

# 🚀 Step 5: Review and Create

1. Click **Review + Create**
2. Wait for validation
3. Click **Create**

Wait for deployment to complete.

---

# 🔍 Step 6: Verify Configuration

After deployment:

1. Click **Go to Resource**
2. Open `ppt-vnet`
3. Click **Subnets**
4. Verify:

✔ Address Space: `10.0.0.0/16`  
✔ Subnet Name: `subnet1`  
✔ Subnet Range: `10.0.1.0/24`  

---

# 📸 Screenshots Required

Take screenshots of:

- Virtual Network Overview
- Address Space Configuration
- Subnet Configuration

These screenshots are required for GitHub submission proof.

---

# 🗑️ Cleanup (After Screenshots)

Recommended method:

1. Go to **Resource Groups**
2. Select `ppt-rg`
3. Click **Delete Resource Group**
4. Type `ppt-rg`
5. Click **Delete**

This will remove all networking resources safely.

---

# 🧠 Basic Networking Concepts

### What is a Virtual Network (VNet)?
A VNet is a logically isolated network in Azure that enables secure communication between Azure resources.

### What is a Subnet?
A Subnet is a smaller network inside a VNet used to divide and organize IP addresses.

### Why use 10.0.0.0/16?
It provides a large private IP address range for internal communication.

---

# ✅ Final Checklist

✔ Virtual Network Created (`ppt-vnet`)  
✔ Address Space Configured  
✔ Subnet Created (`subnet1`)  
✔ Configuration Verified  
✔ Screenshots Taken  
✔ Resources Deleted  

