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

## Technologies and Tools

### AWS Services

- Amazon Elastic Compute Cloud (EC2)
- Amazon Virtual Private Cloud (VPC)
- AWS Identity and Access Management (IAM)
- AWS Organizations and Service Control Policies (SCPs)
- AWS Security Token Service (STS)
- Amazon CloudWatch
- AWS CloudShell
- Amazon EC2 NAT Gateways
- Amazon EC2 Elastic Network Interfaces (ENIs)
- Amazon EC2 Elastic IP Addresses
- Amazon EC2 Auto Scaling
- Elastic Load Balancing (ELB)
- Application Load Balancer (ALB)
- Network Load Balancer (NLB)
- EC2 Launch Templates
- Elastic Load Balancing Target Groups

### Cloud Infrastructure and Security

- EC2 Instance Deployment and Management
- EC2 Security Groups
- IAM Roles and Permissions Policies
- EC2 User Data and Instance Metadata
- IMDSv1 and IMDSv2
- Public, Private, and Elastic IP Addressing
- VPC Subnets and Route Tables
- Bastion Host Configuration
- NAT Gateway Configuration
- SSH and RDP Connectivity
- Cloud Monitoring and Troubleshooting
- Least-Privilege Security
- EC2 Pricing and Cost Optimization
- AWS Resource Lifecycle Management
- EC2 Auto Scaling Group Configuration
- Multi-Availability Zone Deployments
- Application Load Balancer Configuration
- Network Load Balancer Configuration
- Target Groups and Health Checks
- Dynamic Scaling Policies
- CloudWatch Alarms and Metrics
- HTTP and TCP Listener Configuration
- Elastic IP Address Management
- Application Load Testing
- Cross-VPC Connectivity Testing
- Automatic EC2 Instance Replacement
- High Availability and Fault Tolerance

### Development and Administration Tools

- AWS Command Line Interface (CLI)
- Visual Studio Code
- Git and GitHub
- Windows PowerShell
- Linux Command Line
- SSH and Remote Desktop Protocol (RDP)
- JSON
- Bash Scripting
- curl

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

All projects are developed in a learning environment.

No AWS credentials, passwords, access keys, private keys, account identifiers, or other sensitive information are intentionally published in this repository.

Temporary AWS resources are deleted after lab completion to reduce unnecessary costs.