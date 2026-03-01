# Task 23 – Azure Resource Manager (ARM) & Cost Management

## 📌 Objective
Understand Azure Resource Manager (ARM) structure, Resource Groups, and analyze cost using Cost Management tools.

---

# 🔹 Important Instructions

1. Login to Azure Portal: https://portal.azure.com  
2. Ensure Resource Group `ppt-rg` exists.
3. Make sure at least one resource is deployed (VM or Storage Account).
4. Take screenshots before deleting resources.

---

# 🚀 Step 1: Open Resource Group

1. Login to Azure Portal
2. Search for **Resource Groups**
3. Click on `ppt-rg`

---

# 🏗️ Step 2: View ARM Structure

Inside `ppt-rg`, you will see all deployed resources such as:

- Virtual Machine (`ppt-vm`)
- Storage Account (`pptstorage123`)
- Virtual Network (`ppt-vnet`)
- Network Interface
- Public IP
- Disks

This structure represents Azure Resource Manager (ARM) organization.

---

# 🧠 What is Azure Resource Manager (ARM)?

Azure Resource Manager (ARM) is the deployment and management service for Azure.  

It helps:
- Organize resources into Resource Groups
- Deploy resources using templates
- Manage access control (RBAC)
- Monitor and manage resources together

All resources inside a Resource Group are managed as a single unit.

---

# ➕ Step 3: Deploy a Simple Resource (If Needed)

If the Resource Group is empty:

- Create a simple Storage Account  
  OR  
- Create a Virtual Machine  

This ensures cost and usage data can be viewed.

---

# 💰 Step 4: Open Cost Management

1. Search for **Cost Management + Billing**
2. Click to open the dashboard

---

# 📊 Step 5: View Cost Analysis

1. Click **Cost Management**
2. Select **Cost Analysis**
3. Choose scope:
   - Subscription
   - Or Resource Group (`ppt-rg`)

You will see:

- Total Cost Summary
- Daily Cost Graph
- Cost by Resource
- Cost by Service

(Note: Sandbox accounts may show $0 or limited cost.)

---

# 📸 Screenshots Required

Take screenshots of:

- Resource Group (`ppt-rg`) showing all resources
- Cost Analysis Dashboard
- Cost Graph View
- Scope selection (Subscription or Resource Group)

These are required for GitHub submission proof.

---

# 🧠 Key Concepts

### What is a Resource Group?
A logical container that holds related Azure resources.

### What is ARM?
Azure Resource Manager is the management layer that handles deployment and organization of resources.

### What is Cost Analysis?
A tool that helps track and analyze Azure usage and spending.

### Why is Cost Management Important?
- Prevents overspending
- Monitors resource usage
- Optimizes cloud costs

---

# 🗑️ Cleanup (Optional)

After completing the task and taking screenshots:

1. Go to **Resource Groups**
2. Select `ppt-rg`
3. Click **Delete Resource Group**
4. Type `ppt-rg`
5. Click **Delete**

---

# ✅ Final Checklist

✔ Opened Resource Group (`ppt-rg`)  
✔ Viewed ARM Resource Structure  
✔ Deployed Resource (if required)  
✔ Opened Cost Management + Billing  
✔ Viewed Cost Analysis  
✔ Screenshots Taken  

---

# 📚 Author

Name: Aman Alam  
Task: Azure Resource Manager & Cost Management  
Platform: Microsoft Azure  