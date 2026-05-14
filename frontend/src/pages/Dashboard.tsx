import { Card, CardContent, Grid, Typography } from "@mui/material";

import { useListEmployeesQuery } from "@/features/employees/employeesApi";
import { useListLeaveRequestsQuery } from "@/features/leaves/leavesApi";
import { useListDepartmentsQuery } from "@/features/departments/departmentsApi";
import { useAppSelector } from "@/app/hooks";

interface StatProps {
  title: string;
  value: number | string;
}

function StatCard({ title, value }: StatProps) {
  return (
    <Card>
      <CardContent>
        <Typography variant="overline" color="text.secondary">{title}</Typography>
        <Typography variant="h4" sx={{ fontWeight: 700, mt: 1 }}>{value}</Typography>
      </CardContent>
    </Card>
  );
}

export default function DashboardPage() {
  const user = useAppSelector((s) => s.auth.user);
  const employees = useListEmployeesQuery();
  const leaves = useListLeaveRequestsQuery({ status: "PENDING" });
  const departments = useListDepartmentsQuery();

  return (
    <div>
      <Typography variant="h4" sx={{ fontWeight: 700, mb: 1 }}>
        Namaste, {user?.first_name || "there"} 🙏
      </Typography>
      <Typography color="text.secondary" sx={{ mb: 3 }}>
        Overview of your organization at a glance.
      </Typography>

      <Grid container spacing={2}>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Employees" value={employees.data?.count ?? "—"} />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Departments" value={departments.data?.count ?? "—"} />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Pending Leaves" value={leaves.data?.count ?? "—"} />
        </Grid>
        <Grid item xs={12} sm={6} md={3}>
          <StatCard title="Your Role" value={user?.role ?? "—"} />
        </Grid>
      </Grid>
    </div>
  );
}
