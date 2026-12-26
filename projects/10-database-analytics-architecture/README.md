
# Project 10 — AWS Database and Analytics Architecture

## 📖 Project Overview

This project demonstrates hands-on experience with AWS managed database services, database architecture, data protection, read scalability, and analytics solutions.

The project focuses on implementing and understanding database architectures that support scalability, availability, security, performance, and operational efficiency within the AWS Cloud.

This project is part of my AWS Cloud Architecture Portfolio and aligns with my preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification and Western Governors University (WGU) D319 — AWS Cloud Architecture.

---

## 🎯 Project Objectives

- Deploy and configure managed relational databases using Amazon RDS.
- Understand relational and non-relational database architectures.
- Configure database instance types and storage resources.
- Implement database encryption at rest using AWS KMS.
- Understand automated backups, manual snapshots, and recovery strategies.
- Deploy read replicas to support database read scalability.
- Understand high availability and disaster recovery architectures.
- Explore managed database and analytics services.
- Apply AWS security and cost optimization best practices.
- Document successful infrastructure implementations.
- Perform AWS resource cleanup following hands-on exercises.

---

## 🛠️ AWS Services and Technologies

| Service or Technology | Purpose |
|---|---|
| Amazon RDS | Managed relational database deployment |
| MySQL | Relational database engine |
| Amazon RDS Read Replicas | Database read scalability |
| Amazon DynamoDB | Fully managed serverless NoSQL database |
| DynamoDB Global Tables | Multi-Region database replication |
| DynamoDB Streams | Capture item-level database changes |
| AWS CloudShell | Browser-based AWS command-line environment |
| AWS CLI | AWS resource management and database operations |
| JSON | Structured data import and database operations |
| Amazon EBS | Database block storage |
| AWS KMS | Database encryption at rest |
| Amazon VPC | Database network infrastructure |
| Amazon CloudWatch | Database monitoring and observability |
| AWS IAM | Identity and access management |
| AWS Management Console | AWS resource deployment and configuration |
| Visual Studio Code | Project documentation |
| Mermaid | Architecture visualization |
| Git | Version control |
| GitHub | Portfolio hosting |

---

## 💻 Development Environment

| Component | Configuration |
|---|---|
| Operating System | Microsoft Windows |
| IDE | Visual Studio Code |
| Terminal | Windows PowerShell |
| Cloud Platform | Amazon Web Services (AWS) |
| AWS Account | AWS Free Tier / Free Plan |
| AWS Region | US East (Ohio) — us-east-2 |
| Version Control | Git |
| Repository Hosting | GitHub |
| Certification | AWS Certified Solutions Architect – Associate (SAA-C03) |
| WGU Course | D319 — AWS Cloud Architecture |
| Project Start Date | December 17, 2026 |

---

## 📋 Implementation Status

| Implementation | Status |
|---|---|
| Amazon RDS MySQL database deployment | Completed |
| Database instance configuration | Completed |
| Database storage configuration | Completed |
| Database encryption at rest | Completed |
| Automated backup configuration | Completed |
| Same-Region read replica deployment | Completed |
| Manual database snapshot creation | Completed |
| Same-Region encrypted snapshot copying | Completed |
| Snapshot encryption verification | Completed |
| Snapshot availability verification | Completed |
| Database restoration from encrypted snapshot | Completed |
| Amazon RDS resource cleanup | Completed |
| Amazon DynamoDB table deployment | Completed |
| Composite primary key configuration | Completed |
| On-demand capacity configuration | Completed |
| JSON dataset import using AWS CloudShell | Completed |
| DynamoDB batch write operation | Completed |
| DynamoDB console scan validation | Completed |
| DynamoDB CLI scan operation | Completed |
| DynamoDB CLI query operation | Completed |
| DynamoDB Global Tables configuration | Completed |
| Cross-Region replica creation | Completed |
| DynamoDB resource cleanup | Completed |
| Additional analytics implementations | Deferred |
| Final project validation | Completed |

---

# Implementation 01 — Amazon RDS Database and Read Replica

## 📌 Implementation Overview

This implementation demonstrates the deployment of an Amazon RDS MySQL database instance and the creation of a read replica within the same AWS Region.

The primary database and read replica were deployed in separate Availability Zones within the US East (Ohio) Region.

The implementation demonstrates managed database provisioning, storage configuration, encryption at rest, automated backups, and read replica architecture.

### Implementation Date

December 17, 2026

---

## 🏗️ Architecture Diagram

```mermaid
flowchart TB
    subgraph AWS["AWS Cloud"]
        subgraph REGION["US East (Ohio) - us-east-2"]
            subgraph AZ1["Availability Zone - us-east-2c"]
                PRIMARY["Amazon RDS Primary Database<br/>my-rds-db<br/>MySQL - db.t4g.micro"]
            end

            subgraph AZ2["Availability Zone - us-east-2a"]
                REPLICA["Amazon RDS Read Replica<br/>my-replica<br/>MySQL - db.t4g.micro"]
            end

            KMS["AWS KMS<br/>Encryption at Rest"]
            BACKUP["Amazon RDS<br/>Automated Backups"]
            CW["Amazon CloudWatch<br/>Monitoring"]

            PRIMARY -->|"Asynchronous Replication"| REPLICA
            KMS -.->|"Storage Encryption"| PRIMARY
            KMS -.->|"Storage Encryption"| REPLICA
            PRIMARY -->|"Automated Backups"| BACKUP
            PRIMARY -.->|"Monitoring"| CW
            REPLICA -.->|"Monitoring"| CW
        end
    end

    style PRIMARY fill:#527FFF,color:#FFFFFF
    style REPLICA fill:#527FFF,color:#FFFFFF
    style KMS fill:#DD344C,color:#FFFFFF
    style BACKUP fill:#7AA116,color:#FFFFFF
    style CW fill:#E7157B,color:#FFFFFF
```

### Architecture Description

The architecture consists of a primary Amazon RDS MySQL database and a read replica deployed in separate Availability Zones.

The primary database supports read and write operations, while the read replica is intended to support read-only workloads.

