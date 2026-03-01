# 🌍 CloudFront Distribution for S3 Static Website

## 📌 Project Overview

This project demonstrates how to host a static website on Amazon S3 and deliver it globally using Amazon CloudFront (CDN).

CloudFront improves website performance by caching content at edge locations worldwide and delivering it with low latency.

---

## 🎯 Objective

To understand global content distribution using:

- Amazon S3 (Static Website Hosting)
- Amazon CloudFront (CDN)

---

## 🏗 Architecture

User (Browser)
        ↓
CloudFront (CDN - Edge Locations)
        ↓
Amazon S3 Bucket (Static Website Files)

---

## 🛠 AWS Services Used

- **Amazon S3** – Hosts static website files (HTML, CSS, JS, images)
- **Amazon CloudFront** – Content Delivery Network (CDN) for faster delivery

---

## 🔄 Working Flow

1. Static website files are uploaded to an S3 bucket.
2. Static website hosting is enabled in S3.
3. A CloudFront distribution is created with S3 as the origin.
4. CloudFront caches website content at global edge locations.
5. Users access the website through the CloudFront URL.
6. Content is delivered from the nearest edge location for better performance.

---

## 📝 Implementation Steps

### Step 1: Create S3 Bucket
- Create a new S3 bucket.
- Disable "Block all public access".
- Upload static website files (index.html, CSS, etc.).

### Step 2: Enable Static Website Hosting
- Go to Bucket → Properties.
- Enable Static Website Hosting.
- Set index document as `index.html`.

### Step 3: Configure Bucket Policy
- Add public read access policy to allow website access.

### Step 4: Create CloudFront Distribution
- Select S3 bucket as origin.
- Enable Origin Access Control (OAC).
- Set Viewer Protocol Policy to redirect HTTP to HTTPS.
- Deploy distribution.

### Step 5: Access Website
- Use CloudFront domain name (e.g., dxxxxx.cloudfront.net).
- Website loads via CDN.

---

## 📷 Proof of Implementation

- Screenshot 1: S3 Static Website Endpoint Working
- Screenshot 2: CloudFront Distribution Deployed and Website Accessible

---

## 🎓 Key Concepts Learned

- Static website hosting using S3
- Content Delivery Network (CDN)
- CloudFront origin configuration
- Edge locations and caching
- Secure content delivery with HTTPS

---

## 🔍 Benefits of Using CloudFront

- Faster global content delivery
- Reduced latency
- Built-in HTTPS support
- Improved security
- Better scalability

---

## ✅ Conclusion

This project successfully integrates Amazon S3 static website hosting with Amazon CloudFront to deliver content globally using a CDN.

By using CloudFront, website performance is improved through caching and edge location delivery, ensuring faster and more reliable access for users worldwide.