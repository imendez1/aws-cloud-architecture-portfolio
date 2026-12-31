
# Project 11 — AWS Deployment, Infrastructure as Code, and Management

## 📌 Project Overview

This project demonstrates infrastructure automation, application deployment, configuration management, automated compliance remediation, and secure secrets management using Amazon Web Services (AWS).

The implementations explore how AWS deployment and management services can simplify infrastructure provisioning, improve operational consistency, reduce manual configuration, and support scalable cloud environments.

---

## 📋 Project Status

| Category | Details |
|---|---|
| Project Number | 11 |
| Project Status | Completed — Pending GitHub Publication |
| Start Date | December 30, 2026 |
| Completion Date | December 31, 2026 |
| AWS Region | US East (Ohio) — us-east-2 |
| Project Type | Hands-on Cloud Architecture |
| AWS Account | AWS Free Plan |
| Certification Alignment | AWS Certified Solutions Architect – Associate (SAA-C03) |
| Academic Alignment | WGU D319 — AWS Cloud Architecture |

---

## 🎯 Project Objectives

- Implement Infrastructure as Code using AWS CloudFormation.
- Provision and update AWS resources using YAML templates.
- Review infrastructure changes using CloudFormation change sets.
- Deploy modular infrastructure using nested CloudFormation stacks.
- Automate infrastructure deployment using the AWS CLI.
- Deploy applications using AWS Elastic Beanstalk.
- Explore centralized configuration management using AWS Systems Manager.
- Evaluate resource compliance using AWS Config.
- Implement automated security group remediation.
- Explore secure secrets management using AWS Secrets Manager.
- Understand cross-account resource sharing using AWS Resource Access Manager.
- Apply infrastructure security, operational efficiency, and resource lifecycle management principles.

---

## 🛠️ Technologies and Tools

| Technology | Purpose |
|---|---|
| AWS CloudFormation | Infrastructure provisioning and automation |
| AWS CloudFormation Change Sets | Infrastructure change review |
| AWS CloudFormation Nested Stacks | Modular infrastructure deployment |
| Amazon EC2 | Compute resources |
| Amazon EBS | Block storage |
| Amazon S3 | Template and object storage |
| Amazon VPC | Virtual networking |
| AWS Elastic Beanstalk | Managed application deployment |
| AWS IAM | Identity and access management |
| AWS Systems Manager | Infrastructure automation |
| SSM Parameter Store | Configuration and parameter management |
| AWS Config | Configuration monitoring and compliance |
| AWS Secrets Manager | Secure secrets management |
| AWS Resource Access Manager | Cross-account resource sharing concepts |
| AWS CloudShell | Browser-based command-line environment |
| AWS CLI | Programmatic infrastructure management |
| YAML | Infrastructure template definitions |
| JSON | IAM policy definitions |
| Node.js | Sample application runtime |
| Mermaid | Architecture documentation |
| Visual Studio Code | Project development |
| Git and GitHub | Version control and documentation |

---

## 📋 Implementation Status

| Implementation | Status |
|---|---|
| CloudFormation stack creation | Completed |
| EC2 instance provisioning | Completed |
| Security group configuration | Completed |
| CloudFormation change set creation | Completed |
| EBS volume creation and attachment | Completed |
| S3 bucket provisioning through CloudFormation | Completed |
| CloudFormation stack updates | Completed |
| CloudFormation stack cleanup | Completed |
| Nested CloudFormation template preparation | Completed |
| Nested template storage in Amazon S3 | Completed |
| Parent and nested stack deployment using AWS CLI | Completed |
| VPC and subnet provisioning | Completed |
| Route table verification | Completed |
| Nested stack resource cleanup | Completed |
| Elastic Beanstalk application deployment | Completed |
| Elastic Beanstalk deployment troubleshooting | Completed |
| EC2 instance health verification | Completed |
| SSM Parameter Store concepts | Reviewed |
| AWS Config compliance rule configuration | Completed |
| IAM automation role configuration | Completed |
| SSM automated remediation | Completed |
| AWS Secrets Manager exercise | Completed — learner reported |
| AWS RAM concepts | Reviewed |
| Cross-account subnet sharing | Not Implemented — Environment Limitation |
| AWS resource lifecycle management and cleanup | Completed |
| Final project validation | Completed |

---

# Implementation 01 — AWS CloudFormation Stack Creation and Updates

## Objective