Amazon RDS uses asynchronous replication to maintain the read replica.

AWS KMS provides encryption at rest, while Amazon RDS automated backups provide database recovery capabilities.

Amazon CloudWatch represents the monitoring capabilities available to the database infrastructure.

The diagram illustrates the deployed database topology and associated AWS service relationships. Application connectivity and SQL-level replication testing were outside the validated scope of this implementation.

---

## 1️⃣ Amazon RDS Database Deployment

The primary Amazon RDS database was provisioned using the MySQL database engine.

Amazon RDS provides managed relational database capabilities, reducing the operational overhead associated with database infrastructure provisioning, maintenance, backups, and monitoring.

### Primary Database Configuration

| Configuration | Value |
|---|---|
| Database Identifier | my-rds-db |
| Database Engine | MySQL Community |
| Engine Version | 8.4.13 |
| Database Instance Class | db.t4g.micro |
| Virtual CPUs | 2 vCPUs |
| Memory | 1 GiB |
| AWS Region | us-east-2 |
| Availability Zone | us-east-2c |
| Deployment Type | Single-AZ DB instance |
| Database Port | 3306 |
| Database Status | Available |

### Deployment Validation

The primary database instance successfully reached the Available state in the Amazon RDS Management Console.

This confirmed successful provisioning of the managed database infrastructure.

---

## 2️⃣ Database Storage Configuration

Amazon RDS provides managed storage capabilities for relational database workloads.

The database was configured using General Purpose SSD storage.

### Storage Configuration

| Configuration | Value |
|---|---|
| Storage Type | General Purpose SSD (gp2) |
| Allocated Storage | 20 GiB |
| Storage Autoscaling | Enabled |
| Maximum Storage Threshold | 1,000 GiB |
| Storage Encryption | Enabled |

### Storage Autoscaling

Amazon RDS storage autoscaling allows allocated database storage to increase automatically when additional capacity is required, subject to the configured maximum storage threshold and applicable service conditions.

This capability helps reduce the operational overhead associated with manually increasing database storage capacity.

The configured threshold does not represent storage consumed during this implementation.

Actual storage scaling was not tested.

---

## 3️⃣ Database Encryption and Security

Database encryption at rest was enabled using AWS Key Management Service (AWS KMS).

### Encryption Configuration

| Configuration | Value |
|---|---|
| Encryption at Rest | Enabled |
| Key Management Service | AWS KMS |
| KMS Key Type | AWS-managed key |
| KMS Key Alias | aws/rds |

### Security Benefits

Amazon RDS encryption at rest helps protect:

- Database storage.
- Automated backups.
- Database snapshots.
- Database logs stored on encrypted storage.
- Encrypted read replicas.

Database encryption provides an additional layer of protection for sensitive information stored within AWS-managed relational database infrastructure.

### Database Configuration Screenshot

![Amazon RDS Database Configuration](images/rds-instance-configuration.png)

*Figure 1 — Amazon RDS database instance configuration, storage, encryption, and deployment status.*

---

## 4️⃣ Automated Backups and Maintenance

Amazon RDS automated backups provide database recovery capabilities through storage snapshots and transaction logs.

The primary database was configured with automated backups enabled.

### Backup and Maintenance Configuration

| Configuration | Value |
|---|---|
| Automated Backups | Enabled |
| Backup Retention Period | 1 day |
| Backup Destination | US East (Ohio) |
| Copy Tags to Snapshots | Enabled |
| Automatic Minor Version Upgrade | Enabled |
| Deletion Protection | Disabled |
| Cross-Region Backup Replication | Not configured |

### Backup and Recovery Concepts

Amazon RDS supports multiple database protection and recovery mechanisms.

| Recovery Mechanism | Purpose |
|---|---|
| Automated Backups | Database recovery within the configured retention period |
| Point-in-Time Recovery | Restore a database to a supported point within the backup retention period |
| Manual Snapshots | Long-term database backup retention |
| Cross-Region Snapshot Copies | Regional disaster recovery |
| Read Replicas | Read scalability and potential database promotion |
| Multi-AZ Deployments | High availability and automatic failover |

For traditional Amazon RDS DB instances, automated backup retention can generally be configured between 0 and 35 days, subject to deployment and engine requirements.

Manual snapshots remain available until explicitly deleted.

A database restored from a snapshot or through point-in-time recovery is provisioned as a new database instance.

These recovery mechanisms are documented as architectural concepts. Database restoration and disaster recovery testing were not performed during this implementation.

### Backup and Maintenance Screenshot

![Amazon RDS Maintenance and Backups](images/rds-maintenance-and-backups.png)

*Figure 2 — Amazon RDS maintenance settings, automated backup configuration, and available automated snapshots.*

---

## 5️⃣ Amazon RDS Read Replica Deployment

An Amazon RDS read replica was successfully provisioned from the primary MySQL database instance.

Read replicas provide additional database read capacity by asynchronously replicating data from a source database.

### Read Replica Configuration

| Configuration | Value |
|---|---|
| Database Identifier | my-replica |
| Source Database | my-rds-db |
| Database Engine | MySQL Community |
| Database Instance Class | db.t4g.micro |
| AWS Region | us-east-2 |
| Availability Zone | us-east-2a |
| Replication Type | Asynchronous |
| Database Role | Replica |
| Database Status | Available |

### Read Replica Benefits

- Improved database read scalability.
- Distribution of read-intensive workloads.
- Reduced read workload on the primary database.
- Support for reporting and analytical workloads.
- Potential promotion to an independent database instance.
- Support for cross-Region read architectures where available.

### Read Replica Creation Screenshot

![Amazon RDS Read Replica Creation](images/rds-read-replica-creation.png)

*Figure 3 — Creation of an Amazon RDS read replica from the primary database instance.*

### Successful Database Deployment Screenshot

![Amazon RDS Successful Deployment](images/rds-successful-deployment.png)

*Figure 4 — Primary database and read replica successfully provisioned in separate Availability Zones within the same AWS Region.*

---

