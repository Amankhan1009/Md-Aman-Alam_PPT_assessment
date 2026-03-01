# Task 16: AWS RDS Database + MySQL Workbench Connection & Queries

## 📌 Objective
To create and connect to a managed relational database using AWS RDS and execute basic SQL queries using MySQL Workbench.

---

## 🛠 Services Used
- Amazon RDS (MySQL Engine)
- MySQL Workbench
- AWS Security Groups
- AWS VPC (Default)

---

## 📖 Project Description
This project demonstrates how to create a managed relational database using Amazon RDS and connect it externally using MySQL Workbench. The database instance was launched using the Free Tier configuration, and proper security rules were configured to allow secure connectivity. After establishing the connection, basic SQL operations were performed including database creation, table creation, data insertion, and data retrieval.

---

## 🚀 Implementation Steps

### 1️⃣ Launch RDS Instance
- Logged into AWS Management Console.
- Navigated to Amazon RDS.
- Clicked on **Create Database**.
- Selected:
  - Engine Type: MySQL
  - Template: Free Tier
- Configured:
  - DB Instance Identifier
  - Master Username
  - Master Password
- Selected instance class: `db.t3.micro`
- Allocated storage: 20 GB (default)
- Enabled **Public Access**
- Launched the database.

---

### 2️⃣ Configure Security Group
To allow MySQL Workbench connection:

- Navigated to EC2 → Security Groups.
- Edited inbound rules.
- Added rule:
  - Type: MySQL/Aurora
  - Protocol: TCP
  - Port: 3306
  - Source: My IP

---

### 3️⃣ Connect via MySQL Workbench
- Opened MySQL Workbench.
- Created a new connection.
- Entered:
  - Hostname: RDS Endpoint
  - Port: 3306
  - Username: admin
  - Password: Stored securely
- Tested connection.
- Successfully connected to RDS instance.

---

## 💻 SQL Queries Executed

### Create Database
```sql
CREATE DATABASE studentdb;
```

### Use Database
```sql
USE studentdb;
```

### Create Table
```sql
CREATE TABLE students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    age INT,
    course VARCHAR(50)
);
```

### Insert Records
```sql
INSERT INTO students VALUES
(1,'Aman',21,'CSE'),
(2,'Rahul',22,'IT'),
(3,'Priya',20,'ECE');
```

### Retrieve Data
```sql
SELECT * FROM students;
```

---

## 📸 Screenshots Included
- RDS Instance showing status as "Available"
- Successful MySQL Workbench connection
- SQL query execution output

---

## 📊 Outcome
- Successfully launched a managed MySQL database using Amazon RDS.
- Configured secure connectivity through security groups.
- Connected RDS to MySQL Workbench.
- Executed and verified SQL queries.

---

## 📚 Key Concepts Learned
- Managed Database Service (RDS)
- Database Endpoint
- Security Groups
- MySQL Port (3306)
- Public vs Private Access
- Basic SQL Commands (DDL & DML)

---

## ✅ Conclusion
This project demonstrates how Amazon RDS simplifies database management by providing a fully managed relational database service. By configuring proper network security and using MySQL Workbench, the database can be securely accessed and managed from an external system.