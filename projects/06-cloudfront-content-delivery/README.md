
# Project 06 – Amazon CloudFront Content Delivery and Caching

## Project Overview

This project demonstrates the implementation of a content delivery architecture using Amazon CloudFront and multiple Amazon S3 origins.

The implementation focuses on configuring CloudFront distributions, managing cache behaviors, implementing path-based content routing, and securing Amazon S3 origin access using Origin Access Control (OAC).

The project was completed as part of my hands-on preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification.

**Project Status:** Completed  
**Completion Date:** December 6, 2026

---

## Project Objectives

- Configure an Amazon CloudFront distribution.
- Integrate multiple Amazon S3 origins.
- Configure Amazon S3 static website hosting.
- Implement path-based content routing.
- Configure CloudFront cache behaviors and caching policies.
- Secure S3 origin access using Origin Access Control (OAC).
- Validate content delivery through CloudFront.
- Perform AWS resource cleanup following implementation.

---

## Lab Environment

| Component | Configuration |
|---|---|
| Cloud Provider | Amazon Web Services (AWS) |
| AWS Account | AWS Free Plan |
| AWS Region | US East (Ohio) – us-east-2 |
| Content Delivery Service | Amazon CloudFront (Global) |
| Operating System | Microsoft Windows |
| Development Environment | Visual Studio Code |
| Management Interface | AWS Management Console |
| Version Control | Git and GitHub |
| Certification Track | AWS Solutions Architect – Associate (SAA-C03) |

---

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon CloudFront | Global content delivery and caching |
| Amazon S3 | Storage and hosting of website, image, and PDF content |
| Origin Access Control (OAC) | Secure CloudFront access to S3 REST origins |
| Amazon S3 Bucket Policies | Resource-based access control for S3 origins |

---

## Architecture Overview

The architecture uses a single CloudFront distribution connected to three separate Amazon S3 origins.

CloudFront cache behaviors determine which origin processes a request based on the requested content path.

The following diagram illustrates the implemented architecture. Path patterns are representative examples.

```mermaid
flowchart TD
    U[Website Visitors] --> CF[Amazon CloudFront Distribution]

    CF --> DB[Default Behavior]
    CF --> IB[Image Behavior - *.jpg]
    CF --> PB[PDF Behavior - *.pdf]

    DB --> WO[S3 Website Endpoint]
    IB --> OAC1[Origin Access Control]
    PB --> OAC2[Origin Access Control]

    WO --> S1[(S3 Website Bucket)]
    OAC1 --> S2[(S3 Image Bucket)]
    OAC2 --> S3[(S3 PDF Bucket)]
```

### Architecture Components

| Origin | Content Type | Access Method |
|---|---|---|
| Website origin | HTML and website content | S3 static website endpoint |
| Image origin | JPG image files | S3 REST endpoint with OAC |
| PDF origin | PDF documents | S3 REST endpoint with OAC |

This architecture demonstrates how a single CloudFront distribution can deliver content stored across multiple origins.

---

## Hands-On Implementation

### 1. Amazon S3 Bucket Configuration

Configured three separate Amazon S3 buckets to organize content according to its intended purpose.

The buckets were designated for:

- Static website content.
- JPG image content.
- PDF document content.

Separating content into dedicated origins provides flexibility when managing content delivery, access permissions, and caching behavior.

### 2. Amazon S3 Static Website Hosting

Configured an Amazon S3 bucket to host static website content.

Implementation activities included:

- Enabling static website hosting.
- Configuring the index document.
- Uploading website content.
- Identifying the S3 website endpoint.
- Using the website endpoint as a CloudFront custom origin.

An S3 static website endpoint is treated as a custom origin by CloudFront and does not support Origin Access Control.

### 3. Amazon CloudFront Distribution

Configured an Amazon CloudFront distribution to deliver content from the S3 website origin.

Implementation activities included:

- Creating a CloudFront distribution.
- Configuring the initial website origin.
- Establishing the default cache behavior.
- Configuring the initial caching policy.
- Adding separate origins for image and PDF content.

The distribution provides a centralized entry point for accessing content across multiple S3 origins.

### 4. Origin Access Control (OAC)

Configured Origin Access Control for the image and PDF S3 origins.

OAC allows CloudFront to authenticate requests to supported Amazon S3 origins using AWS Signature Version 4.

Implementation activities included:

- Configuring OAC for S3 REST origins.
- Associating origin access controls with CloudFront origins.
- Configuring the corresponding S3 bucket permissions.
- Establishing controlled access between CloudFront and Amazon S3.

```mermaid
flowchart LR
    U[Viewer] --> CF[CloudFront]
    CF --> OAC[OAC - Signed Request]
    OAC --> S3[(Amazon S3)]
    BP[S3 Bucket Policy] -. Authorizes Access .-> S3
```

OAC is the recommended alternative to the legacy Origin Access Identity (OAI) mechanism for supported S3 origins.

### 5. CloudFront Cache Behaviors and Path-Based Routing

Configured additional CloudFront cache behaviors to route requests to the appropriate S3 origin.

The following table illustrates the routing logic.

| Example Path Pattern | Destination Origin |
|---|---|
| `*.jpg` | S3 image origin |
| `*.pdf` | S3 PDF origin |
| Default `*` | S3 website origin |

CloudFront evaluates ordered cache behaviors and uses the first matching path pattern. Requests that do not match a specific behavior are processed by the default behavior.

This configuration enables multiple content types to be delivered through a single CloudFront distribution.

