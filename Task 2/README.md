# Task 2: Disk Partitioning (MBR in Ubuntu & GPT in Windows)

## 📌 Objective
To understand and perform disk partitioning using:
- MBR (Master Boot Record) in Ubuntu Linux
- GPT (GUID Partition Table) in Windows Server

Both tasks were performed on AWS EC2 instances.

---

# 🐧 Part 1: Ubuntu – MBR Partitioning

## Environment
- AWS EC2 Ubuntu 22.04
- Extra EBS Volume attached

## Steps Performed

### 1️⃣ Attached New Volume
Created and attached a new EBS volume (10GB) to the Ubuntu EC2 instance.

### 2️⃣ Verified Disk
``bash
lsblk
``


### 3️⃣ Created MBR Partition
``bash
sudo fdisk /dev/nvme1n1
sudo fdisk /dev/nvme1n1

Inside fdisk:
- o → Create DOS (MBR) partition table
- n → Create new partition
- p → Primary
- w → Write changes
``
### 4️⃣ Formatted Partition
``bash
sudo mkfs.ext4 /dev/nvme1n1p1
``


### 5️⃣ Mounted Partition
``bash
sudo mkdir /mnt/mydisk
sudo mount /dev/nvme1n1p1 /mnt/mydisk
df -h
``


## Output
Partition successfully created, formatted, and mounted.

---


# 🪟 Part 2: Windows – GPT Partitioning

## Environment
- AWS EC2 Windows Server 2019/2022
- Extra EBS Volume attached
- Connected via RDP

## Steps Performed

### 1️⃣ Opened Disk Management
``bash
diskmgmt.msc``


### 2️⃣ Initialized Disk as GPT
Selected:
✔ GPT (GUID Partition Table)

### 3️⃣ Created New Simple Volume
- Assigned drive letter (E:)
- Formatted as NTFS
- Completed wizard

### 4️⃣ Verified Partition Style
Disk Properties → Volumes tab → Populate

Confirmed:
Partition style: GUID Partition Table (GPT)

## Output
Disk successfully initialized as GPT and new volume created.

---

# 🔍 Difference Between MBR and GPT

| MBR | GPT |
|------|------|
| Supports up to 4 primary partitions | Supports multiple partitions |
| Maximum 2TB disk size | Supports disks larger than 2TB |
| Uses BIOS | Uses UEFI |
| Older partitioning scheme | Modern partitioning scheme |

---

# 📸 Screenshots Included
- Ubuntu: Partition creation and mount verification
- Windows: GPT initialization and volume creation

---

# 📚 Learning Outcomes
- Understood disk partitioning concepts
- Learned how to create and manage partitions in Linux
- Learned how to initialize disk as GPT in Windows
- Gained hands-on experience with AWS EBS volumes

---

# ✅ Conclusion
Successfully performed disk partitioning using MBR in Ubuntu and GPT in Windows Server on AWS EC2.
