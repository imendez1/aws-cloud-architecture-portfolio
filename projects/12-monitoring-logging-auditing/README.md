
# Project 12 — AWS Monitoring, Logging, and Auditing Architecture

## 📌 Project Overview

This project demonstrates centralized AWS API activity auditing and persistent audit log storage using AWS CloudTrail and Amazon S3.

The implementation focuses on multi-Region audit logging, security visibility, log file integrity, resource activity tracking, and verification of successful audit log delivery.

---

## 📋 Project Status

| Category | Details |
|---|---|
| Project Number | 12 |
| Project Status | Completed — Pending GitHub Publication |
| Start Date | January 1, 2027 |
| Completion Date | January 2, 2027 |
| AWS Region | US East (Ohio) — us-east-2 |
| Project Type | Hands-on Cloud Architecture |
| AWS Account | AWS Free Plan |
| Certification Alignment | AWS Certified Solutions Architect – Associate (SAA-C03) |
| Academic Alignment | WGU D319 — AWS Cloud Architecture |

---

## 🎯 Project Objectives

- Implement AWS CloudTrail for API activity auditing.
- Configure a multi-Region CloudTrail trail.
- Establish Amazon S3 as an audit log destination.
- Verify successful CloudTrail logging.
- Examine the hierarchical organization of audit log objects.
- Identify CloudTrail digest files used for log file integrity validation.
- Verify compressed audit log delivery to Amazon S3.
- Understand centralized auditing and security monitoring architecture.
- Apply appropriate resource lifecycle management practices.

---

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| AWS CloudTrail | AWS API activity auditing |
| Amazon S3 | Persistent audit log storage |
| AWS IAM | Access management and authorization |
| JSON | Structured audit event data |
| GZIP | Compressed audit log storage |
| AWS Management Console | Resource deployment and validation |
| Mermaid | Architecture documentation |
| Visual Studio Code | Project documentation |
| Git and GitHub | Version control and portfolio management |

---

## 📋 Implementation Status

| Implementation | Status |
|---|---|
| AWS CloudTrail trail creation | Completed |
| Multi-Region trail configuration | Completed |
| Amazon S3 log destination configuration | Completed |
| CloudTrail logging status verification | Completed |
| AWSLogs directory verification | Completed |
| CloudTrail log directory verification | Completed |
| CloudTrail digest directory verification | Completed |
| Regional log directory verification | Completed |
| Compressed audit log delivery verification | Completed |
| AWS resource cleanup | Completed |
| Final project validation | Completed |

---

## 🏗️ Architecture Diagram

```mermaid
flowchart TD
    A["AWS Users, Roles and Services"] --> B["AWS API Activity"]
    B --> C["AWS CloudTrail"]
    C --> D["Multi-Region Trail"]
    D --> E["Amazon S3 Audit Log Bucket"]
    E --> F["AWSLogs Directory"]
    F --> G["AWS Account Directory"]
    G --> H["CloudTrail Logs"]
    G --> I["CloudTrail Digest"]
    H --> J["Regional Log Directory"]
    J --> K["Date-Based Log Directories"]
    K --> L["Compressed JSON Audit Logs"]
    I --> M["Log File Integrity Information"]
```

### Architecture Overview

AWS API activity generates audit events that are recorded by AWS CloudTrail.

The configured multi-Region trail delivers audit log files to an Amazon S3 bucket for persistent storage.

CloudTrail organizes delivered log files by AWS account, Region, and date. Digest files provide information used to support log file integrity validation.

---

# Implementation 01 — AWS CloudTrail Audit Logging

## Objective

Deploy and validate a multi-Region CloudTrail trail that delivers AWS audit log files to Amazon S3.

## Environment Configuration

| Component | Configuration |
|---|---|
| AWS Service | AWS CloudTrail |
| Trail Name | dct-lab-training-trail |
| Home Region | US East (Ohio) — us-east-2 |
| Multi-Region Trail | Enabled |
| Organization Trail | Not configured |
| Log Destination | Amazon S3 |
| CloudTrail Insights | Disabled |
| CloudWatch Logs Integration | Not configured |
| Log File Validation | Digest directory observed |
| Trail Logging Status | Logging |
| Log File Format | Compressed JSON (.json.gz) |

