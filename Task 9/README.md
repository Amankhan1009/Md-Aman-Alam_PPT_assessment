# 🔐 Task 9: Access S3 from Ubuntu using IAM Roles & Policies

## 📌 Project Overview

This project demonstrates how to securely access Amazon S3 from an Ubuntu EC2 instance using IAM Roles instead of Access Keys. The objective is to implement role-based access control and follow AWS security best practices.

IAM Roles provide temporary credentials to EC2 instances without exposing Access Key and Secret Key.

---

## 🎯 Objective

- Create IAM Role for EC2
- Attach S3 access policy to the role
- Attach IAM Role to EC2 instance
- Install AWS CLI in Ubuntu
- Access S3 securely without access keys

---

## 🛠️ AWS Services Used

- Amazon EC2
- Amazon S3
- AWS IAM
- AWS CLI

---

## 🏗️ Architecture

EC2 Instance  
    ↓ (IAM Role Attached)  
Amazon S3  

EC2 accesses S3 securely using temporary credentials.

---

# 🚀 Implementation Steps

---

## ✅ Step 1: Create S3 Bucket

1. Go to AWS Console → S3
2. Click "Create bucket"
3. Enter bucket name:
   ```
   task9-bucket-aman
   ```
4. Click "Create bucket"

---

## ✅ Step 2: Create IAM Role for EC2

1. Go to IAM → Roles
2. Click "Create role"
3. Select:
   - Trusted entity: AWS Service
   - Use case: EC2
4. Click Next
5. Attach policy:
   ```
   AmazonS3FullAccess
   ```
6. Name the role:
   ```
   EC2-S3-Role
   ```
7. Click "Create role"

---

## ✅ Step 3: Attach Role to EC2

1. Go to EC2 Dashboard
2. Select Ubuntu instance
3. Click:
   ```
   Actions → Security → Modify IAM Role
   ```
4. Select:
   ```
   EC2-S3-Role
   ```
5. Click Update

---

## ✅ Step 4: Install AWS CLI (Ubuntu)

Run:

```
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
sudo apt update
sudo apt install unzip -y
unzip awscliv2.zip
sudo ./aws/install
```

Verify installation:

```
aws --version
```

---

## ✅ Step 5: Verify IAM Role is Working

Run:

```
aws sts get-caller-identity
```

Expected output should show:

```
arn:aws:sts::ACCOUNT-ID:assumed-role/EC2-S3-Role/INSTANCE-ID
```

This confirms EC2 is using IAM Role credentials.

---

## ✅ Step 6: Test S3 Access

List S3 buckets:

```
aws s3 ls
```

Upload file to S3:

```
echo "Hello from EC2" > test.txt
aws s3 cp test.txt s3://task9-bucket-aman/
```

Verify file in S3 Console.

---

# 📸 Proof of Completion

- Screenshot of IAM Role with attached policy
- Screenshot of `aws sts get-caller-identity` output
- Screenshot of `aws s3 ls` command output
- Screenshot of file visible in S3 bucket

---

# 📚 Key Concepts Learned

- IAM Role vs IAM User
- Temporary credentials
- Role-based access control
- Secure EC2-to-S3 communication
- Avoiding hardcoded access keys

---

# 🔥 Why IAM Role is Better Than Access Keys

| Access Keys | IAM Role |
|-------------|----------|
| Stored manually | Automatically provided |
| Can be leaked | Temporary credentials |
| Less secure | Best practice |
| Requires configuration | Works automatically |

---

# 🔐 Security Best Practices

- Never store Access Keys in EC2
- Use IAM Roles for services
- Follow least privilege principle
- Rotate credentials if required

---

# ✅ Conclusion

Successfully accessed Amazon S3 from Ubuntu EC2 using IAM Role without using Access Keys. This demonstrates secure and recommended AWS authentication practice using role-based access control.