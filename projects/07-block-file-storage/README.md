
# Project 07 — AWS Block and File Storage

## Project Overview

This project demonstrates the implementation and management of block and file storage solutions within Amazon Web Services (AWS).

The project focuses on Amazon Elastic Block Store (EBS), Amazon Machine Images (AMIs), and Amazon Elastic File System (EFS), including persistent storage, snapshot-based recovery, repeatable EC2 deployments, and shared file storage across multiple Availability Zones.

Through hands-on implementation, this project demonstrates practical cloud architecture, Linux storage administration, data protection, storage security, and resource lifecycle management.

**Project Status:** Completed  
**Completion Date:** December 9, 2026  
**AWS Region:** US East (Ohio) — us-east-2

---

## Project Objectives

- Provision and attach Amazon EBS volumes to EC2 instances.
- Format and mount block storage on Linux.
- Configure persistent file system mounting.
- Create EBS snapshots for backup and recovery.
- Restore EBS volumes across Availability Zones.
- Create custom Amazon Machine Images.
- Deploy EC2 instances using preconfigured AMIs.
- Implement shared Amazon EFS storage.
- Configure network access for NFS traffic.
- Implement encryption-in-transit controls.
- Validate storage functionality and data accessibility.
- Perform responsible AWS resource cleanup.

---

## Lab Environment

| Component | Configuration |
|---|---|
| Cloud Provider | Amazon Web Services |
| AWS Account | AWS Free Plan |
| AWS Region | us-east-2 (Ohio) |
| Operating System | Amazon Linux |
| Management Interface | AWS Management Console |
| Command-Line Tools | AWS CLI and Linux shell |
| Local Environment | Windows |
| Documentation | Visual Studio Code |
| Version Control | Git and GitHub |

---

## AWS Services and Technologies

| Service or Technology | Purpose |
|---|---|
| Amazon EC2 | Compute instances for storage implementation and validation |
| Amazon EBS | Persistent block storage |
| EBS Snapshots | Point-in-time volume backup and recovery |
| Amazon Machine Images | Repeatable EC2 instance deployment |
| Amazon EFS | Managed shared file storage |
| Amazon VPC | Network infrastructure |
| Security Groups | Network access control |
| AWS IAM | Resource access and authorization |
| NFS | Network file system access |
| TLS | Encryption in transit |
| Linux ext4 | Block storage file system |
| Linux fstab | Persistent file system mounting |

---

## Solution Architecture

The project consists of three practical storage implementations:

1. Persistent block storage and cross-AZ snapshot recovery.
2. Custom AMI creation and repeatable EC2 deployment.
3. Shared file storage across multiple Availability Zones.

The following architecture diagrams and command examples represent the implemented workflows. Resource identifiers, Availability Zone labels, and example paths are illustrative rather than exact deployment records.

```mermaid
flowchart TD
    A[AWS Cloud - us-east-2]

    A --> B[Amazon EBS]
    A --> C[Amazon Machine Images]
    A --> D[Amazon EFS]

    B --> E[Persistent Block Storage]
    B --> F[Snapshot Backup and Recovery]

    C --> G[Preconfigured EC2 Image]
    C --> H[Repeatable EC2 Deployment]

    D --> I[Shared File Storage]
    D --> J[Multi-AZ File Access]
    D --> K[Encryption in Transit]
```

---

## Hands-On Implementation 1 — Amazon EBS Volume Provisioning

### Objective

Implement persistent block storage for an Amazon EC2 instance and demonstrate snapshot-based data recovery across Availability Zones.

### Implementation

- Launched EC2 instances in separate Availability Zones.
- Created a general-purpose SSD EBS volume.
- Attached the EBS volume to the source EC2 instance.
- Identified the attached block storage device.
- Formatted the new volume using the ext4 file system.
- Created a Linux mount point.
- Mounted the EBS volume.
- Configured persistent mounting using `/etc/fstab`.
- Created test data on the mounted volume.
- Created an EBS snapshot.
- Restored a new EBS volume from the snapshot in another Availability Zone.
- Attached and mounted the restored volume on the destination EC2 instance.
- Verified that the original test data remained accessible.

### EBS Architecture

```mermaid
flowchart LR
    subgraph AZ1[Availability Zone A]
        A[Source EC2 Instance]
        B[EBS Volume]
        A --- B
    end

    subgraph Regional[Regional AWS Resources]
        C[EBS Snapshot]
    end

    subgraph AZ2[Availability Zone B]
        D[Restored EBS Volume]
        E[Destination EC2 Instance]
        D --- E
    end

    B -->|Create Snapshot| C
    C -->|Restore Volume| D
```

