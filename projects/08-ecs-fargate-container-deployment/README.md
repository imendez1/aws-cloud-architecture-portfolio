
# Project 08 — AWS Container Deployment with ECS and Fargate

## 1. Project Overview

This project demonstrates the deployment and management of a containerized web application using Amazon Elastic Container Service (ECS) and AWS Fargate.

The implementation focuses on deploying an Nginx container without provisioning or managing underlying EC2 instances, configuring container resource requirements, validating application connectivity, and managing container workloads through an ECS service.

This project provides practical experience with container orchestration, serverless compute, container networking, application availability, and AWS resource lifecycle management.

---

## 2. Project Status

| Attribute | Details |
|---|---|
| Project Number | 08 |
| Category | Containerization and Serverless Compute |
| Completion Date | December 10, 2026 |
| Implementation Status | Completed |
| Application Validation | Completed |
| Resource Cleanup | Completed |
| AWS Region | us-east-2 (Ohio) |

---

## 3. Project Objectives

- Create an Amazon ECS cluster using AWS Fargate.
- Configure an ECS task definition.
- Deploy a containerized Nginx web application.
- Configure container CPU and memory requirements.
- Configure container logging through Amazon CloudWatch.
- Understand container networking and public IP assignment.
- Validate application connectivity through a web browser.
- Configure an ECS service to maintain a desired task count.
- Understand the relationship between ECS clusters, services, tasks, and task definitions.
- Remove temporary AWS resources following implementation.

---

## 4. Lab Environment

| Component | Technology |
|---|---|
| Cloud Provider | Amazon Web Services |
| AWS Account | AWS Free Tier |
| AWS Region | us-east-2 (Ohio) |
| Operating Environment | Windows |
| Management Interface | AWS Management Console |
| Container Orchestration | Amazon ECS |
| Compute Platform | AWS Fargate |
| Container Image | Nginx |
| Application Protocol | HTTP |
| Monitoring and Logging | Amazon CloudWatch |
| Documentation | Visual Studio Code and Markdown |
| Version Control | Git and GitHub |

---

## 5. AWS Services and Technologies

| Service or Technology | Purpose |
|---|---|
| Amazon ECS | Container orchestration and workload management |
| AWS Fargate | Serverless compute capacity for containers |
| Amazon VPC | Network connectivity and isolation |
| Elastic Network Interface | Task-level network connectivity |
| Security Groups | Network traffic access control |
| AWS IAM | Permissions for AWS services and workloads |
| Amazon CloudWatch Logs | Centralized container logging |
| Docker | Container image technology |
| Nginx | Containerized web server |

---

## 6. Solution Architecture

The following diagrams represent the logical architecture and deployment workflow used during the hands-on exercise. Resource identifiers and network configurations are illustrative.

### 6.1 Container Deployment Architecture

```mermaid
flowchart TD
    User[Web Browser]

    subgraph AWS["AWS Region - us-east-2"]
        subgraph VPC["Amazon VPC"]
            subgraph Cluster["Amazon ECS Cluster"]
                Service["ECS Service - Desired Count: 2"]

                subgraph Task1["Fargate Task 1"]
                    Nginx1["Nginx Container"]
                    ENI1["Task Network Interface"]
                    ENI1 --> Nginx1
                end

                subgraph Task2["Fargate Task 2"]
                    Nginx2["Nginx Container"]
                    ENI2["Task Network Interface"]
                    ENI2 --> Nginx2
                end

                Service -.-> Task1
                Service -.-> Task2
            end
        end

        Definition["ECS Task Definition"]
        Logs["Amazon CloudWatch Logs"]
    end

    Registry["Container Image Registry"]

    Definition -.-> Service
    Registry -->|Container Image| Task1
    Registry -->|Container Image| Task2
    User -->|HTTP Port 80| ENI1
    User -->|HTTP Port 80| ENI2
    Nginx1 -->|Container Logs| Logs
    Nginx2 -->|Container Logs| Logs
```

This architecture illustrates direct task connectivity for demonstration purposes. An Application Load Balancer was not implemented as part of this project.

### 6.2 ECS Component Relationships

```mermaid
flowchart TD
    Image["Nginx Container Image"]
    Definition["ECS Task Definition"]
    Cluster["ECS Cluster"]
    Service["ECS Service"]
    Task1["Running Task 1"]
    Task2["Running Task 2"]
    Fargate["AWS Fargate Compute"]

    Image --> Definition
    Cluster --> Service
    Definition --> Service
    Service --> Task1
    Service --> Task2
    Fargate -.-> Task1
    Fargate -.-> Task2
```