## 6️⃣ Read Replica vs. Multi-AZ Architecture

Amazon RDS read replicas and traditional Multi-AZ DB instance deployments address different architectural requirements.

| Feature | Read Replica | Traditional Multi-AZ |
|---|---|---|
| Primary Purpose | Read scalability | High availability |
| Replication | Asynchronous | Synchronous |
| Read Traffic | Supported | Standby not readable |
| Automatic Failover | Not the standard replica behavior | Supported |
| Cross-Region Deployment | Supported for eligible configurations | Not supported as a traditional Multi-AZ deployment |
| Independent Database Promotion | Supported | Not the standard standby behavior |

### Architecture Consideration

The primary database and read replica in this implementation were deployed in separate Availability Zones.

However, this configuration does not constitute a traditional Amazon RDS Multi-AZ DB instance deployment.

The architecture demonstrates read replica provisioning and read scalability rather than automatic database failover.

Amazon RDS Multi-AZ DB clusters have different architectural characteristics, including readable standby instances.

---

## 7️⃣ Database Monitoring

Amazon RDS integrates with Amazon CloudWatch to provide database performance and operational monitoring.

### Relevant CloudWatch Metrics

| Metric | Purpose |
|---|---|
| CPUUtilization | Monitor database CPU utilization |
| DatabaseConnections | Monitor client network connections |
| FreeStorageSpace | Monitor available database storage |
| FreeableMemory | Monitor available memory |
| ReadIOPS | Monitor storage read operations |
| WriteIOPS | Monitor storage write operations |
| ReplicaLag | Monitor replication delay |

### Monitoring Configuration

Enhanced Monitoring was enabled on the primary database with a 60-second monitoring interval.

Database Insights was configured using Standard mode.

The implementation established database monitoring configuration. Performance benchmarking, CloudWatch alarm testing, and replication lag measurement were not performed.

---

## 8️⃣ Implementation Validation

The following infrastructure deployment results were verified through the AWS Management Console.

| Validation | Result |
|---|---|
| Primary RDS database provisioned | Passed |
| Primary database reached Available state | Passed |
| Database storage configured | Passed |
| Storage autoscaling enabled | Passed |
| Database encryption enabled | Passed |
| Automated backups enabled | Passed |
| Automated snapshots available | Passed |
| Read replica provisioned | Passed |
| Read replica reached Available state | Passed |
| Separate Availability Zone deployment | Passed |
| AWS resource cleanup | Completed |

### Validation Scope

The successful deployment was validated at the infrastructure provisioning and configuration level.

The following activities were not performed:

- Application-to-database connectivity testing.
- SQL query execution.
- Database read and write benchmarking.
- SQL-level replication verification.
- Replication lag measurement.
- Database snapshot restoration.
- Read replica promotion.
- Multi-AZ automatic failover testing.
- Cross-Region disaster recovery testing.

These activities represent potential future enhancements.

---

# Implementation 02 — Amazon RDS Encrypted Snapshot Copy and Restoration

## Overview

This hands-on implementation demonstrates the creation, copying, and restoration of Amazon RDS database snapshots protected by AWS Key Management Service (AWS KMS).

| Attribute | Details |
|---|---|
| Implementation Date | December 18, 2026 |
| Course | AWS Certified Solutions Architect – Associate (SAA-C03) |
| Section | 12 — Databases and Analytics |
| Lesson | 191 — Create Encrypted Copy of RDS Database |
| AWS Region | US East (Ohio) — us-east-2 |
| Database Engine | MySQL Community |
| Implementation Status | Completed |

## Architecture Diagram

```mermaid
flowchart TB
    subgraph AWS["AWS Cloud"]
        subgraph REGION["US East (Ohio) - us-east-2"]
            SOURCE["Amazon RDS MySQL<br/>database-mysql"]
            SNAP["Original Manual Snapshot<br/>unencrypted-snap"]
            COPY["Encrypted Snapshot Copy<br/>encrypted-snap"]
            RESTORE["Restored RDS MySQL<br/>New Encrypted Instance"]
            KMS["AWS KMS<br/>Encryption Key"]

            SOURCE -->|Create Snapshot| SNAP
            SNAP -->|Copy Snapshot| COPY
            COPY -->|Restore Snapshot| RESTORE

            KMS -.->|Encryption| SNAP
            KMS -.->|Encryption| COPY
        end
    end

    style SOURCE fill:#527FFF,color:#FFFFFF
    style SNAP fill:#527FFF,color:#FFFFFF
    style COPY fill:#527FFF,color:#FFFFFF
    style RESTORE fill:#527FFF,color:#FFFFFF
    style KMS fill:#DD344C,color:#FFFFFF
```

*Figure: Amazon RDS encrypted snapshot copy and restoration architecture.*

### Architecture Workflow

1. Deploy an Amazon RDS MySQL database.
2. Create a manual snapshot of the source database.
3. Copy the snapshot using AWS KMS encryption.
4. Restore a new RDS database instance from the encrypted snapshot.
5. Remove the AWS resources after completing the exercise.

> **Implementation Note:** Although the original snapshot was named `unencrypted-snap`, both snapshots displayed the same KMS key ID. Therefore, this implementation demonstrates encrypted snapshot copying and restoration rather than a verified unencrypted-to-encrypted database conversion. Database restoration and resource cleanup were confirmed by the project author.

## 1️⃣ Amazon RDS Source Database Deployment

An Amazon RDS MySQL database instance was provisioned as the source database for the snapshot creation, encrypted snapshot copying, and restoration workflow.

### Source Database Configuration

| Configuration | Value |
|---|---|
| Database Identifier | database-mysql |
| Database Engine | MySQL Community |
| Engine Version | 8.4.13 |
| Database Instance Class | db.t4g.micro |
| AWS Region | us-east-2 |
| Availability Zone | us-east-2a |
| Storage Type | General Purpose SSD (gp2) |
| Allocated Storage | 20 GiB |
| Database Port | 3306 |
| Backup Retention Period | 1 day |
| IAM Database Authentication | Disabled |
| Database Status | Available |

