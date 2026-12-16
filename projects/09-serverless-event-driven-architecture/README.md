
# Project 09 – AWS Serverless Applications and Event-Driven Architecture

## Overview

This project explores serverless computing, event-driven architecture, workflow orchestration, and infrastructure automation using Amazon Web Services (AWS).

The project combines successfully completed AWS hands-on exercises with independently developed implementations that extend the original learning objectives through improved validation, error handling, application design, and automated testing.

Three primary implementations are included:

1. AWS Lambda-based EC2 instance resizing automation.
2. AWS Step Functions IT service request processing workflow.
3. Serverless calculator application using Amazon S3, Amazon API Gateway, and AWS Lambda.

The original hands-on exercises were performed in AWS. The independently developed implementations were subsequently created and validated locally to demonstrate additional software development and cloud automation capabilities.

---

## Project Objectives

- Understand serverless computing and event-driven architecture.
- Automate EC2 infrastructure operations using AWS Lambda and Boto3.
- Understand workflow orchestration using AWS Step Functions.
- Develop state machine definitions using Amazon States Language and JSONata.
- Understand API Gateway integration with AWS Lambda.
- Develop a serverless web application frontend.
- Implement input validation, logging, and exception handling.
- Develop automated unit tests using Python unittest.
- Simulate AWS API interactions using unittest.mock.
- Apply secure documentation and source code management practices.

---

## AWS Services and Technologies

| Service or Technology | Purpose |
|---|---|
| AWS Lambda | Serverless compute and automation |
| Amazon EC2 | Infrastructure resizing demonstration |
| AWS Step Functions | Workflow orchestration |
| Amazon API Gateway | HTTP API integration |
| Amazon S3 | Static website hosting |
| AWS IAM | Permissions and execution roles |
| Amazon CloudWatch | Operational logging capabilities |
| Python | Backend development and automation |
| Boto3 | AWS SDK for Python |
| Amazon States Language | State machine definitions |
| JSONata | Workflow expressions and transformations |
| HTML5 | Web application structure |
| CSS3 | Responsive frontend styling |
| JavaScript | Client-side validation and API integration |
| Python unittest | Automated unit testing |
| unittest.mock | Simulated AWS API interactions |
| Git and GitHub | Version control and documentation |

---

## Development Environment

| Component | Configuration |
|---|---|
| Operating System | Windows |
| IDE | Visual Studio Code |
| Terminal | Windows PowerShell |
| Python Version | 3.14.0 |
| Boto3 Version | 1.45.1 |
| Botocore Version | 1.45.1 |
| Dependency Management | pip |
| Virtual Environment | Python venv |
| AWS Account | AWS Free Plan |
| AWS Region | US East (Ohio) – us-east-2 |
| Version Control | Git |
| Repository Hosting | GitHub |

---

## Implementation and Validation Status

| Implementation | Original AWS Exercise | Independent Implementation |
|---|---|---|
| EC2 instance resizing | Successfully performed | 12 local unit tests passed |
| Step Functions workflow | Hello World workflow successfully executed | JSON syntax validated |
| Calculator backend | Successfully demonstrated | 18 local unit tests passed |
| Calculator frontend | Successfully demonstrated | Four local browser checks passed |

The independent implementations have not been deployed to AWS.

Historical screenshots document the original AWS exercises. They do not represent cloud execution of the revised implementations.

---

## Implementation 01 – AWS Lambda EC2 Instance Resizing

### Original AWS Hands-On Exercise

The original exercise demonstrated how AWS Lambda and the AWS SDK for Python can automate EC2 instance resizing.

The following instance type modification was successfully performed:

| Configuration | Original | Updated |
|---|---|---|
| Instance Type | t3.micro | t3.small |
| Virtual CPUs | 2 | 2 |
| Memory | 1 GiB | 2 GiB |

The exercise demonstrated stopping an EC2 instance, modifying its instance type, and restarting the instance through Lambda-based automation.

### Independent Implementation

The revised implementation extends the original learning exercise through:

- Configurable target instance types.
- EC2 instance ID format validation.
- Target instance type format validation.
- Instance state verification.
- No-change detection.
- Preservation of the original running or stopped state during successful operations.
- EC2 waiter integration.
- Post-modification verification.
- Python logging.
- AWS SDK exception handling.
- Automated mocked unit testing.

### Architecture

```mermaid
flowchart TD
    A[Lambda Invocation Event] --> B[Validate Input Parameters]
    B --> C[Describe EC2 Instance]
    C --> D{Supported Instance State?}

    D -->|No| E[Reject Request]
    D -->|Yes| F{Target Type Already Matches?}

    F -->|Yes| G[Return No Change]
    F -->|No| H{Instance Running?}

    H -->|Yes| I[Stop EC2 Instance]
    I --> J[Wait for Stopped State]
    J --> K[Modify Instance Type]

    H -->|No| K

    K --> L{Originally Running?}
    L -->|Yes| M[Start EC2 Instance]
    M --> N[Wait for Running State]

    N --> O[Verify Final Configuration]
    L -->|No| O

    O --> P{Verification Successful?}
    P -->|Yes| Q[Return Success Response]
    P -->|No| R[Raise Verification Error]
```

### Implementation Files

- [EC2 Resizing Lambda Function](scripts/resize_ec2_instance.py)
- [Lambda Test Event](events/resize_ec2_event.json)
- [EC2 Unit Tests](tests/test_resize_ec2_instance.py)

### Example Lambda Event

```json
{
  "instanceId": "i-0123456789abcdef0",
  "targetInstanceType": "t3.small"
}
```

The instance ID is an intentional placeholder and must be replaced with an authorized EC2 instance ID before deployment.

### Example Expected Response

```json
{
  "status": "success",
  "instanceId": "i-0123456789abcdef0",
  "previousInstanceType": "t3.micro",
  "currentInstanceType": "t3.small",
  "previousState": "running",
  "currentState": "running"
}
```

This response illustrates the expected behavior of the independent implementation and is not a captured live AWS response.

### Required IAM Permissions

A deployed Lambda execution role would require appropriately scoped permissions for the following EC2 operations:

- ec2:DescribeInstances
- ec2:StopInstances
- ec2:ModifyInstanceAttribute
- ec2:StartInstances

CloudWatch Logs permissions would also be required for operational logging.

These permissions should be configured according to the principle of least privilege and the resource-level authorization capabilities of each API action.

### Operational Considerations

- Instance resizing requires a compatible EC2 instance configuration.
- Stopping a running instance introduces service downtime.
- Instance ID and instance type format validation do not guarantee resource existence or compatibility.
- Lambda timeout settings must accommodate both EC2 waiter operations and API execution time.
- Automatic rollback is not currently implemented.
- An unsuccessful operation after stopping an instance may require manual recovery.
- Actual IAM authorization and EC2 integration remain untested for the independent implementation.

---

## Implementation 02 – AWS Step Functions Workflow Orchestration

### Original AWS Hands-On Exercise

The original exercise used the AWS-provided Hello World state machine example to demonstrate workflow orchestration.

The workflow demonstrated:

- Pass states.
- Choice states.
- Wait states.
- Parallel states.
- Fail states.
- Succeed states.
- JSONata expressions.
- Workflow variables.
- Data transformations.
- Error handling.

### Original AWS Execution Results

| Configuration | Result |
|---|---|
| State Machine | HelloWorldStateMachine |
| Workflow Type | Standard |
| Query Language | JSONata |
| Execution Status | Succeeded |
| Execution Duration | 3.115 seconds |
| State Transitions | 10 |
| AWS Region | us-east-2 |

The successful execution demonstrated the normal workflow path. The failure and exception-handling paths were not independently exercised.

### Original Workflow Design

![Original Step Functions Workflow Design](images/step-functions-design.png)

### Original Workflow Configuration

![Original Step Functions Configuration](images/step-functions-configuration.png)

### Original Successful Execution

![Original Step Functions Successful Execution](images/step-functions-successful-execution.png)

These screenshots document the original AWS-provided Hello World exercise, not the independent workflow described below.

### Independent Implementation – IT Service Request Processing

The independent workflow demonstrates a simulated IT operations use case involving service request validation, priority classification, and support team assignment.

