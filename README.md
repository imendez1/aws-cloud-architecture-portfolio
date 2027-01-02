# AWS Cloud Architecture Portfolio

Hands-on AWS cloud architecture projects demonstrating networking, security, automation, high availability, and infrastructure design.

## About This Portfolio

This repository documents my hands-on learning and practical experience with Amazon Web Services (AWS).

The projects focus on cloud architecture, identity and access management, security, networking, compute services, monitoring, and infrastructure automation.

I am currently pursuing a Bachelor of Science in Cloud and Network Engineering at Western Governors University (WGU), following the AWS specialization.

**Certification Path:** AWS Certified Cloud Practitioner (Completed) → AWS Certified Solutions Architect – Associate (In Progress) → AWS Certified CloudOps Engineer – Associate (Planned)

## AWS Projects

### Project 01 — AWS IAM Security Fundamentals

**Status:** Completed — November 16, 2026

**AWS Services and Technologies:** AWS IAM, AWS Organizations, AWS STS, AWS CLI, AWS CloudShell, IAM Policy Simulator.

**Project Summary:**

Explored AWS Identity and Access Management (IAM), including authentication, authorization, IAM users, permissions policies, least-privilege security, MFA concepts, permissions boundaries, and Service Control Policies (SCPs).

**Hands-On Activities:**

- Created and managed an IAM test user.
- Assigned and subsequently removed administrative permissions.
- Investigated IAM authorization restrictions.
- Tested EC2 and S3 permissions using the IAM Policy Simulator.
- Created a sample least-privilege Amazon S3 JSON policy.
- Documented AWS Organizations restrictions encountered during the exercises.

[View Project 01 — AWS IAM Security Fundamentals](projects/01-iam-security/README.md)

---

### Project 02 — Amazon EC2 Compute and Networking

**Status:** Completed — November 18, 2026

**AWS Region:** US East (Ohio) — us-east-2

**AWS Services and Technologies:** Amazon EC2, Amazon VPC, IAM Roles, AWS STS, Amazon CloudWatch, EC2 User Data, EC2 Instance Metadata, Security Groups, Elastic Network Interfaces, Elastic IP Addresses, NAT Gateways.

**Project Summary:**

Deployed, configured, secured, monitored, and managed Amazon EC2 instances running Linux and Windows Server.

Implemented hands-on EC2 networking exercises involving Elastic Network Interfaces, public and private IP addressing, private subnets, bastion hosts, and NAT gateways.

Explored EC2 architecture, automated instance initialization, instance metadata security, IAM roles, CloudWatch monitoring, pricing models, and infrastructure lifecycle management.

**Hands-On Activities:**

- Launched Amazon Linux and Windows Server EC2 instances.
- Configured EC2 instance types, key pairs, and security groups.
- Connected to Linux instances using SSH and AWS-supported connection methods.
- Connected to Windows instances using Remote Desktop Protocol (RDP).
- Retrieved instance metadata using IMDSv1 and IMDSv2.
- Practiced IMDSv2 session token authentication.
- Automated Apache HTTPD installation using EC2 user data.
- Created and verified a webpage displaying EC2 instance metadata.
- Practiced assigning IAM roles and permissions to EC2 instances.
- Explored Amazon CloudWatch monitoring and EC2 status checks.
- Created and attached Elastic Network Interfaces (ENIs).
- Explored public IPv4 address changes and Elastic IP addressing.
- Created a private subnet and associated route table.
- Launched a private EC2 instance without a public IP address.
- Configured a public EC2 instance as a bastion host.
- Practiced SSH connectivity to a private instance through a bastion host.
- Created a public NAT gateway with an Elastic IP address.
- Configured private subnet routing through the NAT gateway.
- Verified outbound internet connectivity from a private EC2 instance.
- Completed AWS resource cleanup after finishing the hands-on exercises.

**Additional Concepts Studied:**

