# Static Website Hosting on AWS EC2 (Ubuntu + Nginx)

## 📌 Project Title
Living Parallax Gallery – Static Website Deployment on AWS

---

## 📖 Project Overview
This project demonstrates how to deploy a static HTML template on an AWS EC2 Ubuntu instance using the Nginx web server.

The website template used:
**2150 Living Parallax** (Downloaded from Tooplate)

The goal was to understand EC2 setup, security groups, Nginx configuration, and static website deployment.

---

## 🎯 Objectives
- Launch Ubuntu EC2 instance
- Configure Security Groups (SSH & HTTP)
- Install and configure Nginx
- Download static website template
- Deploy website to Nginx root directory
- Access website using Public IP

---

## 🛠 Technologies Used
- AWS EC2
- Ubuntu 22.04 LTS
- Nginx
- Linux CLI
- HTML / CSS / JavaScript

---

## 🚀 Deployment Steps

### 1️⃣ Launch EC2 Instance
- AMI: Ubuntu Server 22.04 LTS
- Instance Type: t2.micro
- Inbound Rules:
  - SSH (Port 22)
  - HTTP (Port 80)

---

### 2️⃣ Connect Using EC2 Instance Connect
Used browser-based SSH provided by AWS.

---

### 3️⃣ Install Nginx
# Static Website Hosting on AWS EC2 (Ubuntu + Nginx)

## 📌 Project Title
Living Parallax Gallery – Static Website Deployment on AWS

---

## 📖 Project Overview
This project demonstrates how to deploy a static HTML template on an AWS EC2 Ubuntu instance using the Nginx web server.

The website template used:
**2150 Living Parallax** (Downloaded from Tooplate)

The goal was to understand EC2 setup, security groups, Nginx configuration, and static website deployment.

---

## 🎯 Objectives
- Launch Ubuntu EC2 instance
- Configure Security Groups (SSH & HTTP)
- Install and configure Nginx
- Download static website template
- Deploy website to Nginx root directory
- Access website using Public IP

---

## 🛠 Technologies Used
- AWS EC2
- Ubuntu 22.04 LTS
- Nginx
- Linux CLI
- HTML / CSS / JavaScript

---

## 🚀 Deployment Steps

### 1️⃣ Launch EC2 Instance
- AMI: Ubuntu Server 22.04 LTS
- Instance Type: t2.micro
- Inbound Rules:
  - SSH (Port 22)
  - HTTP (Port 80)

---

### 2️⃣ Connect Using EC2 Instance Connect
Used browser-based SSH provided by AWS.

---

### 3️⃣ Install Nginx

sudo apt update
sudo apt install nginx -y
sudo systemctl start nginx
sudo systemctl enable nginx


---

### 5️⃣ Deploy Website to Nginx
sudo cp -r 2150_living_parallax/* /var/www/html/
sudo systemctl restart nginx


---

## 🌐 Access Website

Open browser and enter:
http://<Public-IP>



The Living Parallax static website is successfully hosted on AWS EC2.

---

## 📸 Proof of Deployment
- EC2 instance running screenshot
- Security group configuration screenshot
- Website live in browser screenshot
- Nginx service status command output

---

## 📚 Learning Outcomes
- Understanding AWS EC2 infrastructure
- Configuring Security Groups
- Installing and managing Nginx
- Hosting static websites on cloud servers
- Working with Linux commands

---

## ✅ Conclusion
The static website was successfully deployed and accessed via public IP using Nginx on an Ubuntu EC2 instance.

