from typing import Any

from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models

from apps.auths.constants import (
    EMAIL_REQUIRED_ERROR,
    FIRST_NAME_MAX_LENGTH,
    LAST_NAME_MAX_LENGTH,
    SUPERUSER_IS_STAFF_ERROR,
    SUPERUSER_IS_SUPERUSER_ERROR,
)


class UserManager(BaseUserManager):
    """Manager for the custom User model with email as the login field."""

    def create_user(
        self,
        email: str,
        first_name: str,
        last_name: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> 'User':
        if not email:
            raise ValueError(EMAIL_REQUIRED_ERROR)
        email = self.normalize_email(email).lower()
        user = self.model(
            email=email,
            first_name=first_name,
            last_name=last_name,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(
        self,
        email: str,
        first_name: str,
        last_name: str,
        password: str | None = None,
        **extra_fields: Any,
    ) -> 'User':
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError(SUPERUSER_IS_STAFF_ERROR)
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(SUPERUSER_IS_SUPERUSER_ERROR)

        return self.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            password=password,
            **extra_fields,
        )


class User(AbstractBaseUser, PermissionsMixin):
    """Custom user model that uses email instead of username."""

    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=FIRST_NAME_MAX_LENGTH)
    last_name = models.CharField(max_length=LAST_NAME_MAX_LENGTH)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name']

    def __str__(self) -> str:
        return self.email