### Deployment Validation

The source database successfully reached the Available state in the Amazon RDS Management Console.

This database served as the source for the manual snapshot and subsequent encrypted snapshot copy.

The original snapshot displayed an associated AWS KMS key, indicating that the source database was already encrypted.

The implementation focused on database snapshot management, encryption configuration, and restoration rather than application connectivity or SQL-level data validation.

## 2️⃣ Amazon RDS Manual Snapshot Creation

A manual database snapshot was created from the source Amazon RDS MySQL database.

Amazon RDS manual snapshots provide a database backup that can be retained independently of the automated backup retention period.

### Original Snapshot Configuration

| Configuration | Value |
|---|---|
| Snapshot Identifier | unencrypted-snap |
| Source Database | database-mysql |
| Snapshot Type | Manual |
| Database Engine | MySQL Community |
| Engine Version | 8.4.13 |
| AWS Region | us-east-2 |
| Storage Type | General Purpose SSD (gp2) |
| Allocated Storage | 20 GiB |
| Snapshot Size | 628 MiB |
| Encryption | Enabled |
| Encryption Service | AWS KMS |
| Snapshot Status | Available |

### Manual Snapshot Benefits

- Provides database backup and recovery capabilities.
- Supports long-term backup retention.
- Allows restoration to a new database instance.
- Supports snapshot copying within the same AWS Region.
- Supports cross-Region snapshot copying for eligible configurations.
- Retains the source database encryption status.

Manual snapshots remain available until explicitly deleted and may incur backup storage charges.

### Encryption Verification

Although the original snapshot was named `unencrypted-snap`, its configuration displayed an associated AWS KMS key.

The snapshot name does not determine its encryption status. The actual encryption configuration must be verified through the Amazon RDS Management Console.

### Original Snapshot Screenshot

![Amazon RDS Original Manual Snapshot](images/rds-original-snapshot-details.png)

*Figure 5 — Original Amazon RDS manual snapshot configuration, encryption information, storage configuration, and availability status.*

## 3️⃣ Amazon RDS Encrypted Snapshot Copying

The original manual database snapshot was copied within the US East (Ohio) AWS Region using AWS Key Management Service (AWS KMS) encryption.

Amazon RDS snapshot copying provides additional flexibility for database backup management, encryption, recovery, and disaster recovery architectures.

### Snapshot Copy Configuration

| Configuration | Value |
|---|---|
| Source Snapshot | unencrypted-snap |
| Destination Snapshot | encrypted-snap |
| Source Region | us-east-2 |
| Destination Region | us-east-2 |
| Copy Type | Same-Region |
| Snapshot Type | Manual |
| Database Engine | MySQL Community |
| Engine Version | 8.4.13 |
| Storage Type | General Purpose SSD (gp2) |
| Allocated Storage | 20 GiB |
| Snapshot Size | 628 MiB |
| Encryption | Enabled |
| Encryption Service | AWS KMS |
| Snapshot Status | Available |

### Snapshot Copy Workflow

1. Navigate to the Amazon RDS Management Console.
2. Select the original manual database snapshot.
3. Select the Copy snapshot action.
4. Configure the destination snapshot identifier.
5. Select the destination AWS Region.
6. Configure the AWS KMS encryption key.
7. Initiate the snapshot copy operation.
8. Wait for the copied snapshot to reach the Available state.

### Snapshot Copy Initiation

![Amazon RDS Snapshot Copy Initiation](images/rds-snapshot-copy-initiated.png)

*Figure 6 — Amazon RDS Management Console confirming initiation of the encrypted snapshot copy operation.*

### Encrypted Snapshot Configuration

![Amazon RDS Encrypted Snapshot Details](images/rds-encrypted-snapshot-details.png)

*Figure 7 — Successfully copied Amazon RDS snapshot displaying encryption, storage, database engine, and availability information.*

### Snapshot Encryption Considerations

Amazon RDS supports encryption of an unencrypted database snapshot during the snapshot copying process.

An encrypted snapshot cannot be copied into an unencrypted snapshot.

For an existing unencrypted Amazon RDS database, an encrypted replacement database can be created by copying a snapshot with encryption enabled and restoring a new database instance from that encrypted copy.

In this implementation, both the original and copied snapshots displayed the same AWS KMS key identifier.

Therefore, the validated outcome was a successful encrypted-to-encrypted snapshot copy rather than an unencrypted-to-encrypted conversion.

### Architectural Benefits

- Supports database backup management.
- Preserves database encryption at rest.
- Supports database recovery workflows.
- Enables independent snapshot retention.
- Supports cross-Region disaster recovery strategies where available.
- Provides flexibility in encryption key management for supported configurations.

Cross-Region snapshot copying and encryption key changes were not performed during this implementation.

## 4️⃣ Amazon RDS Snapshot Availability Verification

Following the snapshot copy operation, the Amazon RDS Management Console was reviewed to verify the availability of the original manual snapshot, the encrypted snapshot copy, and the automated database snapshot.

### Snapshot Inventory

| Snapshot Identifier | Snapshot Type | Status |
|---|---|---|
| unencrypted-snap | Manual | Available |
| encrypted-snap | Manual | Available |
| rds:database-mysql-2026-12-18-20-11 | Automated | Available |

### Snapshot Validation Results

| Validation | Result |
|---|---|
| Original manual snapshot created | Passed |
| Snapshot copy operation initiated | Passed |
| Encrypted snapshot copy created | Passed |
| Original snapshot reached Available state | Passed |
| Copied snapshot reached Available state | Passed |
| Automated database snapshot available | Passed |
| AWS KMS encryption information verified | Passed |
| Matching KMS key identifiers confirmed | Passed |

### Snapshot Availability Screenshot

![Amazon RDS Snapshot Availability](images/rds-snapshot-availability.png)

*Figure 8 — Amazon RDS Maintenance and Backups configuration displaying the original manual snapshot, encrypted snapshot copy, and automated database snapshot in the Available state.*

### Validation Scope

The snapshot availability verification confirmed that the original manual snapshot and its encrypted copy were successfully created and available within the same AWS Region.

