# 🔁 S3 Replication and Lifecycle Policy

## 📌 Project Overview

This project demonstrates how to configure S3 Replication and Lifecycle Rules in Amazon S3. The goal is to understand backup strategies and cost optimization techniques using versioning, replication, and lifecycle management.

---

## 🎯 Objective

- Understand S3 Versioning
- Configure Cross-Region Replication (CRR)
- Implement Lifecycle rules
- Learn cost optimization strategies in AWS
- Understand backup and disaster recovery concepts

---

## 🛠️ AWS Services Used

- Amazon S3
- IAM (for replication role)

---

## 📂 Concepts Covered

- Versioning
- Cross-Region Replication (CRR)
- Lifecycle Policy
- Storage Classes (Standard, IA, Glacier)

---

# 🚀 Implementation Steps

---

## ✅ Step 1: Create Two S3 Buckets

1. Create Source Bucket (e.g., `aman-source-bucket`)
2. Create Destination Bucket (e.g., `aman-destination-bucket`)
3. Choose different regions (recommended for CRR)

---

## ✅ Step 2: Enable Versioning

1. Open Source Bucket  
2. Go to **Properties**
3. Enable **Versioning**
4. Save

Repeat the same for Destination Bucket.

---

## ✅ Step 3: Configure Replication

1. Open Source Bucket  
2. Go to **Management**
3. Click **Create replication rule**
4. Select destination bucket
5. Create new IAM role (auto-generate)
6. Enable rule
7. Save

Now, whenever you upload an object in the source bucket, it will automatically replicate to the destination bucket.

---

## ✅ Step 4: Test Replication

1. Upload a file in Source Bucket
2. Check Destination Bucket
3. The file should appear automatically

---

## ✅ Step 5: Configure Lifecycle Policy

1. Open Source Bucket
2. Go to **Management**
3. Click **Create lifecycle rule**
4. Enter rule name (e.g., Move-to-Glacier)
5. Choose:
   - Transition to Standard-IA after 30 days
   - Transition to Glacier after 60 days
6. Save rule

This helps reduce storage cost over time.

---

# 💰 Cost Optimization Strategy

- Frequently accessed data → S3 Standard
- Less accessed data → S3 Standard-IA
- Archive data → Glacier
- Delete old versions using lifecycle rules

---

## 🌍 Output

- Objects automatically replicate to another bucket.
- Objects move to cheaper storage classes based on lifecycle rules.
- Backup strategy implemented successfully.

---

## 📸 Proof of Completion

- Screenshot 1: Versioning Enabled
- Screenshot 2: Replication Rule Created
- Screenshot 3: Lifecycle Rule Created

---

## 📚 Key Learnings

- Importance of versioning in data protection
- Cross-region replication for disaster recovery
- Lifecycle rules for cost optimization
- Storage class transition strategy
- Backup and high availability concepts

---

## 🔥 Conclusion

Successfully configured S3 Replication and Lifecycle policies to implement backup strategy and optimize storage cost. This project demonstrates practical knowledge of AWS S3 data management and disaster recovery concepts.