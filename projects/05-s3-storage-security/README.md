
# Project 05 – Amazon S3 Storage and Security

## Project Overview

This project demonstrates the implementation, configuration, and security of Amazon Simple Storage Service (Amazon S3) through five practical hands-on exercises.

The project focuses on object storage management, encryption enforcement, event-driven notifications, temporary object access, and static website hosting.

These implementations were completed as part of my AWS Certified Solutions Architect – Associate (SAA-C03) preparation and cloud architecture portfolio development.

## Project Objectives

- Create and manage Amazon S3 buckets and objects.
- Understand S3 object storage organization and configuration.
- Enforce server-side encryption using AWS Key Management Service (AWS KMS).
- Configure event-driven notifications using Amazon SNS.
- Generate presigned URLs for temporary access to private objects.
- Deploy and validate a static website hosted on Amazon S3.
- Apply AWS security and resource management best practices.

## Lab Environment

| Component | Configuration |
|---|---|
| Cloud Provider | Amazon Web Services (AWS) |
| AWS Account | AWS Free Plan |
| AWS Region | US East (Ohio) – us-east-2 |
| Operating System | Windows |
| Command-Line Interface | PowerShell / AWS CLI |
| Code Editor | Visual Studio Code |
| Version Control | Git and GitHub |
| Completion Date | December 4, 2026 |

## AWS Services and Technologies

- Amazon Simple Storage Service (S3)
- AWS Key Management Service (KMS)
- Amazon Simple Notification Service (SNS)
- AWS Identity and Access Management (IAM)
- AWS Command Line Interface (CLI)
- S3 Bucket Policies
- JSON
- HTML

## Hands-On Implementations

### 1. Working with Amazon S3 Buckets and Objects

Created and configured Amazon S3 storage resources to understand fundamental object storage operations.

#### Implementation

- Created an S3 bucket using a globally unique bucket name.
- Reviewed bucket configuration and security settings.
- Uploaded objects to Amazon S3.
- Worked with object storage classes.
- Organized objects using prefixes.
- Reviewed object properties and access management settings.

#### Outcome

Successfully demonstrated the creation and management of Amazon S3 buckets and objects while developing an understanding of object storage architecture and configuration.

### 2. Enforcing Encryption with AWS KMS

Implemented an S3 bucket policy to enforce server-side encryption using AWS Key Management Service.

#### Implementation

- Configured an S3 bucket for encryption enforcement.
- Implemented a bucket policy requiring SSE-KMS for object uploads.
- Tested an upload request without the required encryption configuration.
- Verified that the unauthorized upload was denied.
- Uploaded an object using the required KMS encryption configuration.
- Verified that the compliant upload was successful.

#### Architecture

```mermaid
flowchart TD
    A[Object Upload Request] --> B[S3 Bucket Policy]
    B --> C{SSE-KMS Specified?}
    C -->|Yes| D[AWS KMS]
    D --> E[Encrypted S3 Object]
    C -->|No| F[Access Denied]
```

#### Outcome

Successfully enforced an encryption requirement through an S3 resource-based policy and validated both compliant and noncompliant upload requests.

### 3. Configuring S3 Event Notifications

Implemented an event-driven notification solution using Amazon S3 and Amazon SNS.

#### Implementation

- Created an Amazon SNS topic.
- Configured an email subscription.
- Confirmed the SNS subscription.
- Configured the SNS topic access policy to permit notifications from Amazon S3.
- Configured S3 event notifications for object creation events.
- Uploaded a test object to the S3 bucket.
- Verified successful delivery of the event notification by email.

#### Architecture

```mermaid
flowchart LR
    A[Object Upload] --> B[Amazon S3]
    B --> C[S3 Event Notification]
    C --> D[Amazon SNS Topic]
    D --> E[Email Subscriber]
```

#### Outcome

Successfully implemented and validated an event-driven notification workflow that automatically delivered an email notification following an S3 object creation event.

### 4. Generating S3 Presigned URLs

Implemented temporary access to private S3 objects using presigned URLs generated through the AWS CLI.

#### Implementation

- Prepared a private object stored in Amazon S3.
- Used the AWS CLI to generate a presigned URL.
- Configured the URL with a limited expiration period.
- Tested temporary access to the object.
- Validated access without requiring the recipient to provide AWS credentials.