The Available status confirmed successful snapshot provisioning but did not independently establish database integrity, SQL-level data consistency, or application recovery.

These additional validation activities remain potential future enhancements.

## 5️⃣ Amazon RDS Database Restoration

Following successful creation of the encrypted snapshot copy, a new Amazon RDS MySQL database instance was restored from the copied snapshot.

Amazon RDS snapshot restoration provisions a new database instance rather than overwriting the existing source database.

### Restoration Configuration

| Configuration | Value |
|---|---|
| Source Snapshot | encrypted-snap |
| Database Engine | MySQL Community |
| AWS Region | us-east-2 |
| Restoration Method | Restore from DB snapshot |
| Destination | New RDS database instance |
| Expected Encryption Status | Enabled |
| Encryption Service | AWS KMS |
| Restoration Status | Successfully completed |

### Database Restoration Workflow

1. Navigate to the Amazon RDS Management Console.
2. Select the encrypted manual snapshot.
3. Select the Restore snapshot action.
4. Configure a unique database instance identifier.
5. Review database instance and storage configuration.
6. Review networking and security configuration.
7. Initiate database restoration.
8. Allow Amazon RDS to provision the restored database instance.

### Database Restoration Concepts

Restoring an Amazon RDS database from a snapshot provides several architectural capabilities:

- Recovery from database backups.
- Creation of independent database environments.
- Support for database migration strategies.
- Recovery from accidental database deletion.
- Preservation of encryption at rest when restoring encrypted snapshots.
- Support for development and testing environments.

The restored database receives a separate database endpoint.

Applications must be configured to use the new endpoint when transitioning to a restored database instance.

### Restoration Validation

Successful database restoration was confirmed by the project author following the hands-on exercise.

The available implementation screenshots document the source database, snapshot creation, snapshot copying, encryption configuration, and snapshot availability.

A separate screenshot of the restored database instance was not captured for this portfolio.

The restored database identifier, endpoint, and encryption key configuration were not independently verified.

### Validation Limitations

The following activities were outside the validated scope of this implementation:

- Application connectivity testing.
- SQL query execution.
- Database integrity verification.
- Source-to-restored database data comparison.
- Application endpoint migration.
- Recovery Time Objective (RTO) measurement.
- Recovery Point Objective (RPO) measurement.

These activities represent potential future enhancements for a more comprehensive database recovery implementation.

## 6️⃣ Implementation Validation

The implementation was validated through AWS Management Console screenshots and confirmation of successful database restoration and resource cleanup.

### Implementation Results

| Validation | Result | Verification Method |
|---|---|---|
| Source RDS database deployment | Passed | AWS Console |
| Source database availability | Passed | AWS Console |
| Manual snapshot creation | Passed | AWS Console |
| Original snapshot availability | Passed | AWS Console |
| Snapshot copy initiation | Passed | AWS Console |
| Encrypted snapshot copy creation | Passed | AWS Console |
| Copied snapshot availability | Passed | AWS Console |
| AWS KMS encryption configuration | Passed | AWS Console |
| Matching snapshot encryption keys | Passed | AWS Console |
| Same-Region snapshot copying | Passed | AWS Console |
| Database restoration | Completed | Author confirmation |
| AWS resource cleanup | Completed | Author confirmation |

### Implementation Outcome

The hands-on exercise successfully demonstrated Amazon RDS manual snapshot creation, encrypted snapshot copying, and database restoration.

Both the original manual snapshot and the copied snapshot displayed the same AWS KMS key identifier.

The implementation therefore demonstrated encrypted snapshot management and restoration rather than a verified conversion of an unencrypted database to an encrypted database.

The successful outcome was established at the infrastructure provisioning and snapshot management level.

SQL-level data validation, application recovery testing, and database performance benchmarking were not performed.

## 7️⃣ Implementation Resource Cleanup

Following completion of the hands-on exercise, the AWS resources provisioned for this implementation were removed.

### Resource Cleanup Scope

| Resource | Cleanup Status |
|---|---|
| Source Amazon RDS MySQL database | Deletion confirmed by author |
| Restored Amazon RDS database | Deletion confirmed by author |
| Original manual snapshot | Deletion confirmed by author |
| Encrypted snapshot copy | Deletion confirmed by author |

Resource cleanup was confirmed by the project author on December 18, 2026.

Individual resource deletion events, retained automated backups, residual backup storage, AWS billing, and remaining account credits were not independently audited.

### Cost Management Considerations

Amazon RDS database instances and retained database snapshots may generate AWS charges depending on resource configuration, usage, account eligibility, and applicable pricing.

Removing unused database instances and unnecessary manual snapshots helps reduce ongoing infrastructure and backup storage costs.

AWS billing and usage should be reviewed after completing hands-on exercises.

---

## Implementation 03 — Amazon DynamoDB and Global Tables

**Completion Date:** December 25, 2026

### Objective

Deploy and configure a fully managed NoSQL database using Amazon DynamoDB, perform data manipulation and retrieval operations using the AWS CLI, and configure cross-Region replication using DynamoDB Global Tables.

### AWS Services and Technologies

- Amazon DynamoDB
- DynamoDB Global Tables
- DynamoDB Streams
- AWS CloudShell
- AWS CLI
- JSON

### Database Configuration

| Configuration | Value |
|---|---|
| Table Name | estore |
| Database Type | NoSQL |
| Partition Key | clientid (String) |
| Sort Key | created (String) |
| Table Class | DynamoDB Standard |
| Capacity Mode | On-demand |
| Encryption | AWS-owned key |
| Primary Region | us-east-2 (Ohio) |
| Replica Region | us-west-1 (Northern California) |
| Multi-Region Consistency | Eventual |

### Implementation 3.1 — DynamoDB Table Creation

Created an Amazon DynamoDB table using a composite primary key consisting of a partition key and a sort key.

Configured on-demand capacity to eliminate the need for manual read and write capacity provisioning.

![DynamoDB Table Configuration](images/dynamodb-table-configuration.png)