The workflow uses Amazon States Language and JSONata without requiring external service integrations.

### Workflow Capabilities

- Validate incoming service requests.
- Initialize workflow variables.
- Record request timestamps.
- Simulate a processing delay.
- Determine request priority.
- Determine the appropriate support team.
- Execute classification tasks in parallel.
- Generate a structured request summary.
- Reject invalid service requests.
- Handle selected JSONata evaluation errors.

### Independent Workflow Architecture

```mermaid
flowchart TD
    A[Incoming Service Request] --> B{Validate Request}

    B -->|Invalid| C[RejectRequest - Fail]
    B -->|Valid| D[InitializeRequest - Pass]

    D --> E[SimulateProcessingDelay - Wait]
    E --> F[EvaluateRequest - Parallel]

    F --> G[DeterminePriority - Pass]
    F --> H[DetermineSupportTeam - Pass]

    G --> I[GenerateRequestSummary - Pass]
    H --> I

    F -->|Query Evaluation Error| J[ProcessingFailed - Fail]

    I --> K[RequestCompleted - Succeed]
```

### Implementation File

- [IT Service Request Workflow](state-machines/it_service_request_workflow.json)

### Supported Request Categories

| Category | Assigned Support Team |
|---|---|
| network | Network Operations |
| cloud | Cloud Operations |
| hardware | Hardware Support |
| software | Application Support |

### Priority Classification

| Severity | Priority |
|---|---|
| critical | P1 |
| high | P2 |
| medium | P3 |
| low | P4 |

The classifications and support team names are illustrative and do not represent an actual organization's policies.

### Example Workflow Input

```json
{
  "requestId": "INC-10001",
  "category": "cloud",
  "severity": "high"
}
```

### Expected Workflow Output

```json
{
  "requestId": "INC-10001",
  "category": "cloud",
  "severity": "high",
  "priority": "P2",
  "assignedTeam": "Cloud Operations",
  "receivedAt": "<generated timestamp>",
  "processedAt": "<generated timestamp>",
  "status": "assigned"
}
```

### Validation Status

- JSON syntax validation: Passed.
- Amazon States Language semantic validation: Not performed.
- JSONata runtime validation: Not performed.
- AWS deployment and execution: Not performed.

The example output represents intended behavior rather than an observed execution result.

The workflow is a simulation and does not connect to ServiceNow, ticketing platforms, or external IT service management systems.

---

## Implementation 03 – Serverless Calculator Application

### Original AWS Hands-On Exercise

The original exercise demonstrated the integration of a static web application with an HTTP API and an AWS Lambda backend.

The architecture consisted of:

- Amazon S3 for static website hosting.
- Amazon API Gateway for HTTP requests.
- AWS Lambda for arithmetic processing.
- HTML and JavaScript for the web application interface.

The original deployed application successfully demonstrated an addition operation.

### Original Successful AWS Calculator Test

![Original Successful Calculator Test](images/calculator-successful-test.png)

The original exercise successfully returned the result of 10 + 10 through the deployed serverless architecture.

### Independent Implementation

The revised calculator application introduces an independently developed Python backend and redesigned HTML, CSS, and JavaScript frontend.

### Backend Capabilities

- Addition.
- Subtraction.
- Multiplication.
- Division.
- Required parameter validation.
- Unsupported operation detection.
- Numeric input validation.
- Non-finite number rejection.
- Division-by-zero handling.
- Numeric overflow detection.
- Structured JSON responses.
- HTTP status code management.
- Python logging.
- Internal exception handling.

### Frontend Capabilities

- Responsive dark-themed interface.
- Accessible input labels.
- Arithmetic operation selection.
- HTML5 required-field validation.
- JavaScript numeric validation.
- Division-by-zero detection.
- API endpoint configuration validation.
- URLSearchParams-based query construction.
- Fetch API integration.
- Request loading state.
- User-friendly error messages.
- Safe DOM updates using textContent.
- Accessible result announcements.

### Intended Deployment Architecture

