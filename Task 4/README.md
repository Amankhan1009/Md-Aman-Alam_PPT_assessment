# Task 4: Auto Scaling Group and Load Balancer in EC2

## Objective
To configure Auto Scaling Group (ASG) with Application Load Balancer (ALB) to achieve high availability and scalability.

---

## Steps Performed

1. Created Launch Template with Nginx installation script.
2. Created Target Group.
3. Created Application Load Balancer (Internet-facing).
4. Created Auto Scaling Group using Launch Template.
5. Attached ASG to Load Balancer.
6. Verified traffic distribution.

---

## Configuration

- Desired capacity: 2
- Minimum capacity: 1
- Maximum capacity: 3
- Load Balancer: Application Load Balancer
- Protocol: HTTP (Port 80)

---

## Outcome
- Traffic distributed across multiple instances.
- ASG maintains minimum instances.
- High availability achieved.

---

## Learning Outcome
- Understood Horizontal Scaling
- Learned High Availability architecture
- Implemented Load Balancing with Auto Scaling