export type Role = "ADMIN" | "HR" | "MANAGER" | "EMPLOYEE";

export interface User {
  id: string;
  email: string;
  first_name: string;
  last_name: string;
  full_name: string;
  role: Role;
  is_active: boolean;
  date_joined: string;
}

export interface Paginated<T> {
  count: number;
  page: number;
  page_size: number;
  total_pages: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface Department {
  id: string;
  name: string;
  code: string;
  description: string;
  employee_count?: number;
  designations?: Designation[];
  created_at: string;
  updated_at: string;
}

export interface Designation {
  id: string;
  title: string;
  level: number;
  department: string;
  department_name?: string;
}

export interface Employee {
  id: string;
  employee_code: string;
  user: User;
  department: string;
  department_name: string;
  designation: string;
  designation_title: string;
  manager: string | null;
  manager_name: string | null;
  phone: string;
  gender: string;
  date_of_birth: string | null;
  date_of_joining: string;
  status: "ACTIVE" | "ON_LEAVE" | "TERMINATED";
  address: string;
  city: string;
  country: string;
  base_salary: string;
  avatar: string | null;
}

export interface Attendance {
  id: string;
  employee: string;
  employee_code: string;
  employee_name: string;
  date: string;
  check_in: string | null;
  check_out: string | null;
  status: "PRESENT" | "ABSENT" | "LATE" | "HALF_DAY";
  remarks: string;
  hours_worked: number;
}

export interface LeaveType {
  id: string;
  name: string;
  days_per_year: number;
  paid: boolean;
}

export interface LeaveRequest {
  id: string;
  employee: string;
  employee_name: string;
  leave_type: string;
  leave_type_name: string;
  start_date: string;
  end_date: string;
  days: number;
  reason: string;
  status: "PENDING" | "APPROVED" | "REJECTED" | "CANCELLED";
  decided_by: string | null;
  decided_by_email: string | null;
  decided_at: string | null;
  decision_note: string;
}

export interface PayPeriod {
  id: string;
  year: number;
  month: number;
  locked: boolean;
}

export interface Payslip {
  id: string;
  employee: string;
  employee_code: string;
  employee_name: string;
  period: string;
  period_label: string;
  basic: string;
  allowances: string;
  deductions: string;
  tax: string;
  net_pay: string;
  currency: string;
  notes: string;
}

export interface PerformanceReview {
  id: string;
  employee: string;
  employee_name: string;
  reviewer: string;
  reviewer_email: string;
  period_year: number;
  cycle: "Q1" | "Q2" | "Q3" | "Q4" | "ANNUAL";
  rating: number;
  strengths: string;
  improvements: string;
  goals: string;
  comments: string;
}
