from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from rest_framework import serializers

from apps.accounts.serializers import UserSerializer
from apps.common.permissions import Roles
from apps.departments.models import Department, Designation

from .models import Employee, EmployeeDocument

User = get_user_model()


class EmployeeDocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDocument
        fields = ("id", "employee", "doc_type", "title", "file", "created_at")
        read_only_fields = ("id", "created_at")


class EmployeeSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    documents = EmployeeDocumentSerializer(many=True, read_only=True)
    department_name = serializers.CharField(source="department.name", read_only=True)
    designation_title = serializers.CharField(source="designation.title", read_only=True)
    manager_name = serializers.SerializerMethodField()

    class Meta:
        model = Employee
        fields = (
            "id", "employee_code", "user",
            "department", "department_name",
            "designation", "designation_title",
            "manager", "manager_name",
            "phone", "gender", "date_of_birth", "date_of_joining",
            "status", "address", "city", "country",
            "base_salary", "avatar", "documents",
            "created_at", "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at",
                            "department_name", "designation_title", "manager_name")

    def get_manager_name(self, obj):
        return obj.manager.user.full_name if obj.manager else None


class EmployeeCreateSerializer(serializers.ModelSerializer):
    """Creates an Employee plus its underlying User in a single atomic call."""

    email = serializers.EmailField(write_only=True)
    first_name = serializers.CharField(write_only=True)
    last_name = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True, validators=[validate_password])
    role = serializers.ChoiceField(choices=Roles.CHOICES, write_only=True, default=Roles.EMPLOYEE)

    department = serializers.PrimaryKeyRelatedField(queryset=Department.objects.all())
    designation = serializers.PrimaryKeyRelatedField(queryset=Designation.objects.all())

    class Meta:
        model = Employee
        fields = (
            "employee_code", "email", "first_name", "last_name", "password", "role",
            "department", "designation", "manager",
            "phone", "gender", "date_of_birth", "date_of_joining",
            "address", "city", "country", "base_salary",
        )

    def validate(self, attrs):
        if attrs["designation"].department_id != attrs["department"].id:
            raise serializers.ValidationError(
                {"designation": "Designation must belong to the chosen department."}
            )
        return attrs

    @transaction.atomic
    def create(self, validated):
        user = User.objects.create_user(
            email=validated.pop("email"),
            password=validated.pop("password"),
            first_name=validated.pop("first_name"),
            last_name=validated.pop("last_name"),
            role=validated.pop("role"),
        )
        return Employee.objects.create(user=user, **validated)

    def to_representation(self, instance):
        return EmployeeSerializer(instance, context=self.context).data