- Cluster, partition, and spread placement groups.
- Elastic Network Adapter (ENA).
- Elastic Fabric Adapter (EFA).
- Enhanced networking and high-performance computing.
- EC2 instance lifecycle and storage options.
- Amazon Machine Images (AMIs).
- AWS Nitro System and Nitro Enclaves.
- On-Demand, Reserved, and Spot Instances.
- Savings Plans and Capacity Reservations.
- Dedicated Instances and Dedicated Hosts.
- EC2 architecture patterns and cost optimization.

[View Project 02 — Amazon EC2 Compute and Networking](projects/02-ec2-compute/README.md)

---

### Project 03 — AWS Elastic Load Balancing and Auto Scaling

**Status:** Completed — November 20, 2026

**AWS Services and Technologies:** Amazon EC2, EC2 Auto Scaling, Application Load Balancer (ALB), Network Load Balancer (NLB), Elastic Load Balancing (ELB), Amazon CloudWatch, EC2 Launch Templates, Target Groups, Security Groups, Amazon VPC, EC2 User Data, Elastic IP Addresses.

**Project Summary:**

Deployed and tested scalable, highly available application infrastructure using Amazon EC2 Auto Scaling and Elastic Load Balancing.

Configured automatic EC2 instance replacement, distributed HTTP traffic across multiple Availability Zones, implemented dynamic scaling policies, and deployed a Network Load Balancer supporting TCP application traffic.

**Hands-On Activities:**

- Created an EC2 launch template with an Apache web server initialization script.
- Deployed an Auto Scaling Group with a desired capacity of two EC2 instances.
- Configured instance distribution across multiple Availability Zones.
- Tested automatic EC2 instance replacement.
- Created an Application Load Balancer and HTTP target group.
- Configured health checks and automatic target registration.
- Integrated the Application Load Balancer with the Auto Scaling Group.
- Verified HTTP traffic distribution across healthy EC2 instances.
- Increased the Auto Scaling Group maximum capacity to four instances.
- Configured a target tracking scaling policy using ALB request count per target.
- Generated application traffic to test dynamic scaling.
- Monitored CloudWatch alarms and Auto Scaling activity.
- Verified automatic scale-out and registration of additional EC2 instances.
- Created an internet-facing Network Load Balancer.
- Configured Elastic IP addresses for static public IP connectivity.
- Created a TCP listener using custom port 8181.
- Configured an EC2 launch template and Auto Scaling Group for the NLB exercise.
- Tested application connectivity from a separate VPC using `curl`.
- Completed AWS resource cleanup after the hands-on exercises.

**Additional Concepts Studied:**

- Vertical scaling versus horizontal scaling.
- Stateful versus stateless applications.
- High availability and fault tolerance.
- Synchronous and asynchronous replication.
- Application Load Balancer versus Network Load Balancer.
- Cross-zone load balancing.
- Target groups, listeners, and health checks.
- Target tracking, simple, step, and scheduled scaling.
- Instance warm-up periods and scaling cooldowns.
- Session state and session stickiness.
- Application durability versus availability.
- Multi-Availability Zone architecture.
- Cross-region disaster recovery considerations.

[View Project 03 — AWS Elastic Load Balancing and Auto Scaling](projects/03-elb-auto-scaling/README.md)

---

### Project 04 – Amazon VPC Networking and Security

**Status:** Completed – December 1, 2026

**AWS Services and Technologies:** Amazon VPC, Amazon EC2, Amazon S3, Amazon CloudWatch Logs, AWS IAM, Security Groups, Network ACLs, VPC Gateway Endpoints, VPC Flow Logs.

**Project Summary:**

Designed and implemented AWS virtual networking infrastructure, configured network security controls, established private connectivity to Amazon S3, and implemented network traffic monitoring.

**Hands-On Implementations:**

- Created and configured a custom Amazon VPC.
- Configured and tested Security Groups and Network ACLs.
- Implemented an Amazon S3 Gateway Endpoint.
- Configured VPC Flow Logs with Amazon CloudWatch Logs.