Deploy AWS infrastructure using declarative YAML templates and demonstrate controlled infrastructure updates using CloudFormation change sets.

## Architecture Diagram

```mermaid
flowchart TD
    A["Administrator"] --> B["CloudFormation YAML Template"]
    B --> C["AWS CloudFormation Stack"]
    C --> D["Amazon EC2 Instance"]
    C --> E["EC2 Security Group"]
    C --> F["Amazon EBS Volume"]
    C --> G["Amazon S3 Bucket"]
    E --> D
    F --> D
    H["CloudFormation Change Sets"] --> C
```

## Infrastructure Configuration

| Resource | Configuration |
|---|---|
| AWS Region | us-east-2 |
| EC2 Instance Type | t3.micro |
| Security Group Protocol | TCP |
| Security Group Port | 22 — SSH |
| Root EBS Volume | 8 GiB |
| Additional EBS Volume | 10 GiB |
| Additional Device | /dev/sdf |
| Template Format | YAML |
| Object Storage | Amazon S3 |

## Deployment Process

### 1. Create the Initial CloudFormation Template

Prepared a YAML template defining an Amazon EC2 instance and an associated security group.

![Initial EC2 and Security Group Template](images/01-cloudformation-stacks/01-ec2-security-group-template.png)

### 2. Deploy the CloudFormation Stack

Uploaded the template to AWS CloudFormation and monitored stack creation events.

Verified that the stack reached the `CREATE_COMPLETE` status.

![CloudFormation Stack Creation Complete](images/01-cloudformation-stacks/02-stack-create-complete.png)

### 3. Verify the EC2 Instance and Security Group

Verified the provisioned EC2 instance and its associated security group through the Amazon EC2 console.

![EC2 and Security Group Verification](images/01-cloudformation-stacks/03-ec2-security-group-verification.png)

### 4. Update the Template to Include an EBS Volume

Modified the initial template to include an additional 10 GiB EBS volume and a volume attachment resource.

The original EC2 instance and security group definitions were retained.

![EBS Volume CloudFormation Template](images/01-cloudformation-stacks/04-ebs-volume-template.png)

### 5. Create a CloudFormation Change Set

Uploaded the updated YAML template to create a standard change set.

![EBS Change Set Upload](images/01-cloudformation-stacks/05-ebs-change-set-upload.png)

### 6. Review the Proposed Infrastructure Changes

Reviewed the proposed resource changes before execution.

The change set identified the new EBS volume and volume attachment resources.

![EBS Change Set Resource Preview](images/01-cloudformation-stacks/06-ebs-change-set-resource-preview.png)

### 7. Execute the CloudFormation Change Set

Executed the change set and monitored the stack update process.

![CloudFormation Stack Update in Progress](images/01-cloudformation-stacks/07-stack-update-in-progress.png)

### 8. Verify the EBS Volume Attachment

Confirmed that the additional EBS volume was attached to the existing EC2 instance.

Verified the EC2 instance health checks and storage configuration.

![EBS Volume Attachment Verification](images/01-cloudformation-stacks/08-ebs-attachment-verification.png)

### 9. Prepare the S3 Bucket Template Update

Prepared an additional infrastructure update to introduce an Amazon S3 bucket into the existing CloudFormation stack.

![Initial S3 Template](images/01-cloudformation-stacks/09-s3-template-initial.png)

### 10. Create the S3 Bucket Change Set

Uploaded the revised CloudFormation template.

![S3 Change Set Upload](images/01-cloudformation-stacks/10-s3-change-set-upload.png)

### 11. Review the S3 Bucket Resource Change

Reviewed the change set and confirmed that the proposed modification was the addition of an Amazon S3 bucket.

![S3 Change Set Resource Preview](images/01-cloudformation-stacks/11-s3-change-set-resource-preview.png)

### 12. Review the Updated Infrastructure Template

Verified that the template retained the previous EC2, security group, EBS volume, and volume attachment resources while introducing the S3 bucket resource.

![Updated CloudFormation Template](images/01-cloudformation-stacks/12-s3-template-updated.png)

### 13. Verify Amazon S3 Bucket Creation

Confirmed that the S3 bucket was successfully provisioned through CloudFormation.

![S3 Bucket Verification](images/01-cloudformation-stacks/13-s3-bucket-verification.png)

### 14. Validate the Final Stack Update

Confirmed that the CloudFormation stack reached the `UPDATE_COMPLETE` status.

