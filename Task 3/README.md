# Task 3: Attach EBS Volume from Different AZ Using Snapshot

## Objective
To understand how to move EBS storage across Availability Zones using snapshots.

---

## Step 1: Created Initial EBS Volume
- Created 8GB volume in us-east-1a
- Attached to EC2 instance

---

## Step 2: Created Snapshot
- Created snapshot from existing volume
- Snapshot stored at region level

---

## Step 3: Created Volume in Different AZ
- Created new volume from snapshot
- Selected us-east-1b as Availability Zone

---

## Step 4: Attached Volume
- Attached new volume to EC2 instance in us-east-1b

---

## Learning Outcome
- Understood EBS volume limitations (AZ-specific)
- Learned how snapshots enable cross-AZ storage migration
- Gained hands-on experience with AWS storage services

---

## Conclusion
Successfully created a snapshot and restored volume in another Availability Zone.