The ECS task definition describes the application configuration, while the ECS service maintains the desired number of running tasks.

AWS Fargate provides the underlying compute resources without requiring customer-managed EC2 instances.

---

## 7. Practical Implementation

### 7.1 Create an Amazon ECS Cluster

An Amazon ECS cluster was created to provide a logical environment for deploying and managing container workloads.

AWS Fargate was selected as the compute platform to eliminate the requirement to provision and maintain EC2 container instances.

Key concepts demonstrated:

- ECS cluster creation.
- Serverless container infrastructure.
- Container workload organization.
- Separation of application management from infrastructure management.

### 7.2 Configure an ECS Task Definition

An ECS task definition was configured to define the requirements for running the Nginx container.

The task definition included the following configuration categories:

| Configuration | Purpose |
|---|---|
| Container Image | Nginx web server |
| Compute Compatibility | AWS Fargate |
| CPU | Container workload processing requirements |
| Memory | Container workload memory requirements |
| Network Mode | awsvpc |
| Container Port | HTTP port 80 |
| Logging | Amazon CloudWatch Logs |
| Execution Permissions | Permissions required to launch and support the container |

The task definition acts as a reusable blueprint for deploying container workloads.

Exact CPU and memory allocation values are not reproduced in this documentation.

### 7.3 Launch a Standalone Fargate Task

A standalone ECS task was launched using the configured task definition.

AWS Fargate provided the required compute resources and ECS managed the container deployment.

The task received network connectivity through an Elastic Network Interface, allowing the web application to be accessed through its assigned public IP address during the demonstration.

```mermaid
flowchart LR
    Browser["Web Browser"]
    PublicIP["Task Public IP"]
    SG["Security Group"]
    ENI["Task ENI"]
    Container["Nginx Container"]

    Browser -->|HTTP Port 80| PublicIP
    PublicIP --> SG
    SG --> ENI
    ENI --> Container
```

Key concepts demonstrated:

- Standalone ECS task deployment.
- Fargate compute provisioning.
- Task-level networking.
- Public application connectivity.
- Security group traffic control.

### 7.4 Validate Application Connectivity

The deployed Nginx web application was accessed through a web browser using the task's assigned public IP address.

The successful application response demonstrated that the container was running and accessible through the configured network path.

Representative validation workflow:

```mermaid
sequenceDiagram
    participant User as Web Browser
    participant Network as AWS Task Network
    participant Task as Fargate Task
    participant Nginx as Nginx Container

    User->>Network: HTTP request
    Network->>Task: Forward permitted traffic
    Task->>Nginx: Deliver request to port 80
    Nginx-->>Task: Return web page
    Task-->>Network: HTTP response
    Network-->>User: Display Nginx welcome page
```

Application validation confirmed:

- Successful container deployment.
- Functional application networking.
- HTTP application accessibility.
- Successful web server response.

### 7.5 Configure an ECS Service

An ECS service was configured using the existing task definition.

The service was configured with a desired task count of two, demonstrating how Amazon ECS manages long-running container workloads.

Unlike a standalone task, an ECS service continuously works to maintain its configured desired task count.

```mermaid
flowchart TD
    Service["ECS Service"]
    Desired["Desired Task Count: 2"]
    Task1["Running Task 1"]
    Task2["Running Task 2"]
    Failure["Task Failure"]
    Replacement["Replacement Task"]

    Service --> Desired
    Desired --> Task1
    Desired --> Task2
    Task2 -.-> Failure
    Failure -.-> Service
    Service -.-> Replacement
```

The replacement workflow illustrates standard ECS service behavior. A deliberate task failure simulation was not performed as part of this project.

Key concepts demonstrated:

- ECS service configuration.
- Desired task count management.
- Long-running container orchestration.
- Service-managed workload deployment.
- Separation of task definitions from running tasks.

### 7.6 Container Logging

The task definition included CloudWatch logging configuration for centralized container log collection.

```mermaid
flowchart LR
    Container["Nginx Container"]
    Driver["awslogs Log Driver"]
    Group["CloudWatch Log Group"]
    Stream["Log Stream"]
    Admin["Administrator"]

    Container --> Driver
    Driver --> Group
    Group --> Stream
    Admin -->|Review Logs| Stream
```

