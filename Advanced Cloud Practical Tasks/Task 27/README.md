# 🔐 Task 3 — IAM + RBAC + Least Privilege (AWS + Azure)

## 📌 Objective

The objective of this task is to implement **Role-Based Access Control (RBAC)** using the principle of **Least Privilege** in:

- ✅ AWS IAM
- ✅ Azure Microsoft Entra ID (Azure RBAC)

The goal is to allow only necessary permissions and restrict unauthorized actions.

---

# 🟦 PART 1 — AWS IAM (Least Privilege Implementation)

## 🎯 Goal

- Create an IAM user named **Developer**
- Provide EC2 Full Access
- Explicitly Deny S3 Delete permission
- Test allowed and restricted actions

---

## 🛠️ Step 1: Create IAM User

- Service: IAM
- User Name: `Developer`
- Access Type: AWS Management Console Access
- Password: Custom or Auto-generated

User created successfully.

---

## 🛠️ Step 2: Attach EC2 Full Access Policy

Attached AWS Managed Policy:

- `AmazonEC2FullAccess`

This allows full access to EC2 resources.

---

## 🛠️ Step 3: Create Custom Deny Policy (S3 Delete)

Created a custom IAM policy using JSON:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Deny",
      "Action": "s3:DeleteObject",
      "Resource": "*"
    }
  ]
}
```

Policy Name: `Deny-S3-Delete`

This explicitly denies deletion of S3 objects.

---

## 🛠️ Step 4: Attach Policy to User / Role

Attached:

- `AmazonEC2FullAccess`
- `Deny-S3-Delete`

This enforces least privilege by restricting delete actions in S3.

---

## 🧪 Step 5: Testing AWS Permissions

### ✅ Allowed Action
- Login as Developer
- Launch EC2 instance → SUCCESS

### ❌ Denied Action
- Try viewing buckets in S3 → ACCESS DENIED

✔ Verified: Explicit Deny overrides Allow in AWS IAM.

---

# 🟩 PART 2 — Azure RBAC (Microsoft Entra ID)

## 🎯 Goal

- Create new user in Microsoft Entra ID
- Assign Reader role at Resource Group level
- Assign Contributor role at one specific VM level
- Demonstrate scoped access

---

## 🛠️ Step 6: Create Entra ID User

Service: Microsoft Entra ID  
Created User:

- Username: developer@yourdomain.onmicrosoft.com
- Role: Default (no global admin rights)

User created successfully.

---

## 🛠️ Step 7: Assign Reader Role on Resource Group

Scope: Resource Group  
Role Assigned: **Reader**

This allows:
- View resources
- Cannot modify or delete resources

---

## 🛠️ Step 8: Assign Contributor Role on Specific VM

Scope: One Virtual Machine  
Role Assigned: **Contributor**

This allows:
- Start/Stop VM
- Modify VM settings
- Cannot manage other resources outside that VM

---

## 🧪 Step 9: Testing Azure Permissions

### ✅ Allowed Actions
- View Resource Group resources
- Restart the specific VM (Contributor scope)

### ❌ Denied Actions
- Delete Resource Group → FAILED
- Modify other VMs → FAILED

✔ Verified: Azure RBAC works based on scope.

---

# 🔐 Principle of Least Privilege

Least Privilege means:

> Users are granted only the minimum permissions necessary to perform their job.

This reduces:
- Security risks
- Accidental deletion
- Insider threats
- Unauthorized access

---

# 📊 AWS IAM vs Azure RBAC Comparison

| Feature | AWS IAM | Azure RBAC |
|----------|----------|------------|
| Permission Type | Policy-based (JSON) | Role-based |
| Scope Control | Resource-level via ARN | Subscription / RG / Resource |
| Explicit Deny | Yes (overrides allow) | No explicit deny (uses scope restriction) |
| Identity Service | IAM | Microsoft Entra ID |

---

# 🧠 Key Concepts Learned

- Identity and Access Management
- Role-Based Access Control
- Policy Creation in AWS
- Scope-based Access in Azure
- Explicit Deny behavior in AWS
- Resource-level permission assignment in Azure

---

# 📸 Suggested Screenshots for Submission

### AWS
1. IAM User (Developer)
2. Attached Policies
3. Custom JSON Policy
4. EC2 Launch Success
5. S3 Delete Access Denied Error

### Azure
6. Entra ID User
7. Reader Role on Resource Group
8. Contributor Role on VM
9. Permission Denied Screenshot
10. Successful VM Restart Screenshot

---

# 📌 Conclusion

This task successfully demonstrates secure access control implementation in both AWS and Azure using the principle of Least Privilege.

AWS implementation focused on:
- Identity-based policies
- Explicit Deny enforcement

Azure implementation focused on:
- Scope-based role assignment
- Fine-grained RBAC control

The project ensures controlled access, improved security posture, and reduced operational risk across cloud environments.

---

# 🚀 End of Task 3