**Skills Demonstrated:**

- AWS Virtual Networking
- VPC and Subnet Configuration
- CIDR Addressing and Network Routing
- Network Security and Access Controls
- Private AWS Service Connectivity
- Network Monitoring and Troubleshooting

[View Project 04 - Amazon VPC Networking and Security](projects/04-vpc-networking-security/README.md)

---

### Project 05 – Amazon S3 Storage and Security

**Status:** Completed – December 4, 2026

This project demonstrates Amazon S3 object storage management, encryption enforcement, event-driven notifications, temporary object access, and serverless static website hosting.

**Key Implementations:**

- Amazon S3 Bucket and Object Management
- Encryption Enforcement with AWS KMS
- S3 Event Notifications with Amazon SNS
- S3 Presigned URLs
- Amazon S3 Static Website Hosting

**AWS Services:** Amazon S3, AWS KMS, Amazon SNS, AWS IAM, AWS CLI

[View Project 05 – Amazon S3 Storage and Security](./projects/05-s3-storage-security/README.md)

---

### Project 06 – Amazon CloudFront Content Delivery and Caching

**Status:** Completed  
**Completion Date:** December 6, 2026

Implemented a multi-origin content delivery architecture using Amazon CloudFront and Amazon S3, focusing on path-based routing, caching configuration, and secure origin access.

**Key Implementations:**

- Amazon CloudFront distribution configuration.
- Integration of multiple Amazon S3 origins.
- Amazon S3 static website hosting.
- CloudFront cache behaviors and path-based routing.
- Origin Access Control (OAC) configuration.
- Amazon S3 bucket policy management.
- CloudFront caching policy configuration.
- Content delivery validation and AWS resource cleanup.

**AWS Services and Features:** Amazon CloudFront, Amazon S3, Origin Access Control (OAC), S3 Bucket Policies.

[View Project 06 - Amazon CloudFront Content Delivery and Caching](projects/06-cloudfront-content-delivery/README.md)

---

### Project 07 — AWS Block and File Storage

**Status:** Completed  
**Completion Date:** December 9, 2026

Implemented AWS block and file storage solutions using Amazon EBS, custom Amazon Machine Images (AMIs), and Amazon EFS. Demonstrated persistent storage, snapshot-based recovery, repeatable EC2 deployments, and secure shared file storage across multiple Availability Zones.

**Key Implementations:**

- Amazon EBS volume provisioning and persistent Linux mounting.
- EBS snapshot creation and cross-AZ volume restoration.
- Custom AMI creation and repeatable EC2 deployment.
- Amazon EFS shared file storage across Availability Zones.
- NFS connectivity and security group configuration.
- EFS encryption-in-transit controls.
- Storage validation and AWS resource cleanup.

**AWS Services:** Amazon EC2, Amazon EBS, Amazon EFS, Amazon VPC, AWS IAM, and Security Groups.

[View Project 07 — AWS Block and File Storage](projects/07-block-file-storage/README.md)

---

### Project 08 — AWS Container Deployment with ECS and Fargate

**Status:** Completed — December 10, 2026

**Overview:**

Deployed and managed a containerized Nginx web application using Amazon ECS and AWS Fargate, demonstrating serverless container compute, container orchestration, task-level networking, application connectivity, and service management without provisioning underlying EC2 instances.

**Key Implementations:**

- Created an Amazon ECS cluster using AWS Fargate.
- Configured an ECS task definition with container CPU and memory requirements.
- Successfully deployed a standalone Nginx container.
- Validated application connectivity through a public IP address.
- Configured an ECS service with a desired task count of two.
- Configured centralized container logging using Amazon CloudWatch Logs.
- Completed AWS resource cleanup following implementation.

**AWS Services and Technologies:**

Amazon ECS, AWS Fargate, Amazon VPC, Elastic Network Interfaces, Security Groups, AWS IAM, Amazon CloudWatch Logs, Docker, and Nginx.

**Project Documentation:**