### Implementation 3.2 — Data Import Using AWS CloudShell

Uploaded a JSON dataset to AWS CloudShell for importing multiple items into the DynamoDB table.

![CloudShell File Upload](images/dynamodb-cloudshell-file-upload.png)

Executed the following AWS CLI command:

```bash
aws dynamodb batch-write-item --request-items file://estore-items.json
```

The operation returned an empty `UnprocessedItems` object, confirming that all submitted items were processed successfully.

![DynamoDB Batch Write](images/dynamodb-batch-write-items.png)

### Implementation 3.3 — DynamoDB Console Validation

Performed a scan operation through the AWS Management Console and successfully verified that 10 items were returned.

The dataset demonstrated DynamoDB's flexible schema by containing items with different non-key attributes.

![DynamoDB Table Items](images/dynamodb-table-items.png)

### Implementation 3.4 — AWS CLI Scan Operation

Executed a scan operation using AWS CloudShell to retrieve items from the DynamoDB table.

```bash
aws dynamodb scan --table-name estore
```

![DynamoDB CLI Scan](images/dynamodb-cli-scan.png)

### Implementation 3.5 — AWS CLI Query Operation

Executed a query operation using a specific partition key value to retrieve matching items.

The operation successfully returned one matching item.

The following command uses a placeholder to protect the original client identifier:

```bash
aws dynamodb query --table-name estore --key-conditions '{"clientid":{"ComparisonOperator":"EQ","AttributeValueList":[{"S":"REPLACE_WITH_CLIENT_ID"}]}}'
```

![DynamoDB CLI Query](images/dynamodb-cli-query.png)

### Implementation 3.6 — DynamoDB Global Tables

Configured DynamoDB Global Tables to extend the existing database from the Ohio Region to the Northern California Region.

The implementation demonstrated the configuration of multi-Region, multi-active database replication using eventual consistency.

The screenshot captures the replica creation and table update process.

![DynamoDB Global Table Creation](images/dynamodb-global-table-creation.png)

### Results

- Successfully created a DynamoDB table with a composite primary key.
- Successfully imported JSON data using AWS CloudShell and the AWS CLI.
- Validated 10 database items through the AWS Management Console.
- Successfully executed scan and query operations.
- Configured cross-Region replication using DynamoDB Global Tables.
- Demonstrated serverless NoSQL database architecture.

### Security Considerations

- Utilized encryption at rest with an AWS-owned key.
- Recognized the importance of least-privilege IAM permissions.
- Removed personal information and client identifiers from portfolio screenshots.
- Avoided publishing AWS credentials or sensitive application data.

### Resource Cleanup

All DynamoDB tables and regional replicas used during the hands-on exercises were deleted after completion to prevent unnecessary AWS charges.

### Key Takeaways

- DynamoDB provides fully managed, serverless NoSQL database capabilities.
- Composite primary keys combine partition and sort keys.
- Query operations are generally more efficient than full table scans when retrieving items by partition key.
- On-demand capacity supports workloads with unpredictable traffic patterns.
- DynamoDB Global Tables support multi-Region, multi-active database architectures.

---

## 🔐 Security Best Practices

The following security considerations are relevant to managed database architectures:

- Enable encryption at rest using AWS KMS.
- Use encryption in transit for database connections.
- Restrict database access through security groups.
- Avoid unnecessary public database accessibility.
- Apply least-privilege IAM permissions.
- Protect database credentials.
- Use AWS Secrets Manager where appropriate.
- Enable automated backups.
- Monitor database performance and availability.
- Enable deletion protection for production databases where appropriate.
- Avoid publishing sensitive AWS configuration information.

### Screenshot Sanitization

Implementation screenshots have been prepared for public portfolio documentation with sensitive AWS configuration information targeted for redaction.

Sensitive information targeted for redaction includes:

- AWS account names.
- AWS account identifiers.
- Database endpoints.
- Database usernames.
- Database resource identifiers.
- VPC identifiers.
- AWS KMS key identifiers.
- Amazon Resource Names (ARNs) containing account information.
- IAM role ARNs containing account information.
- Authentication credentials, if present.

The screenshots retain the technical configuration details necessary to demonstrate the implementations, including:

- Database engine and version.
- Database instance class.
- AWS Region and Availability Zone.
- Database storage configuration.
- Encryption status.
- Backup retention configuration.
- Snapshot identifiers and availability status.
- Read replica configuration.
- Resource deployment status.

Screenshot sanitization helps protect sensitive infrastructure information while preserving the technical value of the portfolio documentation.

All screenshots are subject to a final visual review before public GitHub publication.

---

## 💰 Cost Optimization

AWS database services should be configured according to workload requirements, performance expectations, and operational budgets.

Relevant cost optimization practices include:

- Selecting appropriately sized database instances.
- Monitoring CPU, memory, and storage utilization.
- Avoiding unnecessary database replicas.
- Configuring appropriate backup retention periods.
- Reviewing storage autoscaling thresholds.
- Monitoring AWS billing and usage.
- Removing unused database instances and snapshots.
- Evaluating deployment options according to availability requirements.

The implementation was conducted in an AWS learning environment.

No claim is made that all resources or configurations are universally free of charge.

---

## 🧹 Resource Cleanup

Following successful completion of the hands-on exercises, the AWS resources provisioned for all three implementations were removed.

### Implementation 01 — Amazon RDS Database and Read Replica

| Resource | Cleanup Status |
|---|---|
| Amazon RDS primary database (my-rds-db) | Deleted |
| Amazon RDS read replica (my-replica) | Deleted |
| Implementation resources | Cleanup completed |

**Cleanup Date:** December 17, 2026

### Implementation 02 — Amazon RDS Encrypted Snapshot Copy and Restoration

| Resource | Cleanup Status |
|---|---|
| Source Amazon RDS database (database-mysql) | Deleted |
| Restored Amazon RDS database | Deleted |
| Original manual snapshot (unencrypted-snap) | Deleted |
| Encrypted snapshot copy (encrypted-snap) | Deleted |
| Implementation resources | Cleanup completed |

