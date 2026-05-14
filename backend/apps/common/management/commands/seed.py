"""Seed the database with Nepal-themed sample data."""
from __future__ import annotations

import datetime as dt
import random
from decimal import Decimal
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

KTM = ZoneInfo("Asia/Kathmandu")

from apps.attendance.models import Attendance
from apps.common.permissions import Roles
from apps.departments.models import Department, Designation
from apps.employees.models import Employee
from apps.leaves.models import LeaveRequest, LeaveType
from apps.payroll.models import PayPeriod, Payslip
from apps.performance.models import PerformanceReview

User = get_user_model()

DEPARTMENTS = [
    {"name": "Engineering", "code": "ENG", "designations": [
        ("Software Engineer", 1),
        ("Senior Software Engineer", 2),
        ("Engineering Manager", 3),
    ]},
    {"name": "Human Resources", "code": "HR", "designations": [
        ("HR Officer", 1),
        ("HR Manager", 2),
    ]},
    {"name": "Finance", "code": "FIN", "designations": [
        ("Accountant", 1),
        ("Finance Manager", 2),
    ]},
    {"name": "Sales", "code": "SAL", "designations": [
        ("Sales Executive", 1),
        ("Sales Manager", 2),
    ]},
]

NEPALI_FIRST_NAMES = [
    "Aarav", "Bibek", "Sushmita", "Anjali", "Prakash", "Saraswati", "Rohan",
    "Manisha", "Suman", "Pratiksha", "Nirajan", "Sita", "Hari", "Rajesh",
    "Sabina", "Krishna", "Asmita", "Bishal", "Nabin", "Sangita",
]
NEPALI_LAST_NAMES = [
    "Shrestha", "Tamang", "Magar", "Adhikari", "Karki", "Thapa", "Bhandari",
    "Gurung", "Rai", "Limbu", "Sharma", "Pandey", "Khatri", "Lama", "KC",
]
KAVRE_VILLAGES = ["Panauti", "Banepa", "Dhulikhel", "Khopasi", "Namobuddha"]


def rand_email(first: str, last: str, idx: int) -> str:
    return f"{first.lower()}.{last.lower()}{idx}@ems.np"


