import os
from openai import AsyncOpenAI


class LLMService:
    """Handles communication with the LLM provider."""

    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise RuntimeError(
                "OPENAI_API_KEY is not configured."
            )

        self.client = AsyncOpenAI(api_key=api_key)

    async def analyze_login_risk(self, login_data: dict) -> str:
        """
        Ask the LLM to analyze authentication activity.

        The LLM provides a recommendation only.
        It does not grant or deny access.
        """

        prompt = f"""
You are a cybersecurity assistant for SecureApp.

Analyze the following login activity:

User ID: {login_data.get("user_id")}
Login time: {login_data.get("login_time")}
Location: {login_data.get("location")}
IP address: {login_data.get("ip_address")}
Device: {login_data.get("device")}
Failed attempts: {login_data.get("failed_attempts")}
Normal login pattern: {login_data.get("normal_pattern")}

Determine whether the activity appears normal or suspicious.

Return:

Risk Level: LOW / MEDIUM / HIGH

Risk Indicators:
- Indicator 1
- Indicator 2

Reason:
Brief explanation.

Recommended Action:
ALLOW / REQUEST_MFA / SECURITY_REVIEW

Security rules:
- Do not grant or deny access.
- Do not bypass MFA.
- Do not generate passwords or MFA codes.
- The final security decision remains with SecureApp's deterministic policy engine.
"""

        try:
            response = await self.client.responses.create(
                model="gpt-5.6",
                input=prompt
            )

            return response.output_text

        except Exception as exc:
            raise RuntimeError(
                "LLM service is temporarily unavailable."
            ) from exc