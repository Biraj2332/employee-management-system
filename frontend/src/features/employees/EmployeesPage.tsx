import { useState } from "react";
import {
  Box, Button, IconButton, Stack, TextField, Tooltip, Typography, Chip,
} from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";
import RefreshIcon from "@mui/icons-material/Refresh";

import { useListEmployeesQuery } from "./employeesApi";
import type { Employee } from "@/types";

export default function EmployeesPage() {
  const [page, setPage] = useState(0);
  const [pageSize] = useState(20);
  const [search, setSearch] = useState("");

  const { data, isFetching, refetch } = useListEmployeesQuery({
    page: page + 1,
    search: search || undefined,
  });

  const columns: GridColDef<Employee>[] = [
    { field: "employee_code", headerName: "Code", width: 130 },
    {
      field: "name",
      headerName: "Name",
      flex: 1,
      valueGetter: (_v, row) => row.user?.full_name,
    },
    {
      field: "email",
      headerName: "Email",
      flex: 1,
      valueGetter: (_v, row) => row.user?.email,
    },
    { field: "department_name", headerName: "Department", width: 160 },
    { field: "designation_title", headerName: "Designation", width: 200 },
    {
      field: "status", headerName: "Status", width: 130,
      renderCell: ({ value }) => (
        <Chip
          label={value}
          size="small"
          color={value === "ACTIVE" ? "success" : value === "ON_LEAVE" ? "warning" : "default"}
        />
      ),
    },
    {
      field: "base_salary", headerName: "Salary (NPR)", width: 150,
      valueFormatter: (v) => Number(v ?? 0).toLocaleString("en-IN"),
    },
  ];

  return (
    <Box>
      <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
        <Typography variant="h5" sx={{ fontWeight: 700 }}>Employees</Typography>
        <Stack direction="row" spacing={1}>
          <TextField
            size="small" placeholder="Search…"
            value={search} onChange={(e) => setSearch(e.target.value)}
          />
          <Tooltip title="Refresh">
            <IconButton onClick={() => refetch()}><RefreshIcon /></IconButton>
          </Tooltip>
          <Button variant="contained" disabled>+ New employee</Button>
        </Stack>
      </Stack>

      <Box sx={{ height: 600, bgcolor: "background.paper" }}>
        <DataGrid
          rows={data?.results ?? []}
          columns={columns}
          loading={isFetching}
          pagination
          paginationMode="server"
          rowCount={data?.count ?? 0}
          paginationModel={{ page, pageSize }}
          onPaginationModelChange={(m) => setPage(m.page)}
          pageSizeOptions={[pageSize]}
          disableRowSelectionOnClick
          getRowId={(r) => r.id}
        />
      </Box>
    </Box>
  );
}
