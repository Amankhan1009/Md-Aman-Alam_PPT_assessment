# Task 18 – Azure Virtual Machine Deployment & Deletion Guide

## 📌 Objective
Launch, configure, connect, and safely delete an Azure Virtual Machine using simple step-by-step instructions.

---

# 🔹 Important Instructions Before Starting

1. Login to Azure Portal: https://portal.azure.com  
   OR use Microsoft Learn Sandbox.
2. Always create a Resource Group first.
3. Use simple names like:
   - Resource Group: `ppt-rg`
   - Virtual Machine: `ppt-vm`
4. Take clear screenshots with resource names visible.
5. Do NOT delete resources before taking screenshots.

---

# 🚀 Part 1: Create Azure Virtual Machine

## Step 1: Login
Login to Azure Portal using your Microsoft account.

---

## Step 2: Create Resource Group

1. Search for **Resource Groups**
2. Click **Create**
3. Enter:
   - Resource Group Name: `ppt-rg`
   - Region: Select nearest region
4. Click **Review + Create**
5. Click **Create**

✅ Resource Group created successfully.

---

## Step 3: Create Virtual Machine

1. Search for **Virtual Machines**
2. Click **Create → Azure Virtual Machine**

### Fill Basic Details:

- Resource Group: `ppt-rg`
- VM Name: `ppt-vm`
- Region: Same as Resource Group
- Image: Ubuntu Server 22.04 LTS (Recommended)
- Size: Standard B1s (Free/Sandbox supported)

---

## Step 4: Authentication

For Ubuntu:
- Authentication Type: Password or SSH
- Username: `azureuser`
- Password: Create strong password

For Windows:
- Username: `azureadmin`
- Password: Strong password

---

## Step 5: Inbound Port Rules

- Ubuntu → Allow SSH (Port 22)
- Windows → Allow RDP (Port 3389)

Click **Review + Create**  
Then click **Create**

Wait 2–5 minutes for deployment.

---

## Step 6: Check VM Status

Go to:
Virtual Machines → `ppt-vm`

Status should show:

```
Running
```

---

# 🔌 Part 2: Connect to Virtual Machine

## For Ubuntu (Linux VM)

1. Go to VM → Click **Connect**
2. Select **SSH**
3. Copy the SSH command
4. Open CMD / PowerShell
5. Paste command:

```
ssh azureuser@<public-ip>
```

Enter password when prompted.

---

## For Windows VM

1. Click **Connect**
2. Choose **RDP**
3. Download RDP file
4. Login using username & password

---

# 📸 Screenshots Required

Take screenshots of:

- Resource Group (`ppt-rg`)
- Virtual Machine (`ppt-vm`)
- VM Status: Running
- SSH/RDP Connection
- Command Prompt connected to VM

---

# 🗑️ Part 3: Delete Azure Virtual Machine

## Recommended Method: Delete Resource Group

This deletes:
- Virtual Machine
- OS Disk
- Public IP
- Network Interface
- All related resources

### Steps:

1. Go to **Resource Groups**
2. Click `ppt-rg`
3. Click **Delete Resource Group**
4. Type `ppt-rg` to confirm
5. Click **Delete**

Wait until deletion completes.

---

# ⚠️ Important

- Always take screenshots before deleting.
- Deleting Resource Group is the safest cleanup method.
- Check that no resources remain after deletion.

---

# ✅ Final Checklist

✔ Logged into Azure  
✔ Created Resource Group  
✔ Created Virtual Machine  
✔ VM Status: Running  
✔ Connected Successfully  
✔ Screenshots Taken  
✔ Resource Group Deleted  
