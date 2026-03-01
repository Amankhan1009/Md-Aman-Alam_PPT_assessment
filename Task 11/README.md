# 📩 S3 Upload Email Notification using Lambda + SNS

## 📌 Project Overview
This project demonstrates an event-driven architecture in AWS.  
Whenever a file is uploaded to an Amazon S3 bucket, a Lambda function is automatically triggered, which sends an email notification using Amazon SNS.

---

## 🎯 Objective
To understand and implement AWS event-driven architecture using:
- Amazon S3
- AWS Lambda
- Amazon SNS
- IAM Roles

---

## 🏗 Architecture

S3 (File Upload)  
↓  
Lambda Function  
↓  
SNS Topic  
↓  
Email Notification  

---

## 🛠 AWS Services Used

- **Amazon S3** – Stores uploaded files and triggers events
- **AWS Lambda** – Serverless compute service to process events
- **Amazon SNS** – Sends email notifications
- **IAM** – Manages permissions securely

---

## 🔄 Working Flow

1. A user uploads a file to the S3 bucket.
2. S3 triggers the Lambda function.
3. Lambda extracts:
   - Bucket name
   - File name
4. Lambda publishes a message to the SNS topic.
5. SNS sends an email notification to the subscribed email address.

---

## 🧠 Lambda Function Code (Python)

```python
import json
import boto3

sns = boto3.client('sns')

SNS_TOPIC_ARN = "YOUR_SNS_TOPIC_ARN"

def lambda_handler(event, context):

    bucket_name = event['Records'][0]['s3']['bucket']['name']
    file_name = event['Records'][0]['s3']['object']['key']

    message = f"New file uploaded!\n\nBucket: {bucket_name}\nFile: {file_name}"

    sns.publish(
        TopicArn=SNS_TOPIC_ARN,
        Message=message,
        Subject="S3 File Upload Notification"
    )

    return {
        'statusCode': 200,
        'body': json.dumps('Email sent successfully!')
    }
```

---

## 🔐 IAM Permissions Required

The Lambda execution role must include:

- AWSLambdaBasicExecutionRole
- AmazonSNSFullAccess
- AmazonS3ReadOnlyAccess

---

## 📷 Proof of Implementation

- Screenshot 1: S3 Bucket Created
- Screenshot 2: SNS Topic and Email Subscription Confirmed
- Screenshot 3: Email Received After File Upload

---

## 🎓 Key Concepts Learned

- Event-driven architecture
- Serverless computing
- AWS IAM role configuration
- S3 event triggers
- SNS email notifications

---

## ✅ Conclusion

This project successfully demonstrates how AWS serverless services can be integrated to automate workflows.  
When a file is uploaded to S3, the system automatically triggers a Lambda function that sends an email notification via SNS — without managing any servers.

This implementation highlights the power of event-driven architecture in building scalable and efficient cloud solutions.