Centralized logging supports application troubleshooting, operational visibility, and container workload monitoring.

---

## 8. Container Deployment Workflow

```mermaid
flowchart TD
    Start["Start"]
    Cluster["Create ECS Cluster"]
    Definition["Configure Task Definition"]
    Task["Launch Standalone Fargate Task"]
    Network["Review Task Network Connectivity"]
    Validate["Validate Nginx Web Application"]
    Service["Configure ECS Service"]
    Count["Set Desired Task Count"]
    Cleanup["Remove Lab Resources"]
    End["Implementation Complete"]

    Start --> Cluster
    Cluster --> Definition
    Definition --> Task
    Task --> Network
    Network --> Validate
    Validate --> Service
    Service --> Count
    Count --> Cleanup
    Cleanup --> End
```

---

## 9. ECS Deployment Model Comparison

| Feature | ECS on EC2 | ECS on Fargate |
|---|---|---|
| Infrastructure Management | Customer managed | AWS managed |
| Host Provisioning | Required | Not required |
| Host OS Maintenance | Customer responsibility | AWS responsibility |
| Container Orchestration | Amazon ECS | Amazon ECS |
| Compute Billing | EC2 infrastructure | Requested task resources and runtime |
| Networking | Multiple network modes | awsvpc |
| Operational Overhead | Generally higher | Generally lower |
| Host-Level Customization | Greater control | Limited host access |

AWS Fargate was selected for this implementation because it simplifies container deployment and reduces infrastructure management responsibilities.

The most cost-effective compute model depends on workload characteristics, utilization, and operational requirements.

---

## 10. ECS Task and Service Comparison

| Component | Description |
|---|---|
| Task Definition | Reusable blueprint containing container configuration |
| Standalone Task | Independently launched instance of a task definition |
| ECS Service | Maintains a desired number of running tasks |
| ECS Cluster | Logical environment for organizing workloads |
| AWS Fargate | Provides serverless container compute capacity |

Standalone tasks are suitable for individual workloads and finite processing jobs.

ECS services are suitable for applications that must remain continuously available.

---

## 11. Security Considerations

### 11.1 Network Security

Security groups provide network-level access control for ECS tasks using awsvpc networking.

The demonstration used public application connectivity for validation.

Recommended production practices include:

- Deploy application tasks in private subnets.
- Restrict inbound traffic to required sources.
- Avoid unnecessary public IP assignments.
- Use an Application Load Balancer for public-facing applications.
- Implement HTTPS for encrypted client connectivity.
- Apply least-privilege security group rules.

### 11.2 IAM Security

Amazon ECS supports separate IAM roles for container execution and application-level permissions.

| IAM Role | Responsibility |
|---|---|
| Task Execution Role | Allows ECS to perform required container startup and logging operations |
| Task Role | Grants AWS permissions to application code running inside containers |

Recommended practices include:

- Apply least-privilege IAM permissions.
- Separate application permissions from execution permissions.
- Avoid embedding AWS credentials inside container images.
- Use IAM roles for temporary AWS credentials.
- Store sensitive application configuration securely.

### 11.3 Container Image Security

Recommended production practices include:

- Use trusted container images.
- Scan images for known vulnerabilities.
- Maintain updated container dependencies.
- Use controlled image versions or immutable image references.
- Remove obsolete or unsupported images.

These recommendations describe production security considerations and are not additional completed hands-on implementations.

---

## 12. Production Architecture Considerations

The following architecture represents a potential production enhancement to the completed lab.

```mermaid
flowchart TD
    User["Application Users"]
    DNS["Amazon Route 53"]

    subgraph VPC["Amazon VPC"]
        subgraph Public["Public Subnets"]
            ALB["Application Load Balancer"]
        end

        subgraph Private["Private Subnets"]
            subgraph AZ1["Availability Zone A"]
                Task1["Fargate Task 1"]
            end

            subgraph AZ2["Availability Zone B"]
                Task2["Fargate Task 2"]
            end
        end
    end

    Registry["Amazon ECR"]
    Logs["Amazon CloudWatch"]
    Scaling["ECS Service Auto Scaling"]
    ACM["AWS Certificate Manager"]

    User --> DNS
    DNS -->|HTTPS| ALB
    ACM -.-> ALB
    ALB --> Task1
    ALB --> Task2
    Registry --> Task1
    Registry --> Task2
    Task1 --> Logs
    Task2 --> Logs
    Logs -.-> Scaling
    Scaling -.-> Task1
    Scaling -.-> Task2
```