---

## Deployment Process

### 1. Create the CloudTrail Trail

Created a CloudTrail trail using the AWS Management Console.

Configured the trail to deliver audit logs to an Amazon S3 bucket.

Verified that the trail was successfully created and that its status indicated active logging.

The trail was configured as a multi-Region trail with US East (Ohio) as its home Region.

![CloudTrail Successful Creation](images/cloudtrail-successful-creation.png)

### 2. Verify the Amazon S3 Log Destination

Navigated to the Amazon S3 bucket associated with the CloudTrail trail.

Verified the presence of the AWSLogs directory used to organize delivered audit log files.

![CloudTrail S3 Log Destination](images/cloudtrail-s3-log-destination.png)

### 3. Verify the AWSLogs Directory

Opened the AWSLogs directory and verified the presence of an account-specific directory.

This structure supports the organization of audit records associated with an AWS account.

The account identifier has been redacted from the screenshot for privacy protection.

![CloudTrail AWSLogs Directory](images/cloudtrail-awslogs-directory.png)

### 4. Verify CloudTrail Log and Digest Directories

Navigated to the account-specific directory and verified the presence of the following directories:

- CloudTrail
- CloudTrail-Digest

The CloudTrail directory contains audit log objects.

The CloudTrail-Digest directory supports log file integrity validation by storing digest information.

![CloudTrail Log and Digest Directories](images/cloudtrail-log-and-digest-directories.png)

### 5. Verify Regional Log Organization

Opened the CloudTrail directory and confirmed the presence of the us-east-2 regional directory.

This demonstrates how CloudTrail organizes stored audit logs according to the AWS Region associated with recorded activity.

![CloudTrail Regional Log Directory](images/cloudtrail-regional-log-directory.png)

### 6. Verify Audit Log File Delivery

Navigated through the regional and date-based directories.

Confirmed that two compressed audit log files had been delivered to Amazon S3.

The presence of these objects verified successful CloudTrail log delivery.

![CloudTrail Compressed Log Files](images/cloudtrail-compressed-log-files.png)

---

## 📁 CloudTrail Log Storage Structure

The following represents the observed log storage hierarchy. Account-specific identifiers and filenames are replaced with placeholders.

```text
Amazon S3 Audit Log Bucket/
└── AWSLogs/
    └── ACCOUNT-ID/
        ├── CloudTrail/
        │   └── us-east-2/
        │       └── 2027/
        │           └── 01/
        │               └── 02/
        │                   ├── audit-log-1.json.gz
        │                   └── audit-log-2.json.gz
        └── CloudTrail-Digest/
```

The filenames above are illustrative placeholders and do not represent the original object names.

---

## ✅ Implementation Validation

| Validation | Result |
|---|---|
| CloudTrail trail creation | Successful |
| Multi-Region configuration | Verified |
| Active logging status | Verified |
| Amazon S3 destination | Verified |
| AWSLogs directory | Verified |
| Account-specific directory | Verified |
| CloudTrail directory | Verified |
| CloudTrail-Digest directory | Verified |
| Regional directory | Verified |
| Compressed log delivery | Successful |
| Number of observed audit log files | 2 |
| Resource cleanup | Confirmed |

Successful log delivery was verified through the Amazon S3 console. Individual audit event contents and cryptographic digest verification were not tested as part of this implementation.

---

## 📊 AWS Monitoring, Logging, and Auditing Concepts

### AWS CloudTrail

AWS CloudTrail provides visibility into AWS account activity by recording API events for auditing, security investigations, compliance, and operational troubleshooting.

### CloudTrail Event Categories

| Event Category | Purpose |
|---|---|
| Management Events | Record control-plane operations |
| Data Events | Record resource-level data operations |
| Insights Events | Identify unusual API activity patterns |
| Network Activity Events | Record supported API activity through VPC endpoints |

### CloudTrail Event History vs. Trails

| Feature | Event History | CloudTrail Trail |
|---|---|---|
| Recent management event history | Supported | Supported when configured |
| Retention | 90 days | Determined by log storage configuration |
| Amazon S3 delivery | No | Supported |
| Multi-Region logging | Viewed by Region | Supported |
| Long-term audit storage | No | Supported |

