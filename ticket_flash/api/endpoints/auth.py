"""
Authentication API endpoints.
"""

from aiohttp import web

from .. import PATH_V1
from . import Endpoint, register_endpoint, validate_data

AUTH_PATH = PATH_V1 + "/auth"


@register_endpoint
class Login(Endpoint):
    """
    User authentication.
    """

    path = AUTH_PATH + "/login"

    async def post(self, request: web.Request) -> web.Response:
        """Authenticates a user, creates a session and returns the session token."""
        # validated_request = await validate_data(LoginRequest, request)
        pass

    def register(self) -> list[web.RouteDef]:
        return [
            web.post(self.path, self.post),
        ]