**Cleanup Date:** December 18, 2026

### Implementation 03 — Amazon DynamoDB and Global Tables

| Resource | Cleanup Status |
|---|---|
| Amazon DynamoDB table (estore) — us-east-2 | Deleted |
| Amazon DynamoDB Global Table replica — us-west-1 | Deleted |
| Implementation resources | Cleanup completed |

**Cleanup Date:** December 25, 2026

### Resource Cleanup Best Practices

- Remove unused database instances.
- Remove unnecessary read replicas.
- Delete manual snapshots that are no longer required.
- Review retained automated backups.
- Review remaining database backup storage.
- Remove unused DynamoDB tables and regional replicas.
- Monitor AWS billing and resource usage.
- Review remaining AWS account credits where applicable.

### Cleanup Validation

Resource cleanup for all three implementations was confirmed by the project author following completion of the respective hands-on exercises.

Individual resource deletion events, retained automated backups, residual backup storage, AWS billing, and remaining account credits were not independently audited.

---

## 📚 Learning Outcomes

Through the completed hands-on implementations, I gained practical experience and architectural knowledge in the following areas.

### Database Infrastructure

- Provisioning managed relational database infrastructure.
- Configuring Amazon RDS MySQL database instances.
- Selecting database instance classes and storage options.
- Understanding database storage autoscaling.
- Understanding Availability Zone deployment strategies.

### Database Security and Encryption

- Configuring database encryption at rest using AWS KMS.
- Reviewing database snapshot encryption configuration.
- Verifying encryption status through AWS Management Console.
- Comparing AWS KMS key identifiers between database snapshots.
- Understanding encryption inheritance during database snapshot restoration.
- Understanding the architectural process for migrating an unencrypted database to an encrypted database.

### Database Backup and Recovery

- Configuring automated database backups.
- Understanding automated backup retention periods.
- Creating manual Amazon RDS database snapshots.
- Copying encrypted database snapshots within the same AWS Region.
- Verifying database snapshot availability.
- Restoring an Amazon RDS database from an encrypted snapshot.
- Understanding database endpoint changes following snapshot restoration.
- Understanding database backup retention and recovery strategies.

### Database Scalability and Availability

- Deploying Amazon RDS read replicas.
- Understanding asynchronous database replication.
- Differentiating read scalability from high availability.
- Understanding traditional Multi-AZ deployment architectures.
- Understanding cross-Region database recovery strategies.

### NoSQL Databases and Multi-Region Architecture

- Deploying a fully managed, serverless Amazon DynamoDB table.
- Configuring partition keys and sort keys.
- Understanding composite primary keys.
- Configuring on-demand database capacity.
- Importing JSON datasets using AWS CloudShell and AWS CLI.
- Performing DynamoDB batch write operations.
- Executing and validating scan and query operations.
- Understanding flexible NoSQL data models.
- Configuring DynamoDB Global Tables for cross-Region replication.
- Understanding multi-active database architectures.
- Understanding eventual consistency and DynamoDB Streams.
- Understanding multi-Region availability and disaster recovery strategies.
- Performing DynamoDB resource cleanup.

### Monitoring and Operational Management

- Reviewing database monitoring configuration.
- Identifying relevant Amazon CloudWatch database metrics.
- Applying AWS security and cost optimization considerations.
- Understanding database and snapshot lifecycle management.
- Performing AWS resource cleanup.

### Technical Documentation

- Developing AWS architecture diagrams using Mermaid.
- Documenting infrastructure configurations and deployment workflows.
- Organizing implementation screenshots and validation evidence.
- Identifying sensitive AWS configuration information for redaction.
- Distinguishing verified implementation results from architectural concepts.
- Maintaining structured technical documentation using Visual Studio Code, Git, and GitHub.

---

## 🚀 Future Enhancements

Potential future enhancements include expanding the database and analytics implementations, performing additional validation, and automating infrastructure deployment.

### Database Security and Recovery

- Performing a verified unencrypted-to-encrypted database migration.
- Copying encrypted snapshots using a different AWS KMS key.
- Implementing cross-Region database snapshot copying.
- Performing point-in-time database recovery.
- Validating restored database integrity using SQL queries.
- Testing application connectivity to a restored database.
- Measuring Recovery Time Objective (RTO) and Recovery Point Objective (RPO).

### Database Scalability and High Availability

- Performing SQL-based database connectivity testing.
- Validating data replication between database instances.
- Monitoring read replica lag using Amazon CloudWatch.
- Promoting a read replica to an independent database.
- Implementing cross-Region database replication.
- Testing Multi-AZ database failover.
- Performing database performance benchmarking.

### Additional AWS Database Services

- Exploring Amazon Aurora database architectures.
- Exploring Amazon RDS Proxy.
- Implementing Amazon ElastiCache caching architectures.
- Integrating DynamoDB Streams with AWS Lambda.
- Exploring DynamoDB Accelerator (DAX).
- Configuring DynamoDB Time to Live (TTL).
- Implementing DynamoDB secondary indexes.
- Validating bidirectional Global Tables replication.
- Testing multi-Region application failover.
- Exploring DynamoDB backup and point-in-time recovery.

### AWS Analytics Services

- Exploring Amazon Redshift.
- Exploring Amazon EMR.
- Exploring Amazon Kinesis.
- Querying data using Amazon Athena.
- Exploring AWS Glue.
- Exploring Amazon OpenSearch Service.

**Implementation Limitation:** The Amazon Athena hands-on exercise involving Application Load Balancer access logs and Amazon S3 was attempted but could not be completed due to S3 bucket permission restrictions in the AWS learning environment. All associated resources were removed. This exercise is therefore excluded from the completed implementations.

### Infrastructure Automation

- Automating database infrastructure deployment using Infrastructure as Code.
- Developing Python-based database infrastructure automation.
- Automating database snapshot management.
- Implementing automated monitoring and alerting.
- Automating resource cleanup and cost management workflows.

Future implementations will be incorporated into this project as they are successfully completed and validated, subject to AWS account capabilities and service availability.

---