### Log File Integrity Validation

CloudTrail log file integrity validation uses digest files and cryptographic verification to help detect whether delivered audit logs have been modified or deleted.

The digest directory was observed during this implementation. A separate cryptographic validation operation was not performed.

---

## 🔐 Security Considerations

The following security practices are relevant to centralized audit logging:

- Apply least-privilege IAM permissions.
- Restrict unauthorized modification or deletion of CloudTrail trails.
- Maintain appropriate S3 bucket access restrictions.
- Encrypt audit logs at rest.
- Protect audit records against unauthorized deletion.
- Configure appropriate log retention policies.
- Enable log file integrity validation where required.
- Consider centralized audit logging across multiple AWS accounts.
- Monitor privileged and unauthorized API activity.
- Avoid publishing sensitive audit event contents.

These represent architectural security recommendations and are not all separately validated implementations.

All six portfolio screenshots were sanitized to remove personal identifying information, AWS account identifiers, ARNs, bucket names, and unique log object names.

---

## 💰 Cost Management and Resource Lifecycle

The exercise was conducted within an AWS learning environment.

Cost management considerations include:

- Review CloudTrail event logging configuration.
- Monitor Amazon S3 audit log storage.
- Configure appropriate retention and lifecycle policies.
- Avoid unnecessary duplicate logging.
- Remove temporary laboratory resources when exercises are complete.

The temporary CloudTrail trail, associated S3 resources, and other exercise resources were removed following successful validation.

Resource cleanup was confirmed by the learner.

---

## 🧪 Troubleshooting and Lessons Learned

| Topic | Learning Outcome |
|---|---|
| Audit logging | CloudTrail records AWS account and API activity |
| Persistent storage | Trails support delivery of audit logs to Amazon S3 |
| Multi-Region logging | A single multi-Region trail supports broader account visibility |
| Log organization | Audit logs are organized by account, Region, and date |
| Log file integrity | Digest files support detection of audit log modifications |
| Log delivery | Successful trail creation and successful log delivery should be validated separately |
| Resource lifecycle | Temporary resources should be removed after laboratory validation |

---

## 🏛️ AWS Well-Architected Framework Alignment

| Pillar | Project Alignment |
|---|---|
| Operational Excellence | Activity tracking and operational visibility |
| Security | API auditing, accountability, and log integrity |
| Reliability | Persistent storage of audit records |
| Performance Efficiency | Compressed audit log storage |
| Cost Optimization | Appropriate log retention and resource cleanup |
| Sustainability | Removal of unnecessary laboratory resources |

---

## 📚 AWS Certification Alignment

This project reinforces the following AWS Certified Solutions Architect – Associate (SAA-C03) concepts:

- AWS CloudTrail.
- AWS account activity auditing.
- Management and data events.
- Multi-Region trails.
- Centralized audit log storage.
- Amazon S3 integration.
- Log file integrity validation.
- Security auditing and compliance.
- Infrastructure visibility.
- Resource lifecycle and cost management.

---

## 📁 Repository Structure

```text
12-monitoring-logging-auditing/
├── README.md
└── images/
    ├── cloudtrail-awslogs-directory.png
    ├── cloudtrail-compressed-log-files.png
    ├── cloudtrail-log-and-digest-directories.png
    ├── cloudtrail-regional-log-directory.png
    ├── cloudtrail-s3-log-destination.png
    └── cloudtrail-successful-creation.png
```

---

## ✅ Project Conclusion

This project demonstrates practical experience deploying AWS CloudTrail and validating centralized audit log delivery to Amazon S3.

The implementation provides a foundation for understanding AWS security auditing, API activity monitoring, persistent log storage, and audit log integrity.

Successful trail creation, active logging, regional log organization, and compressed log delivery were verified through the AWS Management Console.

---

## 👤 Author

**Isaac Mendez**

IT Operations Professional | Aspiring AWS Cloud Engineer | Infrastructure Automation

Bachelor of Science in Cloud and Network Engineering — AWS Track

Western Governors University (WGU)

GitHub: https://github.com/imendez1

---

[Return to AWS Cloud Architecture Portfolio](../../README.md)