[View Project 08 — AWS Container Deployment with ECS and Fargate](./projects/08-ecs-fargate-container-deployment/README.md)

---

### Project 09 — AWS Serverless Applications and Event-Driven Architecture

**Status:** Completed — December 16, 2026

**Overview:**

Implemented serverless infrastructure automation, workflow orchestration, and application integration using AWS Lambda, AWS Step Functions, Amazon API Gateway, and Amazon S3.

Successfully completed AWS hands-on exercises involving EC2 vertical scaling, workflow orchestration, and serverless application integration.

Extended the original learning objectives through independently developed Python implementations, an IT service request processing workflow, a redesigned calculator frontend, and automated unit testing.

**Key Implementations:**

- Successfully resized an EC2 instance from t3.micro to t3.small using AWS Lambda and Boto3.
- Configured and successfully executed an AWS Step Functions Standard workflow.
- Demonstrated conditional branching, wait states, and parallel execution.
- Deployed and validated a serverless calculator using Amazon S3, Amazon API Gateway, and AWS Lambda.
- Developed an independent EC2 resizing automation function with configurable parameters, state preservation, logging, and exception handling.
- Developed an IT service request processing workflow using Amazon States Language (ASL) and JSONata.
- Developed an independent calculator backend with input validation, structured JSON responses, and error handling.
- Designed a responsive calculator frontend using HTML, CSS, and JavaScript.
- Implemented automated unit testing using Python unittest and unittest.mock.
- Documented architecture diagrams, implementation files, testing results, and security considerations.

**Testing and Validation:**

- EC2 resizing unit tests: 12/12 passed.
- Calculator backend unit tests: 18/18 passed.
- Combined automated unit tests: 30/30 passed.
- Local frontend validation: 4/4 passed.
- Independent Step Functions JSON syntax validation: Passed.

The original hands-on exercises were successfully performed in AWS. The independent implementations were developed with AI-assisted development support and validated locally without additional AWS deployments.

**AWS Services and Technologies:**

AWS Lambda, AWS Step Functions, Amazon API Gateway, Amazon S3, Amazon EC2, AWS IAM, Amazon CloudWatch, Python, Boto3, Amazon States Language (ASL), JSONata, HTML, CSS, JavaScript, JSON, unittest, and unittest.mock.

**Project Documentation:**

[View Project 09 — AWS Serverless Applications and Event-Driven Architecture](projects/09-serverless-event-driven-architecture/README.md)

---

### Project 10 — AWS Database and Analytics Architecture

**Status:** Completed — December 26, 2026

**Overview:**

Implemented managed relational and serverless NoSQL database architectures using Amazon RDS and Amazon DynamoDB.

Demonstrated database provisioning, read scalability, encryption, backup and recovery, data retrieval operations, and cross-Region database replication configuration.

**Key Implementations:**

- Deployed Amazon RDS MySQL databases.
- Configured a same-Region read replica across separate Availability Zones.
- Configured database storage, encryption, automated backups, and monitoring.
- Created and copied encrypted Amazon RDS snapshots.
- Successfully restored an RDS database from an encrypted snapshot.
- Deployed an Amazon DynamoDB table with a composite primary key.
- Imported JSON data using AWS CloudShell and AWS CLI.
- Successfully performed batch write, scan, and query operations.
- Configured DynamoDB Global Tables across two AWS Regions.
- Documented architecture diagrams, deployment configurations, security considerations, and validation results.
- Removed all AWS resources following completion of the hands-on exercises.

**AWS Services and Technologies:**

Amazon RDS, MySQL, Amazon DynamoDB, DynamoDB Global Tables, DynamoDB Streams, Amazon EBS, AWS KMS, Amazon VPC, Amazon CloudWatch, AWS IAM, AWS CloudShell, AWS CLI, JSON, and Mermaid.

**Project Documentation:**

[View Project 10 — AWS Database and Analytics Architecture](projects/10-database-analytics-architecture/README.md)

---

