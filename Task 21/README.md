# Task 21 – Microsoft Entra ID (Users, Roles & Basic Identity Management)

## 📌 Objective
Explore user creation and role assignment in Microsoft Entra ID (Azure Identity & Access Management service).

---

# 🔹 Important Instructions

1. Login to Azure Portal: https://portal.azure.com  
2. Ensure you have proper permissions to create users.
3. Use simple naming:
   - User Name: `ppt-user`
4. Take screenshots before deleting any users.
5. Do NOT delete the user before capturing screenshots.

---

# 🚀 Step 1: Login to Azure Portal

Login using your Microsoft account or Microsoft Learn Sandbox.

---

# 🔎 Step 2: Open Microsoft Entra ID

1. Search for **Microsoft Entra ID**
2. Click on it to open the dashboard

---

# 👤 Step 3: Create New User

1. Click **Users** (left menu)
2. Click **+ New User**
3. Select **Create new user**

Fill the following details:

- Name: `ppt-user`
- Username: `pptuser@yourdomain.onmicrosoft.com`
- Password: Auto-generate (recommended)

Click **Create**

User will be successfully added to Entra ID.

---

# 🛡️ Step 4: Assign Role to User

1. Go to **Roles and administrators**
2. Search and select **Reader**
3. Click **+ Add assignments**
4. Select `ppt-user`
5. Click **Add**

The Reader role will now be assigned.

---

# 🔍 Step 5: Verify Role Assignment

1. Open the created user (`ppt-user`)
2. Go to **Assigned roles**
3. Confirm the following role is listed:

```
Reader
```

---

# 📸 Screenshots Required

Take screenshots of:

- Entra ID Dashboard
- User Creation Page
- Created User Overview
- Role Assignment (Reader)
- Assigned Roles Section

These screenshots are required for GitHub submission proof.

---

# 🧠 Basic Concepts

### What is Microsoft Entra ID?
Microsoft Entra ID is Azure’s Identity and Access Management (IAM) service used to manage users, roles, and access control.

### What is a Role?
A role defines permissions that control access to Azure resources.

### What does the Reader Role do?
The Reader role allows viewing resources but does not allow making changes.

---

# 🗑️ Cleanup (After Screenshots)

If required:

1. Go to **Users**
2. Select `ppt-user`
3. Click **Delete**

Only delete after screenshots are saved.

---

# ✅ Final Checklist

✔ Opened Microsoft Entra ID  
✔ Created New User  
✔ Assigned Reader Role  
✔ Verified Role Assignment  
✔ Screenshots Taken  
