import base64
import jwt

from django.conf import settings
from django.contrib.auth import get_user_model

from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import AuthenticationFailed as SimpleJWTAuthenticationFailed


User = get_user_model()


class DualJWTAuthentication(JWTAuthentication):

    def authenticate(self, request):
        """
        First try existing Django SimpleJWT authentication.
        If that fails, try Spring Boot JWT authentication.
        """

        try:
            django_authentication = super().authenticate(request)

            if django_authentication is not None:
                return django_authentication

            return None

        except SimpleJWTAuthenticationFailed as django_error:

            header = self.get_header(request)

            if header is None:
                raise django_error

            raw_token = self.get_raw_token(header)

            if raw_token is None:
                raise django_error

            return self.authenticate_spring_jwt(raw_token)

    def authenticate_spring_jwt(self, raw_token):
        """
        Validate a Spring Boot JWT and resolve its Django user.
        """

        try:
            encoded_secret = settings.SPRING_JWT_SECRET

            if not encoded_secret:
                raise AuthenticationFailed(
                    "Spring Boot JWT secret is not configured."
                )

            secret_bytes = base64.b64decode(
                encoded_secret,
                validate=True
            )

            if len(secret_bytes) < 32:
                raise AuthenticationFailed(
                    "Spring Boot JWT secret must contain at least 32 bytes."
                )

            payload = jwt.decode(
                raw_token,
                secret_bytes,
                algorithms=["HS256"],
                options={
                    "require": ["exp", "sub"]
                }
            )

            if payload.get("token_type") != "access":
                raise AuthenticationFailed(
                    "Only access tokens are accepted."
                )

            email = payload.get("sub")

            if not email:
                raise AuthenticationFailed(
                    "JWT subject is missing."
                )

            user = User.objects.get(email=email)

            if not user.is_active:
                raise AuthenticationFailed(
                    "User account is inactive."
                )

            return (user, payload)

        except AuthenticationFailed:
            raise

        except jwt.InvalidTokenError:
            raise AuthenticationFailed(
                "Invalid or expired Spring Boot JWT."
            )

        except User.DoesNotExist:
            raise AuthenticationFailed(
                "No user found for this JWT."
            )

        except (ValueError, TypeError):
            raise AuthenticationFailed(
                "Invalid Spring Boot JWT configuration or token."
            )