### Representative Linux Commands

Identify available block storage devices:

```bash
lsblk
```

Inspect the file system associated with a device:

```bash
sudo file -s /dev/DEVICE
```

Format a new, empty volume:

```bash
sudo mkfs -t ext4 /dev/DEVICE
```

Create a mount point:

```bash
sudo mkdir -p /data
```

Mount the volume:

```bash
sudo mount /dev/DEVICE /data
```

Verify mounted storage:

```bash
df -h
```

Identify the file system UUID:

```bash
sudo blkid
```

Example persistent mount configuration in `/etc/fstab`:

```text
UUID=<filesystem-uuid> /data ext4 defaults,nofail 0 2
```

Validate the mount configuration:

```bash
sudo mount -a
```

Create and verify test data:

```bash
echo "AWS EBS storage test" | sudo tee /data/test.txt
cat /data/test.txt
```

**Important:** Device names must be verified before formatting. A restored volume containing existing data must not be formatted again.

### Implementation Results

- Successfully provisioned persistent block storage.
- Successfully mounted and configured Linux file storage.
- Created a point-in-time EBS snapshot.
- Restored storage in another Availability Zone.
- Verified data persistence following snapshot restoration.

### Technical Concepts Demonstrated

- Availability Zone-specific block storage.
- Persistent EC2 storage.
- Linux file system administration.
- UUID-based persistent mounting.
- Incremental snapshots.
- Cross-AZ storage recovery.
- Data backup and restoration.

---

## Hands-On Implementation 2 — EBS Snapshots and Custom AMIs

### Objective

Create a reusable Amazon Machine Image from a configured EC2 instance and demonstrate repeatable application deployment.

### Implementation

- Launched an Amazon EC2 instance.
- Used EC2 user data to install and configure a web server.
- Configured security group rules to permit HTTP traffic.
- Verified web server functionality through a web browser.
- Created a custom AMI from the configured EC2 instance.
- Generated the associated EBS snapshot.
- Verified that the AMI became available.
- Launched another EC2 instance using the custom AMI.
- Demonstrated deployment in another Availability Zone.
- Verified that the web server configuration was preserved.

### Custom AMI Architecture

```mermaid
flowchart TD
    subgraph AZ1[Availability Zone A]
        A[Source EC2 Instance]
        B[Configured Web Server]
        C[Root EBS Volume]

        A --> B
        A --- C
    end

    subgraph Regional[Regional AWS Resources]
        D[Custom AMI]
        E[EBS Snapshot]

        D --- E
    end

    subgraph AZ2[Availability Zone B]
        F[New EC2 Instance]
        G[Preconfigured Web Server]
        H[New Root EBS Volume]

        F --> G
        F --- H
    end

    A -->|Create Image| D
    C -->|Snapshot| E
    D -->|Launch Instance| F
    E -->|Restore Storage| H
```

### AMI Deployment Workflow

```mermaid
flowchart LR
    A[Launch EC2] --> B[Configure Application]
    B --> C[Validate Application]
    C --> D[Create Custom AMI]
    D --> E[Launch New EC2 Instance]
    E --> F[Validate Application]
```

### Implementation Results

- Successfully configured an EC2-hosted web server.
- Successfully created a custom Amazon Machine Image.
- Generated an associated EBS snapshot.
- Deployed another EC2 instance from the custom AMI.
- Verified that the application configuration was preserved.

### Technical Concepts Demonstrated

- EC2 instance initialization.
- User data automation.
- Security group configuration.
- Custom machine image creation.
- EBS-backed AMIs.
- Repeatable application deployment.
- Cross-AZ instance deployment.
- Standardized server configurations.

### Production Architecture Considerations

Custom AMIs can be incorporated into EC2 launch templates and Auto Scaling groups to reduce instance initialization time.

EC2 Image Builder can also automate the creation, testing, and maintenance of standardized machine images.

These are production architecture extensions and were not additional implementations in this exercise.

---

## Hands-On Implementation 3 — Amazon EFS Shared File Storage

### Objective

Implement a managed shared file system that can be accessed by multiple Linux EC2 instances across Availability Zones.

### Implementation

