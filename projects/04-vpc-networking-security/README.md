# Project 04 – Amazon VPC Networking and Security

## Project Overview

This project demonstrates hands-on experience with Amazon Virtual Private Cloud (VPC), network infrastructure, network security, private service connectivity, and network traffic monitoring.

The project focuses on building and securing AWS virtual networks, controlling network traffic, establishing private access to AWS services, and analyzing network activity using VPC Flow Logs.

**Status:** Completed – December 1, 2026

## Project Objectives

- Create and configure a custom Amazon VPC.
- Configure subnets and network routing.
- Implement network security using Security Groups and Network ACLs.
- Establish private connectivity to Amazon S3 using a VPC Gateway Endpoint.
- Configure VPC Flow Logs for network monitoring and troubleshooting.
- Apply AWS networking and security best practices.

## Environment

- **Cloud Provider:** Amazon Web Services (AWS)
- **AWS Region:** US East (Ohio) – us-east-2
- **AWS Account:** AWS Free Plan
- **Operating System:** Windows
- **Development Environment:** Visual Studio Code
- **Management Interface:** AWS Management Console
- **Version Control:** Git and GitHub

## AWS Services and Technologies

- Amazon Virtual Private Cloud (VPC)
- Amazon EC2
- Amazon S3
- Amazon CloudWatch Logs
- AWS Identity and Access Management (IAM)
- Internet Gateway
- VPC Route Tables
- Security Groups
- Network Access Control Lists (NACLs)
- VPC Gateway Endpoints
- VPC Flow Logs
- AWS Managed Prefix Lists
- CIDR Addressing

## Hands-On Implementation

### 1. Create a Custom VPC

Created and configured a custom Amazon VPC to establish an isolated AWS network environment.

**Implementation:**

- Created a custom VPC.
- Configured IPv4 CIDR addressing.
- Configured subnets and network routing.
- Established the foundational network infrastructure for AWS resources.

**Outcome:**

Successfully created a custom AWS virtual network and gained practical experience with VPC configuration, subnet addressing, and network routing.

### 2. Configure Security Groups and Network ACLs

Implemented network security controls using Security Groups and Network ACLs.

**Implementation:**

- Configured Security Group rules.
- Configured Network ACL rules.
- Tested network connectivity using different security configurations.
- Examined the differences between stateful and stateless traffic filtering.

**Outcome:**

Successfully implemented and tested network security controls at the network-interface and subnet levels.

### 3. Create an S3 Gateway Endpoint

Configured a VPC Gateway Endpoint to establish private connectivity between VPC resources and Amazon S3.

**Implementation:**

- Created an Amazon S3 Gateway Endpoint.
- Associated the endpoint with a VPC route table.
- Examined AWS-managed prefix list routing.
- Configured IAM permissions for EC2 access to Amazon S3.
- Tested S3 connectivity through the endpoint.
- Evaluated access restrictions using an endpoint policy.

**Outcome:**

Successfully established and tested private connectivity to Amazon S3 without requiring traffic to traverse the public internet.

### 4. Configure VPC Flow Logs

Configured VPC Flow Logs to capture and analyze network traffic metadata.

**Implementation:**

- Created a VPC Flow Log.
- Configured Amazon CloudWatch Logs as the log destination.
- Generated network traffic using an EC2 instance.
- Reviewed captured network traffic records.
- Examined accepted and rejected traffic information.

**Outcome:**

Successfully implemented network traffic monitoring and gained practical experience analyzing VPC Flow Logs for network visibility and troubleshooting.

## Security and Networking Best Practices

- Use appropriately sized, non-overlapping CIDR blocks.
- Separate network resources using subnets.
- Apply least-privilege network access rules.
- Use Security Groups for stateful network-interface-level protection.
- Use Network ACLs for stateless subnet-level traffic filtering.
- Use VPC endpoints to reduce unnecessary public internet exposure.
- Apply least-privilege IAM and endpoint policies.
- Enable network traffic logging to support monitoring and troubleshooting.
- Remove unnecessary cloud resources to minimize costs.

## Skills Demonstrated

- AWS Virtual Networking
- VPC Configuration
- IPv4 Addressing and CIDR
- Subnet Configuration
- Network Routing
- Network Security
- Security Group Configuration
- Network ACL Configuration
- Private AWS Service Connectivity
- VPC Endpoint Policies
- IAM Permissions
- Network Traffic Monitoring
- CloudWatch Logs
- Network Troubleshooting
- Cloud Infrastructure Management

## Project Outcome

Successfully completed four hands-on AWS networking and security implementations covering custom VPC configuration, network access controls, private Amazon S3 connectivity, and network traffic monitoring.

This project strengthened my practical understanding of AWS network architecture, infrastructure security, private service connectivity, and operational monitoring.

## Certification Alignment

AWS Certified Solutions Architect – Associate (SAA-C03)

- Design Secure Architectures
- Design Resilient Architectures
- Design High-Performing Architectures
- Design Cost-Optimized Architectures

## References

- [Amazon VPC Documentation](https://docs.aws.amazon.com/vpc/)
- [Amazon VPC Security](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-security.html)
- [Gateway VPC Endpoints](https://docs.aws.amazon.com/vpc/latest/privatelink/gateway-endpoints.html)
- [VPC Flow Logs](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)

## Author

Isaac Mendez

AWS Cloud Architecture Portfolio