```mermaid
flowchart TD
    R[Incoming Content Request] --> CF[CloudFront]
    CF --> J{JPG Request?}

    J -->|Yes| I[S3 Image Origin]
    J -->|No| P{PDF Request?}

    P -->|Yes| D[S3 PDF Origin]
    P -->|No| W[S3 Website Origin]
```

### 6. CloudFront Caching Configuration

Configured CloudFront caching settings as part of the distribution and cache behavior implementation.

The initial configuration used a disabled caching policy to demonstrate content retrieval and behavior-based origin selection.

The exercise reinforced the relationship between:

- Cache behaviors.
- Cache policies.
- Origin selection.
- Cache keys.
- Time to Live (TTL).
- Content delivery performance.

In a production environment, caching policies should be selected according to application requirements, content freshness, and performance objectives.

### 7. Content Delivery Validation

Completed the hands-on exercise involving CloudFront content delivery across multiple S3 origins.

The validation objectives included:

- Confirming CloudFront distribution availability.
- Verifying website content delivery.
- Validating image and PDF origin selection.
- Confirming path-based routing behavior.
- Reviewing origin access configuration.

The hands-on implementation was successfully completed.

---

## CloudFront Caching Concepts

The following conceptual diagram illustrates how CloudFront handles cache hits and cache misses.

```mermaid
flowchart TD
    U[Viewer Request] --> E[CloudFront Edge Location]
    E --> C{Content Cached?}

    C -->|Cache Hit| R[Return Cached Content]
    C -->|Cache Miss| O[Retrieve Content from Origin]

    O --> S[(Amazon S3 Origin)]
    S --> E2[Return and Cache Eligible Content]
    E2 --> R
    R --> V[Viewer Receives Content]
```

### Cache Hits

When requested content is available and valid in the cache, CloudFront can return the cached response without contacting the origin.

### Cache Misses

When requested content is unavailable or requires retrieval from the origin, CloudFront forwards the request to the appropriate origin.

Eligible responses can then be cached according to the configured caching policy.

### Caching Benefits

- Reduced content delivery latency.
- Reduced origin request volume.
- Improved application responsiveness.
- Improved scalability for frequently requested content.
- Potential reduction in origin infrastructure costs.

---

## Security Considerations and Best Practices

The implementation reinforced several AWS security and content delivery best practices.

- Use Origin Access Control for supported Amazon S3 origins.
- Apply least-privilege permissions through S3 bucket policies.
- Restrict direct public access to private S3 REST origins.
- Avoid exposing unnecessary origin resources.
- Configure appropriate CloudFront cache behaviors.
- Use HTTPS for secure viewer communication.
- Avoid including sensitive AWS account information in public documentation.
- Remove temporary AWS resources after completing hands-on exercises.

### Production Architecture Considerations

The lab used an S3 static website endpoint as its default origin.

For a production architecture that requires private S3 content and encrypted origin communication, consider using a regular S3 REST endpoint with OAC instead of the S3 website endpoint.

CloudFront can also be configured with a default root object and additional request handling when required by the application.

These are recommended production enhancements rather than additional implementations performed during this project.

---

## Technical Skills Demonstrated

- Amazon CloudFront distribution configuration.
- Amazon S3 static website hosting.
- Multi-origin content delivery architecture.
- CloudFront cache behavior configuration.
- Path-based request routing.
- Origin Access Control configuration.
- Amazon S3 bucket policy management.
- Content delivery validation.
- Cloud resource lifecycle management.
- AWS architecture documentation.
- Mermaid architecture diagram development.
- Git and GitHub version control.

---

## AWS Well-Architected Framework Alignment

| Pillar | Project Alignment |
|---|---|
| Security | Controlled S3 origin access using OAC and bucket permissions |
| Performance Efficiency | Edge-based content delivery and configurable caching |
| Cost Optimization | Caching concepts and removal of temporary AWS resources |
| Operational Excellence | Structured implementation, validation, and documentation |

---

## AWS Resource Cleanup

Following successful completion of the hands-on exercise, the temporary AWS resources associated with this project were removed.

Cleanup included the lab-specific CloudFront and Amazon S3 resources.

Resource cleanup was completed on December 6, 2026.

---

## Project Results

Successfully implemented a CloudFront content delivery architecture integrating multiple Amazon S3 origins.

The project demonstrated:

- Centralized content delivery through Amazon CloudFront.
- Separation of website, image, and document content.
- Path-based routing using CloudFront cache behaviors.
- Controlled S3 origin access using OAC.
- Practical understanding of CloudFront caching configuration.
- Responsible management and cleanup of AWS resources.

This implementation strengthened my practical understanding of AWS content delivery, storage integration, security, and performance optimization.

---

## AWS Certification Alignment

This project supports preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification.

Relevant exam domains include:

- Domain 1: Design Secure Architectures.
- Domain 2: Design Resilient Architectures.
- Domain 3: Design High-Performing Architectures.
- Domain 4: Design Cost-Optimized Architectures.

The implementation primarily emphasizes secure content delivery and high-performing architecture design.

---

## References

- [Amazon CloudFront Documentation](https://docs.aws.amazon.com/cloudfront/)
- [Amazon S3 Documentation](https://docs.aws.amazon.com/s3/)
- [CloudFront Cache Behaviors](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/DownloadDistValuesCacheBehavior.html)
- [Restrict Access to an Amazon S3 Origin](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/private-content-restricting-access-to-s3.html)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
- [Digital Cloud Training](https://digitalcloud.training/)

---

## Author

**Isaac Mendez**

IT Operations Service Delivery Professional  
AWS Certified Cloud Practitioner  
AWS Solutions Architect – Associate Candidate

GitHub: [imendez1](https://github.com/imendez1)

[Return to AWS Cloud Architecture Portfolio](../../README.md)
