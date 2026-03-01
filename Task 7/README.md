# 📂 Task 7: Create EFS and Connect to Multiple EC2 Instances

## 📌 Project Overview

This project demonstrates how to create an Amazon Elastic File System (EFS) and mount it on multiple Ubuntu EC2 instances. The objective is to implement shared storage that can be accessed simultaneously by multiple servers.

Amazon EFS provides scalable, managed file storage using the NFS protocol.

---

## 🎯 Objective

- Create Amazon EFS
- Configure security group for NFS access
- Mount EFS on multiple Ubuntu EC2 instances
- Verify shared storage functionality

---

## 🛠️ AWS Services Used

- Amazon EC2
- Amazon EFS
- Security Groups
- VPC

---

## 🏗️ Architecture

EC2 Instance 1  
        ↘  
         Amazon EFS  
        ↗  
EC2 Instance 2  

Both EC2 instances access the same shared file system.

---

# 🚀 Implementation Steps

---

## ✅ Step 1: Launch Two Ubuntu EC2 Instances

1. Go to EC2 Dashboard
2. Click "Launch Instance"
3. Choose Ubuntu Server 22.04
4. Select instance type (t2.micro)
5. Allow SSH (Port 22) in Security Group
6. Launch two instances in the same VPC

---

## ✅ Step 2: Create EFS

1. Go to AWS Console → Search "EFS"
2. Click "Create File System"
3. Select the same VPC as EC2 instances
4. Create mount targets
5. Configure Security Group:
   - Type: NFS
   - Port: 2049
   - Source: EC2 Security Group
6. Click "Create"

---

## ✅ Step 3: Connect to EC2 (Browser Method)

1. Go to EC2
2. Select instance
3. Click "Connect"
4. Choose EC2 Instance Connect
5. Open terminal in browser

---

## ✅ Step 4: Install NFS Client

Run:

```
sudo apt update
sudo apt install nfs-common -y
```

---

## ✅ Step 5: Create Mount Directory

```
sudo mkdir /mnt/efs
```

---

## ✅ Step 6: Mount EFS

Copy mount command from EFS → Attach section.

Example:

```
sudo mount -t nfs4 -o nfsvers=4.1 fs-xxxxxx.efs.region.amazonaws.com:/ /mnt/efs
```

---

## ✅ Step 7: Verify Mount

```
df -h
```

You should see EFS mounted on `/mnt/efs`.

---

## ✅ Step 8: Test Shared Storage

In EC2-1:

```
cd /mnt/efs
sudo touch sharedfile.txt
```

In EC2-2:

```
cd /mnt/efs
ls
```

The same file should appear in both instances.

---

# 📸 Proof of Completion

- Screenshot of EFS (Available status)
- Screenshot of mount command
- Screenshot of `df -h` output
- Screenshot showing same file in both EC2 instances

---

# 📚 Key Concepts Learned

- What is Amazon EFS
- NFS protocol usage (Port 2049)
- Shared storage architecture
- Security group configuration
- Mounting network file systems in Linux

---

# 🔥 Difference Between EBS and EFS

| Feature | EBS | EFS |
|----------|------|------|
| Storage Type | Block | File |
| Access | Single EC2 | Multiple EC2 |
| Scalability | Fixed size | Auto scalable |
| Use Case | Databases | Shared applications |

---

# ✅ Conclusion

Successfully created Amazon EFS and mounted it on multiple Ubuntu EC2 instances. Verified shared storage functionality by creating files accessible from both instances. This demonstrates implementation of scalable shared storage in AWS.