import time

from fastapi import Request
from fastapi.responses import JSONResponse


class RateLimitMiddleware:
    """
    Simple in-memory rate limiter.

    Each client is allowed a fixed number of requests
    during a rolling time window.
    """

    def __init__(
        self,
        app,
        max_requests: int = 10,
        window_seconds: int = 60,
    ):
        self.app = app
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}

    async def __call__(self, scope, receive, send):

        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        client = scope.get("client")

        if client:
            client_ip = client[0]
        else:
            client_ip = "unknown"

        current_time = time.time()

        request_times = self.requests.get(client_ip, [])

        request_times = [
            timestamp
            for timestamp in request_times
            if current_time - timestamp < self.window_seconds
        ]

        if len(request_times) >= self.max_requests:

            response = JSONResponse(
                status_code=429,
                content={
                    "error": "rate_limit_exceeded",
                    "message": "Too many requests. Please try again later."
                }
            )

            await response(scope, receive, send)
            return

        request_times.append(current_time)
        self.requests[client_ip] = request_times

        await self.app(scope, receive, send)