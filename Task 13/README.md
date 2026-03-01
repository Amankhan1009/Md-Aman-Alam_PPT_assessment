# 🚀 Start/Stop EC2 using Lambda + API Gateway

## 📌 Project Overview

This project demonstrates serverless automation in AWS.  
Using API Gateway and Lambda, we can start or stop an EC2 instance by simply calling an API endpoint.

Instead of manually starting or stopping EC2 from the AWS Console, this solution allows automation using HTTP requests.

---

## 🎯 Objective

To implement serverless EC2 instance control using:

- AWS Lambda
- Amazon API Gateway
- Amazon EC2
- IAM Roles

---

## 🏗 Architecture

User (Browser / Postman)
        ↓
API Gateway (HTTP API)
        ↓
Lambda Function (Python)
        ↓
EC2 Instance (Start/Stop)

---

## 🛠 AWS Services Used

- **Amazon EC2** – Virtual server to be controlled
- **AWS Lambda** – Executes Python code to start/stop EC2
- **Amazon API Gateway** – Provides public HTTP endpoint
- **IAM** – Grants required permissions to Lambda

---

## 🔄 Working Flow

1. User sends HTTP request using browser or Postman.
2. API Gateway receives the request.
3. API Gateway triggers the Lambda function.
4. Lambda reads the query parameter (`action=start` or `action=stop`).
5. Lambda uses Boto3 to call EC2 API.
6. EC2 instance state changes accordingly.
7. API response is returned to the user.

---

## 🧠 Lambda Function Code (Python)

```python
import json
import boto3

ec2 = boto3.client('ec2')

INSTANCE_ID = "YOUR_INSTANCE_ID"

def lambda_handler(event, context):
    
    action = event.get("queryStringParameters", {}).get("action")

    if action == "start":
        ec2.start_instances(InstanceIds=[INSTANCE_ID])
        return {
            "statusCode": 200,
            "body": json.dumps("EC2 Instance Started Successfully")
        }
    
    elif action == "stop":
        ec2.stop_instances(InstanceIds=[INSTANCE_ID])
        return {
            "statusCode": 200,
            "body": json.dumps("EC2 Instance Stopped Successfully")
        }
    
    else:
        return {
            "statusCode": 400,
            "body": json.dumps("Invalid action. Use ?action=start or ?action=stop")
        }
```

---

## 🔐 IAM Permissions Required

The Lambda execution role must include:

- AWSLambdaBasicExecutionRole
- AmazonEC2FullAccess

---

## 🌐 API Endpoints

After deployment, you will receive a base API URL like:

```
https://abcd1234.execute-api.us-east-1.amazonaws.com
```

### To Start EC2:

```
https://abcd1234.execute-api.us-east-1.amazonaws.com/control?action=start
```

### To Stop EC2:

```
https://abcd1234.execute-api.us-east-1.amazonaws.com/control?action=stop
```

---

## 📷 Proof of Implementation

- Screenshot 1: Lambda function with EC2 control code
- Screenshot 2: API Gateway deployed successfully
- Screenshot 3: EC2 instance state change (running/stopped)
- Screenshot 4: API response in browser/Postman

---

## 🎓 Key Concepts Learned

- Serverless automation
- API Gateway integration with Lambda
- IAM role-based permissions
- EC2 instance management using Boto3
- REST API query parameters

---

## ✅ Conclusion

This project successfully demonstrates how AWS serverless services can automate EC2 instance management.

Using API Gateway and Lambda, EC2 instances can be started or stopped via simple HTTP requests, eliminating manual intervention and enabling automated cloud infrastructure control.