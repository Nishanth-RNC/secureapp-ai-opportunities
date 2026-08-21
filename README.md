# SecureApp — AI Opportunities in User Authentication & Access Control

## Phase 1: Understand & Explore — Task 2

This repository contains the analysis for identifying practical AI opportunities in SecureApp's user authentication and access-control system.

### Project context

SecureApp is a B2B SaaS company serving approximately 200 organizations and 50,000 users. Its current authentication system is a homegrown username/password solution without MFA, strong password policies, or proper role-based access control.

### Task objective

Identify specific areas where AI can strengthen security and improve the user experience, perform a SWOT analysis of the current authentication approach, and recommend actionable AI opportunities.

### Recommended AI opportunities

1. **AI-based login anomaly detection** — identify unusual login context and generate a risk score.
2. **Intelligent user behavior analysis** — detect abnormal activity after successful authentication.
3. **AI-assisted access review and permission analysis** — identify excessive, unused, or unusual permissions.

### Key design principle

AI should **support detection, analysis, and decision support**. It should not replace deterministic security controls such as MFA, RBAC, authorization policies, and administrative approval.

### Repository contents

```text
secureapp-ai-opportunities/
├── README.md
├── reports/
│   ├── AI_Opportunities_Report.md
│   └── SWOT_Analysis.md
├── docs/
│   ├── architecture.md
│   └── research_sources.md
├── presentation/
│   ├── AI_Opportunities_Presentation.md
│   └── AI_Opportunities_Presentation.pptx
└── submission/
    └── task2_learning_reflection.md
```

## Recommended implementation priority

| Priority | Opportunity | Reason |
|---|---|---|
| 1 | Login anomaly detection | Directly addresses account takeover risk |
| 2 | User behavior analysis | Extends protection after authentication |
| 3 | Access review and permission analysis | Improves least-privilege management |

## Security note

This repository is a design and analysis deliverable. It does not implement production authentication, authorization, or automated access decisions.

## References

- NIST Cybersecurity Framework 2.0
- NIST Digital Identity Guidelines / SP 800-63B-4
- CISA guidance on multifactor authentication

## Task 3 — Structured Prompt Templates

The Task 3 deliverables are:

1. `docs/task3_prompt_templates.md`
   - Template 1 — Login Risk Analysis
   - Template 2 — MFA Verification Assistance
   - Template 3 — Access Permission Review

2. `docs/prompt_template_rationale.md`
   - Rationale for Template 1
   - Rationale for Template 2
   - Rationale for Template 3

3. `submission/task3_learning_reflection.md`
   - Approach
   - Key learnings
   - Challenges faced

## Phase 1: Understand & Explore — Task 3

### Structured Prompt Templates

Task 3 defines three structured AI prompt templates for SecureApp's authentication and access-control scenarios.

### Template 1 — Login Risk Analysis

This template analyzes login activity such as IP address, location, device, login time, failed attempts, and previous login behavior. It helps identify suspicious logins that may indicate credential theft or account takeover.

The AI produces a LOW, MEDIUM, or HIGH risk assessment and recommends actions such as MFA or security review. It does not directly approve or deny access.

### Template 2 — MFA Verification Assistance

This template evaluates MFA authentication attempts using the MFA method, attempt status, recent attempts, device information, and login risk score.

It helps identify unusual MFA activity and recommends additional verification or security review. The AI cannot bypass MFA, generate MFA codes, or directly grant access.

### Template 3 — Access Permission Review

This template reviews user roles, assigned permissions, accessed resources, sensitive resources, and access history.

It identifies excessive, unused, or inconsistent permissions and supports the principle of least privilege. The AI only provides recommendations; authorized administrators retain final control over permission changes.

### Security Approach

All three templates are designed as decision-support tools rather than enforcement mechanisms. Deterministic application controls such as MFA, RBAC, authorization policies, and administrator approval remain responsible for security decisions.

### Real-World Security Applications

| Template | Security Problem | AI Role |
|---|---|---|
| Login Risk Analysis | Account takeover | Detect unusual login behavior |
| MFA Verification Assistance | Suspicious authentication attempts | Analyze MFA-related risk |
| Access Permission Review | Excessive permissions | Identify access that may need review |

These templates connect AI capabilities directly to SecureApp's identified security weaknesses while keeping final security enforcement under deterministic controls.

# Task 4 — Build LLM Integration

## Objective

SecureApp integrates an LLM into its authentication workflow to provide intelligent security analysis.

The implementation focuses on:

- LLM API integration
- FastAPI middleware
- Rate limiting
- Error handling
- Automated testing
- Security controls

## Implementation

The application contains:

### LLM Client

`app/llm_client.py`

Responsible for communicating with the LLM API and analyzing login risk.

### Rate Limiting Middleware

`app/middleware.py`

Limits the number of requests from each client to prevent excessive API usage.

### FastAPI Application

`app/main.py`

Provides the authentication analysis endpoint.

### Tests

`tests/test_middleware.py`

Tests normal requests and rate-limit behavior.

### Documentation

`docs/llm_integration.md`

Describes the architecture, security controls, error handling, rate limiting, testing, limitations, and future improvements.

## Running the Application

Install dependencies:

pip install -r requirements.txt

Create a `.env` file containing:

OPENAI_API_KEY=your_api_key

Run the server:

uvicorn app.main:app --reload

The API will be available at:

http://127.0.0.1:8000

FastAPI documentation:

http://127.0.0.1:8000/docs

## Running Tests

Run:

pytest

## Security Design

The LLM only provides analysis and recommendations.

It cannot:

- Grant access
- Revoke access
- Bypass MFA
- Generate authentication secrets

Final access decisions remain under deterministic application policies.