### Project 11 — AWS Deployment, Infrastructure as Code, and Management

**Status:** Completed — December 31, 2026

**Overview:**

Implemented AWS infrastructure provisioning, modular infrastructure deployment, managed application deployment, configuration compliance monitoring, and automated security remediation.

Demonstrated Infrastructure as Code, controlled infrastructure changes, application environment management, and cloud infrastructure lifecycle automation.

**Key Implementations:**

- Created and updated AWS CloudFormation stacks using YAML templates.
- Provisioned Amazon EC2 instances, security groups, EBS volumes, and S3 buckets through Infrastructure as Code.
- Reviewed and executed CloudFormation change sets.
- Deployed nested CloudFormation stacks using AWS CLI and AWS CloudShell.
- Provisioned and validated VPCs, subnets, and route tables.
- Deployed and troubleshot a Node.js application using AWS Elastic Beanstalk.
- Configured AWS IAM roles and automation permissions.
- Implemented AWS Config compliance rules and automated remediation using AWS Systems Manager.
- Verified automated removal of noncompliant security group ingress rules.
- Explored AWS Secrets Manager, SSM Parameter Store, and AWS Resource Access Manager.
- Documented four architecture diagrams and 29 sanitized implementation screenshots.
- Removed all temporary AWS resources following completion of the hands-on exercises.

**AWS Services and Technologies:**

AWS CloudFormation, Amazon EC2, Amazon EBS, Amazon S3, Amazon VPC, AWS Elastic Beanstalk, AWS IAM, AWS Config, AWS Systems Manager, SSM Parameter Store, AWS Secrets Manager, AWS Resource Access Manager, AWS CloudShell, AWS CLI, YAML, JSON, Node.js, and Mermaid.

**Project Documentation:**

[View Project 11 — AWS Deployment, Infrastructure as Code, and Management](projects/11-deployment-management-architecture/README.md)

---

### Project 12 — AWS Monitoring, Logging, and Auditing Architecture

**Status:** Completed — January 2, 2027

**Overview:**

Implemented centralized AWS API activity auditing using a multi-Region AWS CloudTrail trail and Amazon S3 for persistent audit log storage.

Demonstrated active trail logging, hierarchical log organization, and successful delivery of compressed audit logs.

**Key Implementations:**

- Created and configured a multi-Region AWS CloudTrail trail.
- Configured an Amazon S3 destination for audit log delivery.
- Verified active CloudTrail logging status.
- Verified account-specific, regional, and date-based log organization.
- Verified the presence of CloudTrail log and digest directories.
- Confirmed successful delivery of compressed JSON audit log files.
- Documented the architecture using a Mermaid diagram.
- Captured and sanitized six implementation screenshots.
- Deleted temporary AWS resources after successful validation.

**AWS Services and Technologies:**

AWS CloudTrail, Amazon S3, AWS IAM, JSON, GZIP, Mermaid

**Project Documentation:**

[View Project 12 — AWS Monitoring, Logging, and Auditing Architecture](projects/12-monitoring-logging-auditing/README.md)

---

## Technologies and Tools

### AWS Compute and Containers

- Amazon Elastic Compute Cloud (EC2)
- EC2 Auto Scaling
- EC2 Launch Templates
- Amazon Machine Images (AMIs)
- Amazon Elastic Container Service (ECS)
- AWS Fargate
- AWS Lambda

### AWS Networking and Content Delivery

- Amazon Virtual Private Cloud (VPC)
- Elastic Load Balancing (ELB)
- Application Load Balancer (ALB)
- Network Load Balancer (NLB)
- Elastic Load Balancing Target Groups
- NAT Gateways
- Elastic Network Interfaces (ENIs)
- Elastic IP Addresses
- VPC Gateway Endpoints
- VPC Flow Logs
- Amazon CloudFront
- Origin Access Control (OAC)

### AWS Storage

- Amazon Simple Storage Service (S3)
- Amazon Elastic Block Store (EBS)
- Amazon Elastic File System (EFS)
- EBS Snapshots
- S3 Presigned URLs
- S3 Static Website Hosting
- Network File System (NFS)

