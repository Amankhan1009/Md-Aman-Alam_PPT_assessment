# 🔐 Task 8: Create IAM Users and Groups

## 📌 Project Overview

This project demonstrates how to create IAM users and groups in AWS and assign permissions using policies. The objective is to understand identity management and access control in AWS using IAM (Identity and Access Management).

---

## 🎯 Objective

- Create IAM user groups
- Attach policies to groups
- Create IAM users
- Assign users to groups
- Understand access control and security policies

---

## 🛠️ AWS Service Used

- AWS Identity and Access Management (IAM)

---

## 🏗️ Architecture Concept

IAM User → IAM Group → IAM Policy → AWS Resources

Users inherit permissions from the group they belong to.

---

# 🚀 Implementation Steps

---

## ✅ Step 1: Create IAM Group

1. Go to AWS Console → Search "IAM"
2. Click "User groups"
3. Click "Create group"
4. Enter Group name:
   ```
   developers
   ```
5. Attach Policy:
   ```
   AdministratorAccess
   ```
6. Click "Create group"

---

## ✅ Step 2: Create IAM User

1. Go to IAM → Users
2. Click "Create user"
3. Enter username:
   ```
   aman-user
   ```
4. Enable AWS Management Console access
5. Set password (auto-generated or custom)
6. Click Next

---

## ✅ Step 3: Add User to Group

1. Select:
   ```
   Add user to group
   ```
2. Choose:
   ```
   developers
   ```
3. Click Next
4. Click "Create user"

---

## ✅ Step 4: Test Login

1. Copy IAM login URL
2. Open Incognito window
3. Login using:
   - IAM username
   - Password
4. Verify access based on attached policy

---

# 📸 Proof of Completion

- Screenshot 1: IAM Group with attached policy
- Screenshot 2: IAM User added to group

---

# 📚 Key Concepts Learned

- What is IAM
- Difference between User and Group
- Policy-based access control
- Role of managed policies
- Principle of Least Privilege

---

# 🔥 Difference Between IAM User and IAM Role

| IAM User | IAM Role |
|------------|------------|
| Permanent identity | Temporary identity |
| Has login credentials | Assumed by services/users |
| Used for people | Used for services (EC2, Lambda) |

---

# 🔐 Security Best Practices

- Avoid using root account
- Use groups to assign permissions
- Follow least privilege principle
- Enable MFA for users
- Rotate passwords regularly

---

# ✅ Conclusion

Successfully created IAM users and groups and attached policies to manage access control in AWS. This task demonstrates practical understanding of identity management and security policy implementation in AWS.