[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Commonwealth Bank of Australia - Commonwealth
**In one sentence:** Commonwealth Bank of Australia (CBA/CommBank) used GenAI and multi-agent platforms on AWS to accelerate legacy app modernization (Lumos), migrate 61,000 data pipelines to a governed data mesh (CommBank.data), and automate AWS Well-Architected Reviews.
## Key points
- CBA built "Lumos," a multi-agent AI platform to migrate and modernize legacy Windows 2012 applications to cloud-native architectures, addressing poor documentation and slow manual processes.
- Lumos uses AWS Bedrock, OpenSearch, and agent orchestration frameworks, automating application analysis, code transformation, AI-driven UI test generation, and deployment integrated with CBA's existing DevOps platform.
- Lumos uses a hybrid AI/deterministic approach for code transformation and enforces quality, security, and compliance through confidence scoring and human-in-the-loop validation.
- Lumos increased modernization velocity by 2-3x, enabling 20-30 applications per quarter.
- CBA migrated 61,000 on-premise data pipelines (10 petabytes) to an AWS-based data mesh to modernize infrastructure for AI/ML workloads.
- The data migration used AI and generative AI systems that automated legacy code transformation, performed error checking, and ensured 100% data accuracy through 229,000 output tests.
- The resulting CommBank.data platform provides federated architecture with self-service data access for 40 business units under strict governance.
- CommBank partnered with AWS to build the GenAI-powered "Well-Architected Infrastructure Analyzer" on AWS Bedrock, which analyzes CloudFormation, Terraform, architectural diagrams, and organizational documentation to map resources against Well-Architected best practices and generate reports and recommendations.
---
## Lumos: multi-agent platform for legacy modernization
**Covers:** Commonwealth Bank of Australia - Lumos legacy Windows 2012 to cloud-native migration

| Item | Detail from chunk |
|---|---|
| Platform | "Lumos," a multi-agent AI platform |
| Problem | Migration and modernization of legacy Windows 2012 applications to cloud-native architectures; bottlenecks like poor documentation and slow manual processes |
| Stack | AWS Bedrock, OpenSearch, and agent orchestration frameworks |
| Automated steps | Application analysis, code transformation (using a hybrid AI/deterministic approach), AI-driven UI test generation, and deployment, integrating with CBA's existing DevOps platform |
| Quality / compliance | Ensuring quality, security, and compliance through confidence scoring and human-in-the-loop validation |
| Result | Increased modernization velocity by 2-3x, enabling 20-30 applications per quarter |

## CommBank.data: 61,000-pipeline migration to AWS data mesh
**Covers:** Commonwealth Bank of Australia - on-premise to AWS data mesh migration

| Item | Detail from chunk |
|---|---|
| Scope | Migrated 61,000 on-premise data pipelines (10 petabytes) to an AWS-based data mesh |
| Goal | Modernize infrastructure for AI/ML workloads |
| AI role | AI and generative AI systems accelerated migration by automating legacy code transformation, performing error checking |
| Accuracy check | Ensured 100% data accuracy through 229,000 output tests |
| Platform | CommBank.data platform provides a federated architecture with self-service data access for 40 business units, enabling scalable AI-driven innovation under strict governance |

## Well-Architected Infrastructure Analyzer
**Covers:** Commonwealth Bank of Australia (CommBank) - scaling AWS Well-Architected Reviews

| Item | Detail from chunk |
|---|---|
| Problem | Challenges scaling AWS Well-Architected Reviews due to their time-intensive nature and reliance on numerous subject matter experts |
| Solution | Partnered with AWS to develop the GenAI-powered "Well-Architected Infrastructure Analyzer" |
| Model layer | Leverages AWS Bedrock |
| Inputs | Infrastructure-as-code (CloudFormation, Terraform), architectural diagrams, and organizational documentation |
| Function | Automatically mapping resources against Well-Architected best practices to generate comprehensive reports and recommendations |
| Effect | Significantly reduces the time and expertise required, enabling continuous architectural assessment across all workloads and fostering proactive improvement |