Potential production enhancements:

| Enhancement | Benefit |
|---|---|
| Application Load Balancer | Distributes application traffic |
| Private Subnets | Reduces direct public exposure |
| Multi-AZ Deployment | Improves workload resilience |
| ECS Service Auto Scaling | Adjusts task capacity based on demand |
| Amazon ECR | Provides managed container image storage |
| Image Vulnerability Scanning | Identifies known container vulnerabilities |
| AWS Certificate Manager | Supports encrypted HTTPS connectivity |
| CloudWatch Container Insights | Improves container observability |
| AWS Secrets Manager | Protects sensitive application configuration |
| Infrastructure as Code | Enables repeatable deployments |

These enhancements are conceptual recommendations. They were not deployed during this hands-on exercise.

---

## 13. AWS Well-Architected Framework Alignment

| Pillar | Project Alignment and Considerations |
|---|---|
| Operational Excellence | Managed container orchestration and centralized logging |
| Security | Task networking, security groups, and IAM role separation |
| Reliability | ECS service desired-state management |
| Performance Efficiency | Configurable container CPU and memory requirements |
| Cost Optimization | Serverless compute and removal of temporary resources |
| Sustainability | Resource allocation based on workload requirements |

The project introduces these architectural principles without representing a fully production-ready or formally assessed Well-Architected workload.

---

## 14. Skills Demonstrated

- Amazon Elastic Container Service
- AWS Fargate
- Container orchestration
- Containerized application deployment
- Docker container image utilization
- Nginx web server deployment
- ECS cluster configuration
- ECS task definition configuration
- Standalone ECS task deployment
- ECS service configuration
- Desired task count management
- Container CPU and memory configuration
- Container networking
- Elastic Network Interfaces
- Security group configuration
- HTTP application validation
- CloudWatch logging configuration
- Serverless compute architecture
- AWS resource lifecycle management
- Technical architecture documentation
- Git and GitHub version control

---

## 15. Resource Cleanup

Following completion of the hands-on exercise, temporary AWS resources were deleted to avoid unnecessary resource consumption and potential charges.

The cleanup process focused on removing the ECS service, running tasks, cluster, and associated temporary lab resources as applicable.

Resource cleanup was completed on December 10, 2026.

---

## 16. Project Results

| Objective | Result |
|---|---|
| ECS Cluster Creation | Completed |
| Fargate Task Definition Configuration | Completed |
| Nginx Container Deployment | Completed |
| Container Networking | Completed |
| Application Connectivity Validation | Completed |
| ECS Service Configuration | Completed |
| CloudWatch Logging Configuration | Completed |
| AWS Resource Cleanup | Completed |

The project successfully demonstrated the deployment of a containerized web application using Amazon ECS and AWS Fargate.

The implementation provided practical experience with serverless container compute, task definitions, container networking, application validation, and ECS service management.

---

## 17. AWS Certification Alignment

This project supports preparation for the AWS Certified Solutions Architect - Associate (SAA-C03) certification.

Relevant architectural concepts include:

- Selecting appropriate container compute services.
- Designing scalable containerized applications.
- Reducing infrastructure management responsibilities.
- Understanding container networking and access control.
- Applying IAM security principles.
- Understanding application availability through managed services.
- Selecting cost-effective compute architectures.
- Managing cloud resource lifecycles.

---

## 18. References

- [Amazon ECS Documentation](https://docs.aws.amazon.com/ecs/)
- [Amazon ECS Developer Guide](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/Welcome.html)
- [AWS Fargate](https://aws.amazon.com/fargate/)
- [Amazon ECS Task Definitions](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/task_definitions.html)
- [Amazon ECS Services](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/ecs_services.html)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [Docker Documentation](https://docs.docker.com/)
- [Nginx Documentation](https://nginx.org/en/docs/)

---

## 19. Author

**Isaac Mendez**

AWS Cloud Architecture Portfolio

- [GitHub Profile](https://github.com/imendez1)
- [AWS Cloud Architecture Portfolio](https://github.com/imendez1/aws-cloud-architecture-portfolio)

---

[Return to Main Portfolio](../../README.md)