![CloudFormation Stack Update Complete](images/01-cloudformation-stacks/14-stack-update-complete.png)

## Validation Results

| Validation | Result |
|---|---|
| Initial stack creation | Successful |
| EC2 provisioning | Successful |
| Security group creation | Successful |
| Change set creation and execution | Successful |
| Additional EBS volume attachment | Successful |
| EC2 instance health checks | Passed |
| S3 bucket creation | Successful |
| Final stack update | Successful |
| Stack and associated resource cleanup | Confirmed |

## Implementation Outcome

Successfully demonstrated declarative infrastructure provisioning, infrastructure updates, resource dependency management, and change review using AWS CloudFormation.

---

# Implementation 02 — Nested CloudFormation Stack Deployment

## Objective

Demonstrate modular infrastructure provisioning by deploying a parent CloudFormation stack containing three nested stacks using the AWS CLI.

## Architecture Diagram

```mermaid
flowchart TD
    A["AWS CloudShell / AWS CLI"] --> B["Parent Stack: NestedStackExample"]
    S3["Amazon S3: Nested YAML Templates"] --> B
    B --> C["VPC Nested Stack"]
    B --> D["Subnet 1 Nested Stack"]
    B --> E["Subnet 2 Nested Stack"]

    subgraph Network["Amazon VPC: 10.0.0.0/16"]
        F["NestedStackVPC"]
        G["Subnet 1: 10.0.1.0/24"]
        H["Subnet 2: 10.0.2.0/24"]
        I["Main Route Table"]
        F --> G
        F --> H
        F --> I
    end

    C --> F
    D --> G
    E --> H
    C -. "VPC ID output" .-> D
    C -. "VPC ID output" .-> E
```

## Template Organization

| Template | Purpose |
|---|---|
| main.yaml | Parent stack and nested stack references |
| vpc.yaml | VPC provisioning |
| subnet1.yaml | First subnet provisioning |
| subnet2.yaml | Second subnet provisioning |

## Network Configuration

| Resource | Configuration |
|---|---|
| AWS Region | us-east-2 |
| VPC Name | NestedStackVPC |
| VPC CIDR | 10.0.0.0/16 |
| Subnet 1 | 10.0.1.0/24 |
| Subnet 2 | 10.0.2.0/24 |
| DNS Resolution | Enabled |
| DNS Hostnames | Enabled |
| Route Table | Main VPC route table |
| Parent Stacks | 1 |
| Nested Stacks | 3 |

## Deployment Process

### 1. Upload Nested CloudFormation Templates

Created the VPC and subnet templates and uploaded them to Amazon S3.

![Nested Templates Stored in Amazon S3](images/02-cloudformation-nested-stacks/01-nested-template-objects-in-s3.png)

### 2. Deploy the Parent CloudFormation Stack

Configured the parent template to reference the nested templates using the `AWS::CloudFormation::Stack` resource type.

Executed the stack deployment using AWS CLI.

```bash
aws cloudformation create-stack \
  --stack-name NestedStackExample \
  --template-body file://main.yaml
```

The command shown above is a simplified deployment example.

Verified successful creation of the parent stack and all three nested stacks.

![Nested Stack Creation Complete](images/02-cloudformation-nested-stacks/02-nested-stack-create-complete.png)

### 3. Verify VPC Provisioning

Confirmed that the VPC was successfully created with the intended CIDR configuration.

![Nested VPC Verification](images/02-cloudformation-nested-stacks/03-nested-vpc-verification.png)

### 4. Verify Subnet Provisioning

Confirmed that both subnets were created within the intended VPC.

![Nested Subnet Verification](images/02-cloudformation-nested-stacks/04-nested-subnet-verification.png)

### 5. Verify the VPC Route Table

Confirmed the presence of the main route table associated with the provisioned VPC.

![Nested Route Table Verification](images/02-cloudformation-nested-stacks/05-nested-route-table-verification.png)

### 6. Review the AWS CLI Deployment

Verified template preparation, Amazon S3 uploads, and CloudFormation stack creation through AWS CloudShell.

![AWS CLI Nested Stack Deployment](images/02-cloudformation-nested-stacks/06-aws-cli-nested-stack-deployment.png)

### 7. Delete the Parent Stack

Initiated stack deletion using AWS CLI.

```bash
aws cloudformation delete-stack \
  --stack-name NestedStackExample
```

Verified resource cleanup following completion of the exercise.

