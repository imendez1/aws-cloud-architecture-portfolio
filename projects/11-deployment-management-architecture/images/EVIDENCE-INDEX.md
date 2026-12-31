# Project 11 — AWS Deployment & Infrastructure Management
## Screenshot evidence index

Prepared December 31, 2026, for Isaac's AWS Cloud Architecture portfolio. All 29 PNG screenshots are based on the original lab captures. Opaque redaction blocks cover selected personal and account-specific identifiers; no simulated AWS console screenshots are included.

### 01 — CloudFormation stacks (Lesson 217)
14 screenshots: EC2/security group template and stack creation; EBS template, change set, deployment and attachment; S3 template, change set and bucket verification; final stack update. The initial and updated S3 templates illustrate the bucket-name change.

### 02 — CloudFormation nested stacks (Lesson 218)
7 screenshots: child templates stored in S3, parent and nested stack creation, resulting VPC/subnets/route table, CLI commands and stack deletion command. The CLI capture includes an initial upload error and the corrected command. The final CLI capture records issuance of the deletion command, not independent verification that deletion finished.

### 03 — Elastic Beanstalk (Lesson 220)
2 screenshots: environment launch and event errors, plus underlying EC2 instance health checks. The environment launch had errors; a passed EC2 health check does not establish that the Elastic Beanstalk application deployed successfully.

### 04 — AWS Config and Systems Manager remediation (Lesson 223)
6 screenshots: Automation IAM role, inline policy, role permissions, Config managed rule, remediation settings, and the security group's inbound rules. The rule authorizes port 80; the final capture still shows port 8181. Do not describe the unauthorized port as successfully removed. The selected Automation action targets SSH/RDP, so a different action or runbook would be needed to demonstrate generic unauthorized-port removal.

### AWS RAM subnet sharing (Lesson 226)
Reviewed conceptually; multi-account hands-on exercise not performed because the study environment used one AWS account. No screenshots are included.

## Before publishing
- Review redacted images at full resolution and check any files, templates, or documentation separately for secrets, account identifiers, public IP addresses and account-specific access information.
- Use the numbered folders and chronological filenames when building the GitHub project.
- Retain the actual outcomes and limitations when writing the README; this is lab evidence, not a claim of production readiness.
