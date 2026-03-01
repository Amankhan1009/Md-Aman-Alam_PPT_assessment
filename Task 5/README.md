# 🌐 Static Website Hosting using Amazon S3

## 📌 Project Overview

This project demonstrates how to host a static website using Amazon S3 without using any server. It explains how to configure an S3 bucket, upload website files, enable static website hosting, and make the website publicly accessible using a bucket policy.

This is a serverless and cost-effective hosting solution provided by AWS.

---

## 🎯 Objective

- Learn serverless hosting using Amazon S3
- Understand S3 bucket configuration
- Configure public access using bucket policy
- Deploy static website without EC2

---

## 🛠️ AWS Service Used

- Amazon S3 (Simple Storage Service)

---

## 📂 Project Structure

```
├── index.html          # Main website file
├── style.css           # CSS file (if used)
├── images/             # Images folder (if any)
└── README.md           # Project documentation
```

---

## 🚀 Implementation Steps

### Step 1: Create S3 Bucket

1. Login to AWS Console  
2. Navigate to Amazon S3  
3. Click **Create Bucket**  
4. Enter a globally unique bucket name  
5. Uncheck **Block all public access**  
6. Acknowledge the warning  
7. Click **Create bucket**

---

### Step 2: Upload Website Files

1. Open the created bucket  
2. Click **Upload**  
3. Upload `index.html` and other required files  
4. Click **Upload**

---

### Step 3: Enable Static Website Hosting

1. Go to **Properties**  
2. Scroll to **Static Website Hosting**  
3. Click **Edit**  
4. Enable Static Website Hosting  
5. Enter:
   - Index document: `index.html`  
6. Save changes  

AWS will generate a Website Endpoint URL.

---

### Step 4: Add Bucket Policy

Go to **Permissions → Bucket Policy** and add:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "PublicReadGetObject",
      "Effect": "Allow",
      "Principal": "*",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::your-bucket-name/*"
    }
  ]
}
```

Replace `your-bucket-name` with your actual bucket name.

---

## 🌍 Output

After configuration, the website is accessible using the S3 Website Endpoint URL:

```
http://your-bucket-name.s3-website-region.amazonaws.com
```

The website is now publicly available.

---

## 📸 Proof of Completion

- Screenshot 1: Static Website Hosting Enabled  
- Screenshot 2: Website Accessible in Browser  

---

## 📚 Key Learnings

- Understanding static website hosting  
- Working with Amazon S3  
- Configuring bucket policies  
- Managing public access permissions  
- Deploying serverless web hosting  

---

## 🔥 Conclusion

Successfully hosted a static website using Amazon S3 without using any server or EC2 instance. This project demonstrates a scalable, secure, and cost-effective serverless hosting solution in AWS.