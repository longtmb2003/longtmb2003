<a href="https://leontran.longtmb.workers.dev/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg"><img src="assets/hero-light.svg" width="100%" alt="Long Tran, Backend Java and Software Engineer, Ho Chi Minh City or remote"></picture></a>

<p align="center">
  <a href="https://leontran.longtmb.workers.dev/"><b>Portfolio</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/long-tmb/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="https://leontran.longtmb.workers.dev/assets/CV_LongTran_BackendJavaDeveloper.pdf"><b>CV (PDF)</b></a> &nbsp;·&nbsp;
  <a href="mailto:tranminhbaolong.forwork@gmail.com"><b>Email</b></a><br>
  Open to Backend Java, Software Engineer and Full-Stack roles, HCMC or remote
</p>

<a href="https://leontran.longtmb.workers.dev/#systems"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/impact-dark.svg"><img src="assets/impact-light.svg" width="100%" alt="2+ years of Java and Spring Boot in production. Oracle tuning from 120s to 0.4s, about 300x faster. 1M+ rows moved from .NET to Spring Boot. About 2,000 AI edge cameras served."></picture></a>

<a href="https://leontran.longtmb.workers.dev/#experience"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/about-dark.svg"><img src="assets/about-light.svg" width="100%" alt="Work history drawn as a git log"></picture></a>

<a href="https://leontran.longtmb.workers.dev/#toolbox"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg"><img src="assets/stack-light.svg" width="100%" alt="Tech stack"></picture></a>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg"><img src="assets/stats-light.svg" width="100%" alt="GitHub stats and languages"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/streak-dark.svg"><img src="assets/streak-light.svg" width="100%" alt="Contribution calendar and streak"></picture>

<p align="center">
  <a href="https://github.com/longtmb2003/GoCaro-Backend"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-gocaro-backend-dark.svg"><img src="assets/project-gocaro-backend-light.svg" width="49%" alt="GoCaro-Backend"></picture></a>
  <a href="https://github.com/longtmb2003/GoCaro-Frontend"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-gocaro-frontend-dark.svg"><img src="assets/project-gocaro-frontend-light.svg" width="49%" alt="GoCaro-Frontend"></picture></a>
  <a href="https://github.com/longtmb2003/spring-boot-otp-auth-service"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-spring-boot-otp-auth-service-dark.svg"><img src="assets/project-spring-boot-otp-auth-service-light.svg" width="49%" alt="spring-boot-otp-auth-service"></picture></a>
  <a href="https://github.com/longtmb2003/desktop-pet"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/project-desktop-pet-dark.svg"><img src="assets/project-desktop-pet-light.svg" width="49%" alt="desktop-pet"></picture></a>
</p>

<details open>
<summary><b>Backend systems (06)</b></summary>

Six production backends. Architecture and trade-offs for each are on [the portfolio](https://leontran.longtmb.workers.dev/#systems).

| # | System | Result |
| :--- | :--- | :--- |
| 01 | **Incident-Event Pipeline** | 3 systems on one stream (gRPC → Kafka); new consumers attach with zero producer changes. |
| 02 | **Organisation-Tree Query Tuning** | User loading cut from ~120s to ~0.4s (~300× faster) by moving the filter onto an indexed ID, on 1M+ migrated records, with zero new infra. |
| 03 | **OTP Login & Access Policies** | Zero cleartext OTPs at rest (AES-GCM); lockout and session policies change at runtime, with 0 redeploys. |
| 04 | **Backup & Restore Engine** | 3 stores (Oracle, Elasticsearch, MinIO) backed up safely across pods with Redis locks; restores create no duplicate recipients. |
| 05 | **Multi-Level RBAC & Data Scoping** | One permission model for users and integration accounts, with row scoping enforced inside the query. |
| 06 | **Edge Telemetry & Query Engine** | APIs serving ~2,000 AI edge cameras behind one shared Spring AOP lookup layer. |

</details>

<details>
<summary><b>Full tech stack</b></summary>

| Category | Technologies |
| :--- | :--- |
| **Backend (Java & Spring)** | Java 17/21, Spring Boot 3.x, Spring Security, Spring Data JPA, Hibernate, Spring AOP, OpenFeign, MapStruct |
| **Frontend & Web UI** | React, TypeScript, Next.js, REST & API integration |
| **Messaging & APIs** | Apache Kafka, gRPC, Protobuf, REST APIs, OpenAPI/Swagger |
| **Data & Storage** | Oracle (Execution Plan & Index Tuning), PostgreSQL, MySQL, MongoDB, Redis (Cache & Locks), Elasticsearch, MinIO, Flyway |
| **Security** | OAuth 2.0 / OIDC, SSO, JWT, RBAC (Data Scoping), OTP, AES-GCM |
| **DevOps & Testing** | Docker, Kubernetes, OpenShift, Rancher, GitLab CI/CD, Gradle, Maven, JUnit 5, Spock, AssertJ, JMeter |
| **AI Workflows & Adjacent** | Claude Code (agentic workflows, human-reviewed delivery), Go & Vue 3 (personal projects), C# / WinUI 3 · English (TOEIC 665) |

</details>

<details>
<summary><b>Certifications and education</b></summary>

| Credential | Issuer | Date | Verification |
| :--- | :--- | :--- | :--- |
| **LFEL1004: Authentication & Authorization for Web/API** | The Linux Foundation | Oct 31, 2026 | [Credly ↗](https://www.credly.com/go/vA3RkD3tbU6DYUpmmhEtbw) |
| **SQL (Advanced)** | HackerRank | Jul 5, 2026 | [Certificate ↗](https://www.hackerrank.com/certificates/801c9ad5b55e) |
| **Claude Code in Action** | Anthropic · Claude Academy | Nov 2026 | [Badge ↗](https://academy.claude.com/badges/75ff886b-739a-41af-8dca-4b7404e60825) |
| **Claude Code 101** | Anthropic · Claude Academy | Nov 2026 | [Credential ↗](https://academy.claude.com/verify/931620025a2f6fa00558279139d5a159) |
| **B.Eng, Information Technology** (Grade: Good) | Ho Chi Minh City Open University | Sep 2025 | Academic Excellence Scholarship |

Studying next: AWS Certified Solutions Architect – Associate (SAA-C03).

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/push-dark.svg"><img src="assets/push-light.svg" width="100%" alt="git push origin main"></picture>