![AWS CLI Nested Stack Cleanup](images/02-cloudformation-nested-stacks/07-aws-cli-nested-stack-cleanup.png)

## Validation Results

| Validation | Result |
|---|---|
| Nested template preparation | Successful |
| Amazon S3 template uploads | Successful |
| Parent stack deployment | Successful |
| VPC nested stack deployment | Successful |
| Subnet 1 nested stack deployment | Successful |
| Subnet 2 nested stack deployment | Successful |
| VPC and subnet verification | Successful |
| Route table verification | Successful |
| Resource cleanup | Confirmed |

## Implementation Outcome

Successfully demonstrated modular infrastructure deployment, nested stack dependencies, parameter and output usage, centralized template storage, and command-line infrastructure automation.

---

# Implementation 03 — Application Deployment Using AWS Elastic Beanstalk

## Objective

Explore Platform as a Service by deploying a sample Node.js application using AWS Elastic Beanstalk.

## Architecture Diagram

```mermaid
flowchart TD
    A["Administrator"] --> B["AWS Elastic Beanstalk"]
    B --> C["Node.js Application Version"]
    B --> D["Single-Instance Environment"]
    B --> E["IAM Service Role"]
    D --> F["Amazon EC2"]
    D --> G["EC2 Security Group"]
    D --> H["IAM Instance Profile"]
    U["Web Browser"] --> I["Application Environment URL"]
    I --> F
    G --> F
    H --> F
```

## Environment Configuration

| Component | Configuration |
|---|---|
| Deployment Service | AWS Elastic Beanstalk |
| Application Platform | Node.js |
| Application Source | Sample application |
| Environment Type | Single instance |
| Compute Service | Amazon EC2 |
| Networking | Amazon VPC |
| Access Management | IAM service role and instance profile |
| Application Access | Environment URL |

## Deployment Process

- Configured the Elastic Beanstalk application.
- Selected the Node.js application platform.
- Configured a single-instance environment.
- Reviewed IAM service role and instance profile requirements.
- Configured networking and security settings.
- Initiated application deployment.
- Investigated environment creation errors.
- Verified EC2 instance health.
- Confirmed application accessibility through the environment URL.

## Deployment Troubleshooting

Environment creation generated errors during the initial deployment process.

The environment events and associated EC2 infrastructure were reviewed as part of the troubleshooting process.

![Elastic Beanstalk Environment Errors](images/03-elastic-beanstalk/01-elastic-beanstalk-environment-errors.png)

## EC2 Instance Health Verification

Verified the underlying EC2 instance health checks.

![Elastic Beanstalk EC2 Instance Health Checks](images/03-elastic-beanstalk/02-ec2-instance-health-checks.png)

## Validation Results

| Validation | Result |
|---|---|
| Application configuration | Completed |
| Single-instance environment configuration | Completed |
| Deployment troubleshooting | Performed |
| EC2 instance health verification | Passed |
| Application URL accessibility | Successful — learner verified |
| Application browser screenshot | Not included in evidence |
| Environment cleanup verification | Confirmed |

## Implementation Outcome

Demonstrated managed application deployment, infrastructure abstraction, environment configuration, and practical deployment troubleshooting using AWS Elastic Beanstalk.

The exercise used a single-instance environment rather than a production-grade highly available deployment.

---

# Implementation 04 — AWS Config and SSM Automated Remediation

## Objective

Evaluate resource compliance and automate corrective actions for noncompliant security group configurations using AWS Config and AWS Systems Manager Automation.

## Architecture Diagram

```mermaid
flowchart TD
    A["EC2 Security Group"] --> B["AWS Config"]
    B --> C["Managed Compliance Rule"]
    C --> D{"Configuration Compliant?"}
    D -->|Yes| E["Compliant Resource"]
    D -->|No| F["Remediation Action"]
    F --> G["AWS Systems Manager Automation"]
    H["IAM Automation Role"] --> G
    G --> I["Revoke Noncompliant Ingress Rule"]
    I --> A
    A --> B
```

## Implementation Configuration

| Component | Purpose |
|---|---|
| AWS Config | Evaluate resource configuration compliance |
| Managed Rule | Identify unrestricted inbound access outside the exercise's allowed ports |
| AWS Systems Manager Automation | Execute corrective actions |
| IAM Automation Role | Authorize automation operations |
| IAM Inline Policy | Define required automation permissions |
| EC2 Security Group | Resource evaluated for compliance |
| Remediation Action | Remove noncompliant ingress permissions |