### AWS Security and Identity Management

- AWS Identity and Access Management (IAM)
- AWS Organizations
- Service Control Policies (SCPs)
- AWS Security Token Service (STS)
- AWS Key Management Service (KMS)
- IAM Policy Simulator
- IAM Roles and Permissions Policies
- Security Groups
- Network Access Control Lists (NACLs)
- S3 Bucket Policies
- Least-Privilege Security
- Encryption at Rest and in Transit
- EC2 Instance Metadata Service (IMDSv1 and IMDSv2)

### AWS Serverless and Application Integration

- AWS Lambda
- AWS Step Functions
- Amazon API Gateway
- Amazon Simple Notification Service (SNS)
- Amazon States Language (ASL)
- JSONata
- HTTP API Integration
- Event-Driven Architecture
- Serverless Workflow Orchestration
- Conditional Branching and Parallel Execution
- Cross-Origin Resource Sharing (CORS)

### AWS Monitoring and Operations

- Amazon CloudWatch
- Amazon CloudWatch Logs
- CloudWatch Alarms and Metrics
- EC2 Status Checks
- VPC Traffic Monitoring
- Container Logging
- Step Functions Execution Monitoring
- AWS Resource Lifecycle Management
- Cloud Infrastructure Troubleshooting
- AWS Cost Optimization

### Cloud Architecture and Infrastructure

- EC2 Instance Deployment and Management
- Vertical and Horizontal Scaling
- High Availability and Fault Tolerance
- Multi-Availability Zone Deployments
- Public and Private Subnet Configuration
- CIDR Addressing and Network Routing
- Bastion Host Configuration
- Public, Private, and Elastic IP Addressing
- Private AWS Service Connectivity
- Cross-VPC Connectivity Testing
- Load Balancer Configuration
- HTTP and TCP Listener Configuration
- Target Groups and Health Checks
- Dynamic Scaling Policies
- Automatic EC2 Instance Replacement
- Application Load Testing
- Persistent Block Storage
- Snapshot-Based Recovery
- Shared File Storage
- Content Delivery and Caching
- Container Deployment and Orchestration
- Infrastructure Automation
- Serverless Application Architecture
- Frontend and Backend Integration

### Programming and Scripting

- Python
- Boto3 (AWS SDK for Python)
- Bash Scripting
- HTML
- CSS
- JavaScript
- JSON
- Amazon States Language (ASL)
- JSONata

### Development and Administration Tools

- AWS Management Console
- AWS Command Line Interface (CLI)
- AWS CloudShell
- Visual Studio Code
- Git and GitHub
- Windows PowerShell
- Linux Command Line
- SSH
- Remote Desktop Protocol (RDP)
- Docker
- Nginx
- Apache HTTP Server
- curl
- Mermaid Architecture Diagrams

## Learning Objectives

- Design secure, scalable, and highly available AWS architectures.
- Apply cloud security and least-privilege principles.
- Deploy and manage AWS compute and networking resources.
- Develop practical experience with AWS services.
- Implement infrastructure automation and monitoring.
- Improve cloud infrastructure troubleshooting skills.
- Build hands-on AWS projects demonstrating real-world technical capabilities.
- Document cloud projects using Git and GitHub.

## Security Notice

All projects are developed in a controlled learning environment for educational and professional development purposes.

No AWS credentials, passwords, access keys, private keys, or other sensitive information are intentionally published in this repository.

Screenshots and source files are reviewed and sanitized before publication. Account-specific identifiers and deployment endpoints are redacted or replaced with placeholders where appropriate.

Temporary AWS resources are removed after hands-on exercises where cleanup is confirmed to minimize unnecessary costs.

Resource cleanup details, implementation limitations, and security considerations are documented within the individual project README files where applicable.

These projects demonstrate hands-on cloud architecture experience and are not intended to represent production-ready deployments.