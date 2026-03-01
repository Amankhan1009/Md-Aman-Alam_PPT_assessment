
# Task 22 – Azure Monitoring & Diagnostics (Azure Monitor)

## 📌 Objective
Monitor Azure resources using Azure Monitor, Metrics, Activity Logs, and Alerts.

---

# 🔹 Important Instructions

1. Login to Azure Portal: https://portal.azure.com  
2. Ensure you already have resources created (VM or Storage Account).
3. Use existing resources such as:
   - Virtual Machine: `ppt-vm`
   - Storage Account: `pptstorage123`
4. Take screenshots before deleting any resources.

---

# 🚀 Step 1: Open Azure Monitor

1. Login to Azure Portal
2. Search for **Azure Monitor**
3. Click to open the Azure Monitor Dashboard

---

# 📊 Step 2: View Metrics

1. Inside Azure Monitor, click **Metrics**
2. Click **Select a scope**
3. Choose a resource:
   - Virtual Machine (`ppt-vm`) OR
   - Storage Account (`pptstorage123`)
4. Click **Apply**

---

# 📈 Step 3: Analyze Resource Metrics

For Virtual Machine:
- CPU Percentage
- Disk Read/Write Operations
- Network In/Out

For Storage Account:
- Transactions
- Used Capacity
- Ingress/Egress Data

You can:
- Change time range
- Change aggregation (Average, Sum, etc.)
- Add multiple metrics to the chart

---

# 📜 Step 4: Check Activity Log

1. Go back to Azure Monitor
2. Click **Activity Log**
3. View recent actions such as:
   - Resource Creation
   - Resource Deletion
   - Configuration Changes

Activity Log helps track who did what and when.

---

# 🚨 Step 5: Explore Alerts (Basic Understanding)

1. In Azure Monitor, click **Alerts**
2. Click **+ Create → Alert rule**
3. Select a resource
4. Define condition (e.g., CPU > 80%)
5. Review alert configuration

(You are only required to explore this section for understanding.)

---

# 📸 Screenshots Required

Take screenshots of:

- Azure Monitor Overview Dashboard
- Metrics Page (CPU or Storage Metrics)
- Activity Log Page
- Alerts Section Overview

These screenshots are required for GitHub submission proof.

---

# 🧠 Basic Concepts

### What is Azure Monitor?
Azure Monitor is a monitoring service that collects, analyzes, and acts on telemetry data from Azure resources.

### What are Metrics?
Metrics are numerical values collected at regular intervals that describe system performance (e.g., CPU usage).

### What is Activity Log?
Activity Log records management operations performed on Azure resources.

### What are Alerts?
Alerts notify users when certain conditions (like high CPU usage) are met.

---

# 🗑️ Cleanup (Optional)

If you created any new resources for monitoring, delete them using:

Resource Groups → `ppt-rg` → Delete Resource Group

---

# ✅ Final Checklist

✔ Opened Azure Monitor  
✔ Viewed Metrics for a Resource  
✔ Checked CPU/Disk/Network Usage  
✔ Explored Activity Log  
✔ Explored Alerts Section  
✔ Screenshots Taken  