class Command(BaseCommand):
    help = "Seed the database with Nepal-themed sample data."

    @transaction.atomic
    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding database…"))

        # 1) Admin
        admin, created = User.objects.get_or_create(
            email="admin@ems.np",
            defaults={"first_name": "System", "last_name": "Admin",
                      "role": Roles.ADMIN, "is_staff": True, "is_superuser": True},
        )
        if created:
            admin.set_password("Admin@12345")
            admin.save()
            self.stdout.write(self.style.SUCCESS("  Admin user: admin@ems.np / Admin@12345"))

        # 2) HR user
        hr, created = User.objects.get_or_create(
            email="hr@ems.np",
            defaults={"first_name": "Pratiksha", "last_name": "Shrestha", "role": Roles.HR},
        )
        if created:
            hr.set_password("Hr@12345")
            hr.save()

        # 3) Departments + designations
        dept_objects: dict[str, Department] = {}
        for d in DEPARTMENTS:
            dept, _ = Department.objects.get_or_create(
                code=d["code"], defaults={"name": d["name"]}
            )
            dept_objects[d["code"]] = dept
            for title, level in d["designations"]:
                Designation.objects.get_or_create(
                    department=dept, title=title, defaults={"level": level}
                )

        # 4) Leave types
        for name, days, paid in [
            ("Annual Leave", 18, True),
            ("Sick Leave", 12, True),
            ("Casual Leave", 8, True),
            ("Unpaid Leave", 0, False),
        ]:
            LeaveType.objects.get_or_create(name=name, defaults={"days_per_year": days, "paid": paid})

        # 5) Managers (one per department)
        managers: dict[str, Employee] = {}
        for code, dept in dept_objects.items():
            top_designation = dept.designations.order_by("-level").first()
            email = f"manager.{code.lower()}@ems.np"
            user, created = User.objects.get_or_create(
                email=email,
                defaults={"first_name": random.choice(NEPALI_FIRST_NAMES),
                          "last_name": random.choice(NEPALI_LAST_NAMES),
                          "role": Roles.MANAGER},
            )
            if created:
                user.set_password("Manager@12345")
                user.save()
            emp, _ = Employee.objects.get_or_create(
                user=user,
                defaults={
                    "employee_code": f"EMS-MGR-{code}",
                    "department": dept,
                    "designation": top_designation,
                    "phone": f"98{random.randint(10000000, 99999999)}",
                    "gender": random.choice(["MALE", "FEMALE"]),
                    "date_of_birth": dt.date(1988, 1, 1),
                    "date_of_joining": dt.date(2020, 1, 15),
                    "address": f"{random.choice(KAVRE_VILLAGES)}, Kavrepalanchok",
                    "city": "Kathmandu",
                    "country": "Nepal",
                    "base_salary": Decimal("120000.00"),
                },
            )
            managers[code] = emp

        # 6) Employees (4 per department)
        emp_counter = 1
        for code, dept in dept_objects.items():
            designations = list(dept.designations.exclude(level=dept.designations.order_by("-level").first().level))
            if not designations:
                designations = list(dept.designations.all())
            for _ in range(4):
                first = random.choice(NEPALI_FIRST_NAMES)
                last = random.choice(NEPALI_LAST_NAMES)
                email = rand_email(first, last, emp_counter)
                user, created = User.objects.get_or_create(
                    email=email,
                    defaults={"first_name": first, "last_name": last, "role": Roles.EMPLOYEE},
                )
                if created:
                    user.set_password("Employee@12345")
                    user.save()
                Employee.objects.get_or_create(
                    user=user,
                    defaults={
                        "employee_code": f"EMS-{1000 + emp_counter}",
                        "department": dept,
                        "designation": random.choice(designations),
                        "manager": managers[code],
                        "phone": f"98{random.randint(10000000, 99999999)}",
                        "gender": random.choice(["MALE", "FEMALE"]),
                        "date_of_birth": dt.date(1995 + random.randint(0, 5), random.randint(1, 12), random.randint(1, 28)),
                        "date_of_joining": dt.date(2022, random.randint(1, 12), random.randint(1, 28)),
                        "address": f"{random.choice(KAVRE_VILLAGES)}, Kavrepalanchok",
                        "city": "Kathmandu",
                        "country": "Nepal",
                        "base_salary": Decimal(random.choice([45000, 55000, 65000, 80000])),
                    },
                )
                emp_counter += 1

        # 7) Sample attendance (last 5 working days for first 8 employees)
        today = dt.date.today()
        for emp in Employee.objects.all()[:8]:
            for offset in range(1, 6):
                day = today - dt.timedelta(days=offset)
                check_in = dt.datetime.combine(day, dt.time(9, random.randint(0, 30)), tzinfo=KTM)
                check_out = dt.datetime.combine(day, dt.time(17, random.randint(30, 59)), tzinfo=KTM)
                Attendance.objects.get_or_create(
                    employee=emp, date=day,
                    defaults={"check_in": check_in, "check_out": check_out,
                              "status": Attendance.Status.PRESENT},
                )

        # 8) Sample leave requests
        annual = LeaveType.objects.get(name="Annual Leave")
        for emp in Employee.objects.all()[:5]:
            LeaveRequest.objects.get_or_create(
                employee=emp,
                leave_type=annual,
                start_date=today + dt.timedelta(days=10),
                end_date=today + dt.timedelta(days=12),
                defaults={"reason": "Family function in Kavre."},
            )

        # 9) Pay period + payslips
        period, _ = PayPeriod.objects.get_or_create(year=today.year, month=today.month)
        for emp in Employee.objects.all():
            if Payslip.objects.filter(employee=emp, period=period).exists():
                continue
            basic = emp.base_salary
            allowances = (basic * Decimal("0.10")).quantize(Decimal("0.01"))
            tax = (basic * Decimal("0.10")).quantize(Decimal("0.01"))
            slip = Payslip(employee=emp, period=period,
                           basic=basic, allowances=allowances,
                           deductions=Decimal("0.00"), tax=tax)
            slip.compute()
            slip.save()

        # 10) Performance reviews for half the team
        for emp in list(Employee.objects.all())[:6]:
            PerformanceReview.objects.get_or_create(
                employee=emp, period_year=today.year, cycle="Q1",
                defaults={
                    "reviewer": admin,
                    "rating": random.randint(3, 5),
                    "strengths": "Reliable, communicates well in Nepali and English.",
                    "improvements": "Time management on cross-team projects.",
                    "goals": "Lead one initiative this quarter.",
                    "comments": "Solid contributor.",
                },
            )

        self.stdout.write(self.style.SUCCESS("Seeding complete."))