```mermaid
flowchart LR
    A[Web Browser] -->|Load Static Website| B[Amazon S3]

    B -->|HTML CSS JavaScript| A

    A -->|HTTP GET Request| C[Amazon API Gateway]
    C -->|Invoke Lambda| D[AWS Lambda]

    D --> E[Validate Request]
    E --> F[Perform Calculation]
    F --> G[Generate JSON Response]

    G --> C
    C -->|HTTP Response| A

    D -.->|Operational Logs| H[Amazon CloudWatch]
```

This diagram represents the intended deployment architecture of the revised application. The independent implementation has not been deployed.

### Implementation Files

- [Calculator Lambda Function](scripts/calculator_function.py)
- [Calculator Frontend](frontend/index.html)
- [Calculator Unit Tests](tests/test_calculator_function.py)

### API Request Format

HTTP method:

```text
GET
```

API route:

```text
/calculate
```

Example query parameters:

```text
operation=add&num1=10&num2=10
```

Example sanitized API endpoint:

```text
https://YOUR-API-ID.execute-api.us-east-2.amazonaws.com/prod/calculate
```

The API endpoint contains an intentional placeholder and is not an active deployed endpoint.

### Successful Response – HTTP 200

```json
{
  "status": "success",
  "operation": "add",
  "result": 20.0
}
```

### Invalid Request – HTTP 400

```json
{
  "status": "error",
  "message": "Division by zero is not allowed."
}
```

### Internal Server Error – HTTP 500

```json
{
  "status": "error",
  "message": "An internal server error occurred."
}
```

The response examples reflect the revised backend's response contract, which was validated through local unit testing.

---

## Independent Calculator Frontend Validation

### Test 01 – Interface Rendering

![Independent Calculator Interface](images/calculator-independent-interface.png)

The redesigned interface successfully rendered in a local web browser.

Verified components included:

- HTML structure.
- CSS styling.
- Numeric input fields.
- Arithmetic operation selector.
- Calculate button.
- Result display.
- Portfolio footer.

### Test 02 – API Endpoint Configuration Validation

![API Endpoint Validation](images/calculator-endpoint-validation.png)

Test inputs:

| Parameter | Value |
|---|---|
| First Number | 10 |
| Operation | Addition |
| Second Number | 10 |

Observed result:

```text
Configure the API endpoint before requesting calculations.
```

The application correctly detected the placeholder endpoint and displayed the expected configuration message.

### Test 03 – Division-by-Zero Validation

![Division-by-Zero Validation](images/calculator-division-by-zero.png)

Test inputs:

| Parameter | Value |
|---|---|
| First Number | 0 |
| Operation | Division |
| Second Number | 0 |

Observed result:

```text
Division by zero is not allowed.
```

The application correctly rejected the invalid arithmetic request before API communication.

### Test 04 – Required Input Validation

![Required Input Validation](images/calculator-required-input.png)

Test inputs:

| Parameter | Value |
|---|---|
| First Number | 10 |
| Operation | Addition |
| Second Number | Empty |

Observed browser validation message:

```text
Please enter a number.
```

The browser prevented submission because a required numeric input was missing.

### Frontend Testing Summary

| Test Scenario | Result |
|---|---|
| Interface Rendering | PASS |
| API Endpoint Configuration | PASS |
| Division-by-Zero Validation | PASS |
| Required Input Validation | PASS |
| Total | 4/4 Passed |

The local browser tests validate rendering and selected client-side behaviors. Successful API communication, deployed CORS configuration, and end-to-end calculator integration remain untested for the independent implementation.

---

## Automated Unit Testing

The independent Python implementations were validated using Python's built-in unittest framework.

AWS API interactions were simulated using unittest.mock to avoid modifying live AWS infrastructure.

### Testing Architecture

```mermaid
flowchart TD
    A[Python unittest Framework] --> B[EC2 Unit Tests]
    A --> C[Calculator Unit Tests]

    B --> D[EC2 Resizing Implementation]
    D --> E[Mocked Boto3 EC2 Client]
    E --> F[Simulated AWS Responses]

    C --> G[Calculator Lambda Implementation]
    G --> H[Simulated API Gateway Events]
    G --> I[HTTP and JSON Response Validation]
```

### EC2 Unit Test Coverage

