import { Routes, Route, Navigate } from "react-router-dom";

import ProtectedRoute from "@/routes/ProtectedRoute";
import DashboardLayout from "@/layouts/DashboardLayout";

import LoginPage from "@/features/auth/LoginPage";
import DashboardPage from "@/pages/Dashboard";
import EmployeesPage from "@/features/employees/EmployeesPage";
import DepartmentsPage from "@/features/departments/DepartmentsPage";
import AttendancePage from "@/features/attendance/AttendancePage";
import LeavesPage from "@/features/leaves/LeavesPage";
import PayrollPage from "@/features/payroll/PayrollPage";
import PerformancePage from "@/features/performance/PerformancePage";
import ForbiddenPage from "@/pages/Forbidden";
import NotFoundPage from "@/pages/NotFound";

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<LoginPage />} />
      <Route path="/forbidden" element={<ForbiddenPage />} />

      <Route
        path="/"
        element={
          <ProtectedRoute>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route index element={<Navigate to="/dashboard" replace />} />
        <Route path="dashboard" element={<DashboardPage />} />
        <Route path="employees" element={<EmployeesPage />} />
        <Route
          path="departments"
          element={
            <ProtectedRoute roles={["ADMIN", "HR"]}>
              <DepartmentsPage />
            </ProtectedRoute>
          }
        />
        <Route path="attendance" element={<AttendancePage />} />
        <Route path="leaves" element={<LeavesPage />} />
        <Route
          path="payroll"
          element={<PayrollPage />}
        />
        <Route path="performance" element={<PerformancePage />} />
      </Route>

      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
}
