# SecureApp — Prompt Template Rationale

## 1. Login Anomaly Detection

### Purpose

The first prompt detects suspicious login attempts by comparing the current login with the user's historical behavior.

### Why These Inputs Were Selected

Location, IP address, device, login time, and failed attempts can reveal unusual authentication activity. Historical behavior provides a baseline for identifying changes.

### Why the Output Is Structured

The prompt requires a risk level, risk factors, recommended action, and explanation. This makes the response consistent and easier for security administrators or downstream systems to interpret.

### Security Consideration

The AI does not directly approve or reject a login. It can recommend MFA or security review, while the existing authentication and security policies remain responsible for enforcement.

---

## 2. User Behavior Analysis

### Purpose

Successful authentication does not guarantee that the account is being used legitimately. This prompt analyzes activity after login to identify suspicious behavior.

### Why These Inputs Were Selected

The user's role, normal resources, access times, request frequency, and recently accessed data help determine whether current behavior is consistent with the user's normal responsibilities.

### Why the Output Is Structured

The output separates behavior status, risk level, suspicious activities, explanation, and recommended action. This allows security teams to understand what the AI detected and why.

### Security Consideration

The AI must not directly block users or modify permissions. Its output is advisory and should be evaluated by security policies or authorized administrators.

---

## 3. AI-Assisted Access Review

### Purpose

The third prompt helps administrators identify excessive, unused, or inappropriate permissions.

### Why These Inputs Were Selected

User roles, assigned permissions, access history, and resources used provide the information required to compare actual access with expected job responsibilities.

### Why the Output Is Structured

The template separates excessive permissions, unused permissions, sensitive access, risk level, and recommended action. This makes access reviews more systematic.

### Security Consideration

The AI cannot directly grant or revoke permissions. Final authorization decisions remain with the RBAC system and authorized administrators.

---

# Overall Prompt Design Rationale

All three templates follow a common structure:

1. Scenario and context
2. Input information
3. Clear AI role
4. Step-by-step instructions
5. Required output format
6. Security constraints

This structure improves clarity and consistency while reducing ambiguous AI responses.

The templates also follow an important cybersecurity principle: AI should assist with detection, analysis, and recommendations, while deterministic security controls remain responsible for authentication and authorization enforcement.

---

# Revision Based on Feedback

The templates were refined to address potential ambiguity by:

- Adding explicit input fields
- Defining fixed output categories
- Adding explanations for AI recommendations
- Separating AI analysis from security enforcement
- Adding security constraints to every prompt
- Using authentication and access-control scenarios directly relevant to SecureApp