## Deployment Process

### 1. Create the IAM Automation Role

Created an IAM role to support AWS Systems Manager Automation.

![IAM Automation Role Created](images/04-config-ssm-remediation/01-iam-automation-role-created.png)

### 2. Review the Inline IAM Policy

Reviewed the permissions required for the automation workflow.

![Automation Inline Policy Review](images/04-config-ssm-remediation/02-inline-policy-review.png)

### 3. Verify Automation Role Permissions

Verified that the required policies were associated with the IAM automation role.

![IAM Automation Role Permissions](images/04-config-ssm-remediation/03-iam-role-permissions.png)

### 4. Configure the AWS Config Managed Rule

Selected a managed compliance rule to evaluate unrestricted inbound security group rules.

![AWS Config Managed Rule](images/04-config-ssm-remediation/04-config-managed-rule-selected.png)

### 5. Configure Automated Remediation

Configured a remediation action using AWS Systems Manager Automation and the associated IAM role.

![AWS Config Remediation Details](images/04-config-ssm-remediation/05-config-remediation-details.png)

### 6. Verify Security Group Remediation

Reviewed the security group's inbound rules following execution of the remediation process.

Confirmed that the noncompliant ingress rule was removed.

![Security Group Inbound Rules](images/04-config-ssm-remediation/06-security-group-inbound-rules.png)

## Validation Results

| Validation | Result |
|---|---|
| IAM automation role creation | Successful |
| Automation permission configuration | Successful |
| AWS Config managed rule selection | Successful |
| Remediation action configuration | Successful |
| Noncompliant ingress removal | Successful |
| Final security group verification | Successful |

## Implementation Outcome

Successfully demonstrated how AWS Config and AWS Systems Manager can work together to identify configuration noncompliance and execute automated remediation.

This implementation illustrates the importance of continuous compliance monitoring and automated operational controls.

---

# Implementation 05 — AWS Secrets Manager

## Objective

Explore secure storage and management of sensitive application credentials using AWS Secrets Manager.

## Concepts Covered

- Centralized secrets management.
- Encryption of sensitive credentials.
- IAM-based access control.
- Secret retrieval.
- Secret version management.
- Automatic rotation capabilities.
- Differences between AWS Secrets Manager and SSM Parameter Store.

## Implementation Outcome

The AWS Secrets Manager exercise was completed as reported by the learner.

No Secrets Manager screenshots are included in the current evidence collection.

Automatic credential rotation is documented as a reviewed service capability rather than a verified implementation.

---

# Additional Deployment and Management Services

## AWS Systems Manager Parameter Store

Reviewed centralized storage of configuration values and sensitive parameters.

| Feature | Purpose |
|---|---|
| String | Plaintext configuration values |
| StringList | Multiple configuration values |
| SecureString | Encrypted sensitive configuration values |
| Hierarchical Parameters | Organized application configuration |
| IAM Integration | Controlled parameter access |

## Parameter Store vs. Secrets Manager

| Feature | Parameter Store | Secrets Manager |
|---|---|---|
| Application configuration | Supported | Supported |
| Encrypted sensitive values | Supported | Supported |
| Built-in credential rotation | Not built in | Supported |
| Typical use case | Configuration and parameters | Sensitive application credentials |

## AWS Resource Access Manager

Reviewed how AWS Resource Access Manager supports sharing eligible AWS resources across AWS accounts.

Concepts covered include:

- Resource owners and participants.
- Resource shares.
- AWS Organizations integration.
- Shared VPC subnets.
- Centralized infrastructure management.
- Separation of resource ownership.

### Implementation Limitation

The cross-account subnet-sharing exercise was not performed because the available AWS learning environment consisted of a single AWS account.

The exercise required multiple AWS accounts to demonstrate resource sharing and participant access.

This implementation is therefore excluded from the completed hands-on deployments.

---

## 🔐 Security Considerations

The following security considerations were identified during the project:

- Apply the principle of least privilege to IAM policies and automation roles.
- Review CloudFormation change sets before executing infrastructure updates.
- Restrict SSH access to trusted source addresses instead of allowing unrestricted internet access.
- Use AWS Systems Manager Session Manager where appropriate.
- Enable encryption for EBS volumes containing sensitive information.
- Maintain appropriate S3 public access restrictions.
- Store sensitive credentials using AWS Secrets Manager or encrypted parameters.
- Avoid storing credentials directly in infrastructure templates.
- Evaluate resource compliance continuously using AWS Config.
- Review automated remediation permissions before enabling corrective actions.
- Remove unused AWS resources following implementation exercises.

