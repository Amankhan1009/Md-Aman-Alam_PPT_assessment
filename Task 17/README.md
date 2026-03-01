# 📘 Task 17: DynamoDB Table Creation (Basic)

## 📌 Simple Definition
Create a NoSQL table using Amazon DynamoDB and insert sample items.

---

## 🎯 Objective
The objective of this task is to understand serverless database basics using Amazon DynamoDB.  
This includes creating a table, defining a primary key, and inserting sample data.

---

## 🛠️ AWS Service Used
- Amazon DynamoDB (NoSQL Database Service)

---

## 📚 What is DynamoDB?

Amazon DynamoDB is a fully managed, serverless NoSQL database service provided by AWS.

It provides:
- High availability
- Automatic scaling
- Low latency
- No server management

DynamoDB stores data in key-value and document format.

---

# 🚀 Step-by-Step Implementation

## Step 1: Login to AWS Console
1. Open https://aws.amazon.com/console/
2. Login with your AWS account
3. Search for **DynamoDB**
4. Open the DynamoDB service

---

## Step 2: Create a Table

1. Click on **Create table**
2. Enter the following details:

| Field | Value |
|-------|-------|
| Table Name | StudentTable |
| Partition Key | StudentID |
| Data Type | String |
| Capacity Mode | On-demand |

3. Click **Create table**
4. Wait until the table status becomes **Active**

---

## Step 3: Insert Sample Items

1. Open the created table: `StudentTable`
2. Click **Explore table items**
3. Click **Create item**
4. Switch to **JSON View**
5. Use DynamoDB JSON format

### Insert Item 1

```json
{
  "StudentID": {
    "S": "101"
  },
  "Name": {
    "S": "Aman"
  },
  "Course": {
    "S": "Cloud Computing"
  },
  "Age": {
    "N": "21"
  }
}
```

Click **Create item**

---

### Insert Item 2

```json
{
  "StudentID": {
    "S": "102"
  },
  "Name": {
    "S": "Rahul"
  },
  "Course": {
    "S": "Machine Learning"
  },
  "Age": {
    "N": "22"
  }
}
```

Click **Create item**

---

## Step 4: Verify Data

Go to **Explore table items** and verify both records are successfully inserted.

---

# 📸 Screenshots Required

1. Screenshot of Table Overview page  
2. Screenshot of Inserted Items page  

---

# 🗑️ How to Delete the Table

1. Go to **DynamoDB → Tables**
2. Select `StudentTable`
3. Click **Delete**
4. Type table name to confirm
5. Click **Delete table**

---

# 📖 Key Concepts Learned

- What is NoSQL database
- What is a Partition Key
- Difference between SQL and NoSQL
- DynamoDB JSON format (S for String, N for Number)
- Serverless database concept

---

# ✅ Conclusion

In this task, we successfully created a DynamoDB table and inserted sample records using DynamoDB JSON format.  
This task helped in understanding the basics of AWS serverless database services.

---