# 📦 Azure Blob to Cosmos DB Integration Project

## 📌 Objective
To implement an event-driven serverless architecture where a file uploaded to Azure Blob Storage automatically triggers an Azure Function, which stores the file details in Azure Cosmos DB.

---

## 🏗️ Architecture Overview

Azure Blob Storage → Azure Function (Blob Trigger) → Azure Cosmos DB

This setup ensures automatic processing of files using serverless cloud services.

---

## 🛠️ Azure Services Used

- Azure Storage Account (Blob Storage)
- Azure Function App
- Azure Cosmos DB (SQL API)
- Application Settings (Connection String)

---

## ⚙️ Implementation Steps

### 1️⃣ Create Storage Account
- Created a Storage Account in Azure.
- Created a container named **uploads**.
- Uploaded sample files (index.html, style.css, script.js).

---

### 2️⃣ Create Azure Cosmos DB
- Created Cosmos DB account (SQL API).
- Created Database: **ServerlessDB**
- Created Container: **uploads**
- Partition Key: **/id**

---

### 3️⃣ Create Azure Function App
- Runtime: .NET
- OS: Windows
- Created a Blob Trigger Function.
- Trigger Path: `uploads/{name}`

---

### 4️⃣ Configure Cosmos DB Connection
- Copied the **Primary Connection String** from Cosmos DB → Keys.
- Added it to Function App → Configuration → Application Settings.
- Setting Name:

```
aman-cosmos-db-123_DOCUMENTDB
```

- Value: Primary Connection String

---

### 5️⃣ Function Code Used

```csharp
using System;
using Microsoft.Azure.WebJobs;
using Microsoft.Extensions.Logging;

public static class BlobToCosmos
{
    [FunctionName("BlobToCosmos")]
    public static void Run(
        [BlobTrigger("uploads/{name}", Connection = "AzureWebJobsStorage")] string myBlob,
        string name,
        [CosmosDB(
            databaseName: "ServerlessDB",
            containerName: "uploads",
            Connection = "aman-cosmos-db-123_DOCUMENTDB")] out dynamic outputDocument,
        ILogger log)
    {
        outputDocument = new
        {
            id = Guid.NewGuid().ToString(),
            fileName = name,
            content = myBlob,
            uploadedAt = DateTime.UtcNow
        };

        log.LogInformation($"Blob processed: {name}");
    }
}
```

---

## 📊 Testing & Verification

1. Uploaded a new file to Blob Storage.
2. Azure Function triggered automatically.
3. Logs showed function execution.
4. Verified document creation in Cosmos DB → Data Explorer → uploads → Items.

---

## ✅ Result

- Blob upload successfully triggered Azure Function.
- File metadata stored in Cosmos DB.
- Event-driven serverless workflow implemented successfully.

---

## 🎯 Key Learnings

- How Blob Triggers work in Azure Functions.
- How to connect Azure Function to Cosmos DB.
- Importance of partition keys in Cosmos DB.
- Configuring connection strings securely using Application Settings.

---

## 📌 Conclusion

This project demonstrates how Azure serverless services can be integrated to automatically process and store data in the cloud using an event-driven architecture model.

---