## 📂 Project Structure

```text
10-database-analytics-architecture/
├── README.md
└── images/
    ├── dynamodb-batch-write-items.png
    ├── dynamodb-cli-query.png
    ├── dynamodb-cli-scan.png
    ├── dynamodb-cloudshell-file-upload.png
    ├── dynamodb-global-table-creation.png
    ├── dynamodb-table-configuration.png
    ├── dynamodb-table-items.png
    ├── rds-encrypted-snapshot-details.png
    ├── rds-instance-configuration.png
    ├── rds-maintenance-and-backups.png
    ├── rds-original-snapshot-details.png
    ├── rds-read-replica-creation.png
    ├── rds-snapshot-availability.png
    ├── rds-snapshot-copy-initiated.png
    └── rds-successful-deployment.png
```

### Implementation Screenshot Inventory

| Implementation | Screenshots |
|---|---:|
| Implementation 01 — Amazon RDS Database and Read Replica | 4 |
| Implementation 02 — Amazon RDS Encrypted Snapshot Copy and Restoration | 4 |
| Implementation 03 — Amazon DynamoDB and Global Tables | 7 |
| **Total** | **15** |

The README.md provides architecture diagrams, infrastructure configuration details, implementation workflows, validation results, security considerations, and resource cleanup documentation.

The images directory contains screenshots captured during the hands-on implementations.

The project structure will expand as additional database and analytics implementations are successfully completed and documented.

---

## 📖 References and Attribution

### AWS Documentation

- [Amazon RDS Documentation](https://docs.aws.amazon.com/rds/)
- [Amazon RDS User Guide](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Welcome.html)
- [Amazon RDS Read Replicas](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html)
- [Amazon RDS Backup and Restore](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_CommonTasks.BackupRestore.html)
- [Amazon RDS Database Snapshots](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CreateSnapshot.html)
- [Copying Amazon RDS Database Snapshots](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_CopySnapshot.html)
- [Restoring from an Amazon RDS Database Snapshot](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_RestoreFromSnapshot.html)
- [Amazon RDS Encryption](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Overview.Encryption.html)
- [AWS Key Management Service](https://docs.aws.amazon.com/kms/)
- [Amazon CloudWatch](https://docs.aws.amazon.com/cloudwatch/)
- [AWS Certified Solutions Architect – Associate](https://aws.amazon.com/certification/certified-solutions-architect-associate/)
- [Amazon DynamoDB Documentation](https://docs.aws.amazon.com/dynamodb/)
- [Amazon DynamoDB Developer Guide](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/)
- [DynamoDB Global Tables](https://aws.amazon.com/dynamodb/global-tables/)
- [DynamoDB AWS CLI Reference](https://docs.aws.amazon.com/cli/latest/reference/dynamodb/)
- [AWS CloudShell Documentation](https://docs.aws.amazon.com/cloudshell/)

### Course Attribution

| Attribute | Details |
|---|---|
| Training Provider | Digital Cloud Training |
| Instructor | Neal Davis |
| Certification | AWS Certified Solutions Architect – Associate (SAA-C03) |
| Section | 12 — Databases and Analytics |
| Academic Alignment | WGU D319 — AWS Cloud Architecture |

### Hands-On Exercise Attribution

| Implementation | Course Exercise | Completion Date |
|---|---|---|
| Implementation 01 | Create Amazon RDS Database | December 17, 2026 |
| Implementation 02 | Create Encrypted Copy of RDS Database | December 18, 2026 |
| Implementation 03 | DynamoDB Table Creation and Management | December 25, 2026 |
| Implementation 03 | DynamoDB Global Tables | December 25, 2026 |

### Implementation Attribution

The hands-on implementations were completed as part of guided AWS certification training provided by Digital Cloud Training.

The AWS resources were provisioned within my personal AWS learning environment, and the implementation screenshots were captured during the hands-on exercises.

The portfolio documents the actual implementation results, infrastructure configurations, validation evidence, and limitations encountered during the exercises.

### AI-Assisted Documentation

Project documentation and Mermaid architecture diagrams were developed with AI assistance to organize, explain, and document the completed hands-on implementations.

AI-assisted documentation does not represent additional AWS deployments or independently executed infrastructure validation.

---

## 📊 Project Status

| Milestone | Status |
|---|---|
| Project directory creation | Completed |
| Initial project documentation | Completed |
| Implementation 01 — Amazon RDS database deployment | Completed |
| Implementation 01 — Amazon RDS read replica deployment | Completed |
| Implementation 01 — Architecture documentation | Completed |
| Implementation 01 — Screenshot organization | Completed |
| Implementation 01 — Resource cleanup | Completed |
| Implementation 02 — Manual snapshot creation | Completed |
| Implementation 02 — Encrypted snapshot copying | Completed |
| Implementation 02 — Snapshot availability verification | Completed |
| Implementation 02 — Database restoration | Completed |
| Implementation 02 — Architecture documentation | Completed |
| Implementation 02 — Screenshot organization | Completed |
| Implementation 02 — Resource cleanup | Completed |
| Implementation 02 — Documentation validation | Completed |
| Implementation 03 — DynamoDB table deployment | Completed |
| Implementation 03 — JSON dataset import | Completed |
| Implementation 03 — Batch write operation | Completed |
| Implementation 03 — Scan and query operations | Completed |
| Implementation 03 — Global Tables configuration | Completed |
| Implementation 03 — Cross-Region replica creation | Completed |
| Implementation 03 — Screenshot organization | Completed |
| Implementation 03 — Resource cleanup | Completed |
| Implementation 03 — Detailed documentation | Completed |
| Additional analytics implementations | Deferred |
| Final screenshot security review | Completed |
| Final project documentation review | Completed |
| Portfolio root README.md update | Completed |
| Git commit and GitHub publication | Pending |

**Overall Project Status:** Completed — Ready for GitHub Publication

**Project Start Date:** December 17, 2026

**Last Updated:** December 26, 2026

---

## 🔗 Portfolio Navigation

[Return to AWS Cloud Architecture Portfolio](../../README.md)