#### Example AWS CLI Command

The following command uses placeholder resource names for documentation purposes.

```powershell
aws s3 presign s3://example-bucket/example.pdf --expires-in 3600 --region us-east-2
```

#### Architecture

```mermaid
flowchart LR
    A[Authorized AWS Principal] --> B[AWS CLI]
    B --> C[Presigned URL]
    C --> D[External Recipient]
    D --> E[Private S3 Object]
```

#### Outcome

Successfully demonstrated temporary access to a private S3 object without making the bucket publicly accessible or sharing AWS credentials.

### 5. Hosting a Static Website on Amazon S3

Implemented a serverless static website using Amazon S3 static website hosting.

#### Implementation

- Created an S3 bucket for website content.
- Configured public access settings for the demonstration.
- Enabled static website hosting.
- Configured `index.html` as the default index document.
- Uploaded HTML and image files.
- Configured a bucket policy allowing public read access through `s3:GetObject`.
- Retrieved the S3 website endpoint.
- Tested and validated the website through a web browser.

#### Architecture

```mermaid
flowchart TD
    A[Website Visitor] -->|HTTP| B[S3 Website Endpoint]
    B --> C[Amazon S3 Bucket]
    C --> D[index.html]
    C --> E[Image Files]
    C --> F[Static Website Assets]
```

#### Outcome

Successfully deployed and validated a static website using Amazon S3 without provisioning compute instances or managing a traditional web server.

The implementation also demonstrated the limitations of S3 website endpoints, including the absence of native HTTPS support.

## Security Best Practices

The following security principles were applied or reinforced throughout this project:

- Follow the principle of least privilege.
- Use resource-based policies to control S3 access.
- Enforce encryption requirements for sensitive workloads.
- Use temporary access mechanisms instead of sharing permanent credentials.
- Keep S3 buckets private unless public access is explicitly required.
- Restrict service-to-service permissions to authorized resources.
- Avoid exposing sensitive information in public repositories.
- Remove temporary AWS resources after completing hands-on exercises.

Public access was enabled specifically for the static website demonstration using non-production content.

For production environments, a recommended alternative is Amazon CloudFront with HTTPS, a private S3 REST origin, and Origin Access Control (OAC).

## Technical Skills Demonstrated

- Amazon S3 Bucket Configuration
- Object Storage Management
- S3 Bucket Policy Configuration
- AWS KMS Encryption Enforcement
- JSON Policy Configuration
- Amazon SNS Topic Configuration
- Event-Driven Architecture
- AWS CLI Operations
- S3 Presigned URL Generation
- Temporary Resource Access
- Static Website Deployment
- Cloud Security and Access Management
- Resource Cleanup and Cost Awareness

## Project Results

| Implementation | Result |
|---|---|
| S3 Bucket and Object Management | Successfully Completed |
| AWS KMS Encryption Enforcement | Successfully Completed |
| S3 Event Notifications | Successfully Completed |
| S3 Presigned URLs | Successfully Completed |
| S3 Static Website Hosting | Successfully Completed |

All five documented hands-on implementations were successfully completed.

Temporary AWS resources associated with these exercises were cleaned up following completion of the project.

## Certification Alignment

This project supports preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification.

| Exam Domain | Project Alignment |
|---|---|
| Design Secure Architectures | Encryption enforcement, access policies, and temporary object access |
| Design Resilient Architectures | Managed object storage and event-driven integrations |
| Design High-Performing Architectures | Scalable object storage and serverless static content delivery |
| Design Cost-Optimized Architectures | Managed storage, serverless hosting, and resource cleanup |

## References

- [Amazon S3 Documentation](https://docs.aws.amazon.com/s3/)
- [AWS Key Management Service Documentation](https://docs.aws.amazon.com/kms/)
- [Amazon SNS Documentation](https://docs.aws.amazon.com/sns/)
- [AWS CLI Documentation](https://docs.aws.amazon.com/cli/)
- [Amazon S3 Static Website Hosting](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteHosting.html)
- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
- [Digital Cloud Training](https://digitalcloud.training/)

## Author

**Isaac Mendez**

AWS Cloud Architecture Portfolio

[GitHub Profile](https://github.com/imendez1)
