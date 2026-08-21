# SecureApp — Prompt Template Rationale

## 1. Login Anomaly Detection

This prompt is designed to detect suspicious login activity by comparing current login information with historical user behavior.

The structured output makes the AI response consistent and easier for security systems or administrators to interpret. The AI provides a risk level and recommendation but does not directly grant or deny access.

This is important because authentication decisions should remain under deterministic security controls such as MFA and security policies.

## 2. User Behavior Analysis

This prompt focuses on activity after successful authentication.

A compromised account may still pass normal authentication, so monitoring user behavior provides an additional security layer. The prompt analyzes unusual resource access, activity patterns, and data usage.

The AI produces a risk assessment and recommended action while leaving the final decision to the security system or administrator.

## 3. AI-Assisted Access Review

This prompt helps administrators identify excessive or unnecessary permissions.

It compares user roles, permissions, and access history to identify possible violations of the least-privilege principle. It can reduce the manual effort required during access reviews.

The AI only recommends changes. Permission modifications remain under administrator control and RBAC enforcement.

## Overall Design Principles

All three prompts follow the same structure:

1. Context
2. Clear AI instructions
3. Relevant input factors
4. Defined output format
5. Security constraints

This structure improves consistency, reduces ambiguous responses, and makes the prompts easier to evaluate.

AI is used for analysis and recommendations rather than directly enforcing security decisions.