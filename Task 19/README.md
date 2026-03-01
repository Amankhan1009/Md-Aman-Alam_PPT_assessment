# Task 19 – Azure Storage Account (Blob, File, Table)

## 📌 Objective
Create an Azure Storage Account and explore:
- Blob Storage (Containers)
- File Shares
- Table Storage

---

# 🔹 Important Instructions

1. Login to Azure Portal: https://portal.azure.com  
   OR use Microsoft Learn Sandbox.
2. Ensure Resource Group `ppt-rg` already exists.
3. Use simple and clear resource names.
4. Take screenshots before deleting resources.
5. Do NOT delete resources before screenshots are captured.

---

# 🚀 Step 1: Login to Azure Portal

Login using your Microsoft account.

---

# 🏗️ Step 2: Create Storage Account

1. Search for **Storage Accounts**
2. Click **Create**
3. Fill in the following details:

- Resource Group: `ppt-rg`
- Storage Account Name: `pptstorage123` (must be globally unique)
- Region: Same as Resource Group
- Performance: Standard
- Redundancy: LRS (default)

4. Click **Review + Create**
5. Click **Create**

Wait for deployment to complete.

---

# 📂 Step 3: Create Blob Container

1. Open the Storage Account
2. Click **Containers**
3. Click **+ Container**
4. Enter:
   - Name: `sample-container`
   - Public Access Level: Private
5. Click **Create**

---

# 📤 Step 4: Upload File to Blob Storage

1. Open `sample-container`
2. Click **Upload**
3. Select any sample file
4. Click **Upload**

File is now stored in Azure Blob Storage.

---

# 📁 Step 5: Create File Share

1. Go back to Storage Account menu
2. Click **File Shares**
3. Click **+ File Share**
4. Enter:
   - Name: `ppt-fileshare`
   - Quota: Default
5. Click **Create**

Azure File Share works like a shared cloud folder.

---

# 🗄️ Step 6: Create Table Storage

1. In Storage Account menu, click **Tables**
2. Click **+ Table**
3. Enter:
   - Table Name: `ppttable`
4. Click **Create**

Table Storage is used for structured NoSQL data.

---

# 📸 Screenshots Required

Take screenshots of:

- Storage Account Overview
- Blob Container Created
- Uploaded File in Container
- File Share Created
- Table Created

These are required for GitHub submission proof.

---

# 🗑️ Cleanup (After Screenshots)

Recommended Method:

1. Go to **Resource Groups**
2. Select `ppt-rg`
3. Click **Delete Resource Group**
4. Type `ppt-rg`
5. Click **Delete**

This will delete:
- Storage Account
- Blob Containers
- File Shares
- Tables
- All associated resources

---

# ✅ Final Checklist

✔ Storage Account Created  
✔ Blob Container Created  
✔ File Uploaded  
✔ File Share Created  
✔ Table Created  
✔ Screenshots Taken  
✔ Resources Deleted  