The unrestricted SSH rule and unencrypted EBS volumes observed during the CloudFormation exercise were laboratory configurations and are not recommended production security practices.

All portfolio screenshots have been sanitized to reduce exposure of account-specific and identifying information.

---

## 💰 Cost Management and Resource Lifecycle

Cost management was considered throughout the project.

The following practices were applied or identified:

- Use appropriately sized compute resources.
- Select single-instance environments for short-duration application exercises.
- Delete CloudFormation stacks after validation.
- Remove temporary Amazon S3 template storage.
- Remove associated EC2 and EBS resources.
- Review AWS Config and other service configurations for unnecessary recurring usage.
- Avoid maintaining unused application environments.
- Confirm cleanup through the relevant AWS service consoles.

All temporary AWS resources associated with the completed hands-on implementations were removed following successful deployment, testing, and validation.

Resource cleanup was confirmed for AWS CloudFormation, Amazon EC2, Amazon EBS, Amazon S3, Amazon VPC, AWS Elastic Beanstalk, AWS Config, AWS Systems Manager Automation, temporary IAM roles, and AWS Secrets Manager.

---

## 🧪 Troubleshooting and Lessons Learned

| Scenario | Resolution or Learning Outcome |
|---|---|
| Infrastructure changes required after deployment | Updated CloudFormation templates and reviewed change sets |
| Additional block storage required | Added EBS volume and attachment resources |
| Modular infrastructure deployment required | Used parent and nested CloudFormation stacks |
| Invalid S3 CLI argument | Corrected the destination to use the s3:// URI format |
| Elastic Beanstalk environment errors | Investigated deployment events and verified the underlying EC2 instance |
| Noncompliant security group rules | Configured AWS Config and SSM automated remediation |
| Cross-account lab restrictions | Documented limitations rather than claiming unsupported implementation |

---

## 🏛️ AWS Well-Architected Framework Alignment

| Pillar | Project Alignment |
|---|---|
| Operational Excellence | Infrastructure automation, change management, and remediation |
| Security | IAM roles, compliance monitoring, security groups, and secrets management |
| Reliability | Repeatable deployments and controlled infrastructure updates |
| Performance Efficiency | Managed application environments and modular infrastructure |
| Cost Optimization | Resource cleanup and appropriate laboratory resource sizing |
| Sustainability | Removal of unnecessary resources and efficient infrastructure utilization |

---

## 📚 AWS Certification Alignment

This project reinforces the following AWS Certified Solutions Architect – Associate (SAA-C03) concepts:

- Infrastructure as Code.
- CloudFormation stacks and change sets.
- Nested CloudFormation stacks.
- Infrastructure deployment automation.
- Managed application deployment.
- IAM service roles.
- Configuration management.
- Automated compliance remediation.
- Secure credential management.
- Cross-account resource sharing.
- Infrastructure security and cost optimization.

---

## 📁 Repository Structure

```text
11-deployment-management-architecture/
├── README.md
└── images/
    ├── EVIDENCE-INDEX.md
    ├── 01-cloudformation-stacks/
    ├── 02-cloudformation-nested-stacks/
    ├── 03-elastic-beanstalk/
    └── 04-config-ssm-remediation/
```

The repository includes 29 sanitized implementation screenshots organized by implementation.

[View Screenshot Evidence Index](images/EVIDENCE-INDEX.md)

---

## ✅ Project Conclusion

This project demonstrates practical experience with AWS infrastructure provisioning, application deployment, configuration management, and automated security remediation.

The implementations illustrate how AWS managed services and Infrastructure as Code can improve deployment consistency, reduce manual administrative tasks, and support secure cloud infrastructure operations.

The project also documents troubleshooting experiences and learning-environment limitations to maintain an accurate representation of completed implementations.

---

## 👤 Author

**Isaac Mendez**

IT Operations Professional | Aspiring AWS Cloud Engineer | Infrastructure Automation

Bachelor of Science in Cloud and Network Engineering — AWS Track

Western Governors University (WGU)

GitHub: https://github.com/imendez1

---

[Return to AWS Cloud Architecture Portfolio](../../README.md)