- Launched Linux EC2 instances in separate Availability Zones.
- Configured security groups for SSH and NFS connectivity.
- Created an Amazon EFS file system.
- Configured EFS mount targets.
- Configured network access between EC2 instances and EFS.
- Installed the required Linux file system client utilities.
- Created local mount points.
- Mounted the EFS file system on both EC2 instances.
- Created test files from one EC2 instance.
- Verified file accessibility from the other EC2 instance.
- Configured an EFS file system policy to enforce encrypted connections.
- Used Amazon EFS utilities to support TLS-encrypted mounting.

### Amazon EFS Architecture

```mermaid
flowchart TD
    subgraph VPC[Amazon VPC]
        subgraph AZ1[Availability Zone A]
            A[Linux EC2 Instance 1]
            B[EFS Mount Target A]
            A -->|NFS over TLS| B
        end

        subgraph AZ2[Availability Zone B]
            C[Linux EC2 Instance 2]
            D[EFS Mount Target B]
            C -->|NFS over TLS| D
        end

        E[Amazon EFS Regional File System]

        B --- E
        D --- E
    end

    F[EFS File System Policy]
    F -.->|Enforce Secure Transport| E
```

### Security Group Configuration

The storage architecture uses security groups to control communication between EC2 instances and EFS mount targets.

| Protocol | Port | Purpose |
|---|---|---|
| SSH | TCP 22 | Linux instance administration |
| NFS | TCP 2049 | EFS file system connectivity |

For production deployments, NFS access should be restricted to authorized EC2 security groups rather than unrestricted network sources.

### Representative Linux Commands

Install NFS client utilities on Amazon Linux 2023:

```bash
sudo dnf install -y nfs-utils
```

Create a mount point:

```bash
sudo mkdir -p /mnt/efs
```

Example TLS-encrypted mount using Amazon EFS utilities:

```bash
sudo mount -t efs -o tls fs-EXAMPLE:/ /mnt/efs
```

The TLS mount command requires the Amazon EFS mount helper provided by the `amazon-efs-utils` package.

Verify mounted file systems:

```bash
df -h
```

Create a test file from the first EC2 instance:

```bash
echo "AWS EFS shared storage test" | sudo tee /mnt/efs/test.txt
```

Verify the file from the second EC2 instance:

```bash
cat /mnt/efs/test.txt
```

List shared file system contents:

```bash
ls -l /mnt/efs
```

### Shared Storage Validation

```mermaid
sequenceDiagram
    participant EC2A as EC2 Instance 1
    participant EFS as Amazon EFS
    participant EC2B as EC2 Instance 2

    EC2A->>EFS: Mount shared file system
    EC2B->>EFS: Mount shared file system
    EC2A->>EFS: Create test.txt
    EC2B->>EFS: Read test.txt
    EFS-->>EC2B: Return shared file contents
```

### Encryption in Transit

Amazon EFS supports TLS encryption for data transmitted between clients and the file system.

An EFS file system policy can enforce secure transport using the `aws:SecureTransport` condition.

This helps prevent clients from accessing the file system through unencrypted connections.

Encryption in transit protects network communications, while encryption at rest protects stored data.

### Implementation Results

- Successfully provisioned an Amazon EFS file system.
- Configured mount targets across Availability Zones.
- Established shared file system access from multiple EC2 instances.
- Verified shared data accessibility.
- Implemented encryption-in-transit controls.
- Demonstrated centralized file storage for distributed Linux workloads.

### Technical Concepts Demonstrated

- Managed network file systems.
- Multi-AZ shared storage.
- NFS connectivity.
- Security group access control.
- Linux file system mounting.
- EFS file system policies.
- TLS encryption.
- Shared data validation.

---

## Storage Architecture Comparison

The following table summarizes the storage technologies demonstrated during this project.

| Characteristic | Amazon EBS | Amazon EFS |
|---|---|---|
| Storage Type | Block | File |
| Primary Use Case | EC2 persistent storage | Shared Linux storage |
| Access Method | Attached block device | NFS |
| Availability Scope | Single Availability Zone | Regional or One Zone |
| Shared Access | Limited supported Multi-Attach configurations | Multiple clients |
| Capacity Management | Provisioned capacity | Elastic capacity |
| Backup and Recovery | EBS snapshots | AWS Backup |
| Encryption at Rest | AWS KMS | AWS KMS |
| Typical Workloads | Operating systems and databases | Shared application files |

---

## Security Best Practices

The project reinforces the following AWS storage security practices:

- Apply least-privilege access to AWS resources.
- Restrict security group rules to required protocols and authorized sources.
- Avoid unrestricted SSH and NFS access.
- Use encryption at rest for sensitive storage.
- Enforce encryption in transit where supported.
- Protect EBS snapshots from unauthorized sharing.
- Use appropriate file system permissions.
- Validate storage access before deploying production workloads.
- Avoid including AWS credentials or sensitive resource identifiers in public repositories.