| Test Category | Tests |
|---|---:|
| Event and parameter validation | 4 |
| Instance resizing operations | 2 |
| No-change handling | 1 |
| Unsupported instance state | 1 |
| Post-resizing verification | 2 |
| AWS API exception handling | 1 |
| Lambda handler integration | 1 |
| Total | 12 |

### Calculator Unit Test Coverage

| Test Category | Tests |
|---|---:|
| Basic arithmetic operations | 4 |
| Negative and decimal numbers | 2 |
| Division-by-zero handling | 1 |
| Operation validation | 2 |
| Numeric parameter validation | 2 |
| Request structure validation | 2 |
| Non-finite numeric input | 2 |
| Numeric overflow | 1 |
| Internal exception handling | 1 |
| HTTP and JSON response validation | 1 |
| Total | 18 |

### Automated Testing Results

| Test Suite | Executed | Passed | Failed |
|---|---:|---:|---:|
| EC2 Resizing | 12 | 12 | 0 |
| Calculator Backend | 18 | 18 | 0 |
| Total | 30 | 30 | 0 |

Observed terminal summary:

```text
----------------------------------------------------------------------
Ran 30 tests in 0.024s

OK
```

All 30 automated unit tests passed successfully.

These results validate the tested Python logic and simulated interactions. They do not establish live AWS integration, actual IAM authorization, or production readiness.

---

## Local Setup and Testing

### Prerequisites

- Python 3.14 or a compatible Python version.
- Git.
- Windows PowerShell or an equivalent terminal.
- Internet access for dependency installation.
- A modern web browser.

AWS credentials are not required for the provided local unit tests.

### Step 1 – Clone the Repository

```powershell
git clone https://github.com/imendez1/aws-cloud-architecture-portfolio.git
cd aws-cloud-architecture-portfolio
```

### Step 2 – Create a Virtual Environment

```powershell
python -m venv .venv
```

### Step 3 – Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, the virtual environment's Python executable can be used directly without changing the execution policy.

### Step 4 – Install the Tested Boto3 Version

```powershell
python -m pip install boto3==1.45.1
```

### Step 5 – Verify the Dependency

```powershell
python -c "import boto3; print(boto3.__version__)"
```

### Step 6 – Execute Automated Unit Tests

From the repository root:

```powershell
python -B -m unittest discover -s "projects/09-serverless-event-driven-architecture/tests" -p "test_*.py" -v
```

Alternatively, without activating the virtual environment:

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s "projects/09-serverless-event-driven-architecture/tests" -p "test_*.py" -v
```

### Step 7 – Validate State Machine JSON Syntax

```powershell
python -m json.tool "projects/09-serverless-event-driven-architecture/state-machines/it_service_request_workflow.json"
```

This command validates JSON syntax only.

### Step 8 – Launch the Calculator Frontend

```powershell
Start-Process "projects/09-serverless-event-driven-architecture/frontend/index.html"
```

The frontend can be inspected and its local validation behavior tested without deploying AWS resources.

Successful calculations through the frontend require a configured API endpoint and deployed backend.

---

## Project Directory Structure

```text
09-serverless-event-driven-architecture/
|
|-- README.md
|
|-- events/
|   `-- resize_ec2_event.json
|
|-- frontend/
|   `-- index.html
|
|-- images/
|   |-- calculator-division-by-zero.png
|   |-- calculator-endpoint-validation.png
|   |-- calculator-independent-interface.png
|   |-- calculator-required-input.png
|   |-- calculator-successful-test.png
|   |-- step-functions-configuration.png
|   |-- step-functions-design.png
|   `-- step-functions-successful-execution.png
|
|-- scripts/
|   |-- calculator_function.py
|   `-- resize_ec2_instance.py
|
|-- state-machines/
|   `-- it_service_request_workflow.json
|
`-- tests/
    |-- test_calculator_function.py
    `-- test_resize_ec2_instance.py
```

---

## Security Considerations

The project applies the following security-conscious development practices:

- Placeholder EC2 instance identifiers.
- Placeholder API Gateway endpoints.
- No hardcoded AWS access keys or secret access keys in the provided implementations.
- IAM least-privilege considerations.
- Input validation before processing.
- Safe frontend DOM updates using textContent.
- Generic client-facing messages for unexpected backend errors.
- Mocked AWS API interactions during local testing.
- Virtual environment exclusion from version control.
- Separation of historical AWS exercise evidence from independent implementation evidence.