---

## Production Architecture Considerations

The following recommendations extend the demonstrated implementations into production environments.

### Reliability

- Use Regional EFS for workloads requiring resilience across Availability Zones.
- Maintain independent backup and recovery points.
- Test snapshot restoration procedures regularly.
- Establish recovery time and recovery point objectives.

### Performance Efficiency

- Select EBS volume types based on workload requirements.
- Configure IOPS and throughput independently where supported.
- Monitor EC2 storage bandwidth limitations.
- Select appropriate EFS throughput configurations.

### Cost Optimization

- Remove unused EBS volumes.
- Delete unnecessary snapshots and AMIs.
- Select storage capacity based on application requirements.
- Evaluate EFS lifecycle management for infrequently accessed files.
- Monitor AWS resource usage and associated costs.

### Operational Excellence

- Automate EBS snapshot creation using Amazon Data Lifecycle Manager.
- Standardize EC2 deployments using custom AMIs.
- Document storage configuration and recovery procedures.
- Automate resource provisioning where appropriate.

These recommendations are architectural considerations rather than additional hands-on implementations.

---

## AWS Well-Architected Framework Alignment

| Pillar | Project Alignment |
|---|---|
| Operational Excellence | Documented storage provisioning, validation, and cleanup |
| Security | Network access controls and encrypted file system connectivity |
| Reliability | Snapshot recovery and multi-AZ shared file storage |
| Performance Efficiency | Workload-specific block and file storage selection |
| Cost Optimization | Removal of temporary AWS resources after validation |
| Sustainability | Responsible provisioning and removal of unnecessary resources |

---

## Technical Skills Demonstrated

- AWS Cloud Architecture
- Amazon EC2 Administration
- Amazon EBS Provisioning
- Linux Storage Administration
- Linux File System Configuration
- Persistent Volume Mounting
- EBS Snapshot Management
- Backup and Recovery
- Cross-AZ Storage Restoration
- Amazon Machine Image Creation
- EC2 User Data Configuration
- Repeatable Application Deployment
- Amazon EFS Administration
- NFS Configuration
- Security Group Management
- Encryption in Transit
- AWS Resource Lifecycle Management
- Technical Documentation
- Git and GitHub Version Control

---

## Resource Cleanup

All temporary AWS resources provisioned during the hands-on exercises were removed after implementation and validation.

Cleanup activities included the following resource categories:

- Amazon EC2 instances.
- Amazon EBS volumes.
- EBS snapshots.
- Custom Amazon Machine Images.
- Amazon EFS file systems.
- Associated temporary lab resources.

Resource cleanup was performed to avoid unnecessary AWS charges and maintain a controlled cloud environment.

---

## Project Results

This project successfully demonstrated three practical AWS storage implementations:

| Implementation | Result |
|---|---|
| EBS Volume Provisioning and Snapshot Recovery | Completed |
| EBS Snapshots and Custom AMIs | Completed |
| Amazon EFS Shared File Storage | Completed |
| Storage Functionality Validation | Completed |
| AWS Resource Cleanup | Completed |

The project demonstrates practical experience selecting, configuring, securing, validating, and managing AWS block and file storage solutions.

---

## AWS Certification Alignment

This project supports preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification.

| Exam Domain | Relevant Project Concepts |
|---|---|
| Design Secure Architectures | Storage access controls and encryption |
| Design Resilient Architectures | Snapshot recovery and multi-AZ shared storage |
| Design High-Performing Architectures | Workload-specific storage selection |
| Design Cost-Optimized Architectures | Storage lifecycle and resource cleanup |

---

## References

- [Amazon EBS Documentation](https://docs.aws.amazon.com/ebs/)
- [Amazon EBS Snapshots](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshots.html)
- [Amazon EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [Amazon Machine Images](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/AMIs.html)
- [Amazon EFS Documentation](https://docs.aws.amazon.com/efs/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/)

---

## Author

**Isaac Mendez**

AWS Certified Cloud Practitioner | IT Operations Professional | Cloud and Network Engineering Student

- [GitHub Profile](https://github.com/imendez1)
- [AWS Cloud Architecture Portfolio](https://github.com/imendez1/aws-cloud-architecture-portfolio)

---

*This project is part of an ongoing hands-on AWS Cloud Architecture Portfolio developed during preparation for the AWS Certified Solutions Architect – Associate certification.*