Additional considerations for a production deployment include:

- API authentication and authorization.
- Restricted CORS configuration.
- API throttling and request limits.
- Appropriate Lambda timeout configuration.
- HTTPS delivery for the frontend.
- CloudWatch monitoring and alarms.
- Infrastructure recovery procedures.
- Dependency security scanning.
- Protection of sensitive operational logs.

---

## Resource Cleanup

The EC2 instance used in the original resizing exercise was terminated after the exercise.

The original Step Functions state machine and calculator exercise resources were removed following their respective hands-on activities.

No additional AWS infrastructure was provisioned during the independent implementation's local testing phase.

AWS resources should always be reviewed after completing hands-on exercises to avoid unnecessary charges.

---

## Key Learning Outcomes

This project strengthened practical understanding of:

- Serverless application architecture.
- Event-driven infrastructure automation.
- AWS Lambda development.
- EC2 lifecycle management.
- AWS SDK integration using Boto3.
- Workflow orchestration.
- Amazon States Language.
- JSONata expressions.
- Conditional and parallel workflow processing.
- API Gateway request and response patterns.
- Static website architecture.
- Frontend and backend development.
- Input validation and exception handling.
- Automated unit testing.
- Mock-based infrastructure testing.
- Secure source code management.
- Technical documentation and architecture diagrams.

---

## Future Enhancements

Potential future improvements include:

- Deploy and validate the independent implementations in AWS.
- Validate the independent Step Functions definition using AWS-supported validation tools.
- Execute successful and unsuccessful workflow scenarios.
- Add EC2 resizing rollback and recovery mechanisms.
- Expand mocked EC2 waiter failure tests.
- Implement a local mock API for frontend integration testing.
- Add frontend automated browser tests.
- Add API authentication and authorization.
- Configure restricted CORS policies.
- Add CloudWatch dashboards and alarms.
- Implement infrastructure as code using AWS CloudFormation or Terraform.
- Implement CI/CD pipelines using GitHub Actions.
- Add automated dependency and security scanning.

---

## Learning Resources and Attribution

The original AWS hands-on exercises were completed as part of preparation for the AWS Certified Solutions Architect – Associate (SAA-C03) certification.

Primary learning resource:

- Neal Davis – Digital Cloud Training, AWS Certified Solutions Architect – Associate.

Official AWS documentation:

- [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html)
- [Amazon EC2](https://docs.aws.amazon.com/ec2/)
- [AWS Step Functions](https://docs.aws.amazon.com/step-functions/)
- [Amazon API Gateway](https://docs.aws.amazon.com/apigateway/)
- [Amazon S3](https://docs.aws.amazon.com/s3/)
- [AWS IAM](https://docs.aws.amazon.com/iam/)
- [Amazon CloudWatch](https://docs.aws.amazon.com/cloudwatch/)
- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

The original Step Functions Hello World workflow was an AWS-provided console example.

The Python scripts, calculator frontend, IT service request workflow, and automated tests included in this project were independently developed with AI-assisted development support.

Instructor-provided source code and the original AWS Hello World state machine definition are not included as standalone source files.

Historical screenshots are identified separately from the independent implementation's local validation evidence.

This project is intended for educational and professional portfolio purposes.

---

## Project Status

| Milestone | Status |
|---|---|
| Original EC2 Resizing Exercise | Completed |
| Original Step Functions Exercise | Completed |
| Original Serverless Calculator Exercise | Completed |
| Independent EC2 Implementation | Developed and Unit Tested |
| Independent Calculator Backend | Developed and Unit Tested |
| Independent Calculator Frontend | Developed and Locally Validated |
| Independent Step Functions Workflow | Developed and JSON Syntax Validated |
| Automated Unit Testing | 30/30 Passed |
| Local Frontend Validation | 4/4 Passed |
| Independent AWS Deployment | Not Performed |

---

[Return to AWS Cloud Architecture Portfolio](../../README.md)