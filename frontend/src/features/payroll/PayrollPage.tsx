import { useState } from "react";
import {
  Box, Button, MenuItem, Stack, TextField, Typography,
} from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";
import { useSnackbar } from "notistack";

import {
  useGeneratePayrollMutation,
  useListPayPeriodsQuery,
  useListPayslipsQuery,
} from "./payrollApi";
import { useAppSelector } from "@/app/hooks";
import type { Payslip } from "@/types";

export default function PayrollPage() {
  const user = useAppSelector((s) => s.auth.user);
  const isPrivileged = user && ["ADMIN", "HR"].includes(user.role);

  const periods = useListPayPeriodsQuery();
  const [periodId, setPeriodId] = useState("");
  const { data, isFetching } = useListPayslipsQuery(
    periodId ? { period: periodId } : undefined
  );
  const [generate, { isLoading: gen }] = useGeneratePayrollMutation();
  const { enqueueSnackbar } = useSnackbar();

  const handleGenerate = async () => {
    if (!periodId) return enqueueSnackbar("Choose a pay period first", { variant: "warning" });
    try {
      const res = await generate({ period: periodId }).unwrap();
      enqueueSnackbar(res.detail, { variant: "success" });
    } catch {
      enqueueSnackbar("Generation failed", { variant: "error" });
    }
  };

  const columns: GridColDef<Payslip>[] = [
    { field: "employee_code", headerName: "Code", width: 130 },
    { field: "employee_name", headerName: "Employee", flex: 1 },
    { field: "period_label", headerName: "Period", width: 130 },
    { field: "basic", headerName: "Basic", width: 120 },
    { field: "allowances", headerName: "Allowances", width: 130 },
    { field: "deductions", headerName: "Deductions", width: 130 },
    { field: "tax", headerName: "Tax", width: 110 },
    {
      field: "net_pay", headerName: "Net Pay (NPR)", width: 160,
      valueFormatter: (v) => Number(v ?? 0).toLocaleString("en-IN"),
    },
  ];

  return (
    <Box>
      <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
        <Typography variant="h5" sx={{ fontWeight: 700 }}>Payroll</Typography>
        <Stack direction="row" spacing={1}>
          <TextField select size="small" label="Period" sx={{ minWidth: 180 }}
            value={periodId} onChange={(e) => setPeriodId(e.target.value)}>
            <MenuItem value="">All periods</MenuItem>
            {(periods.data?.results ?? []).map((p) => (
              <MenuItem key={p.id} value={p.id}>{p.year}-{String(p.month).padStart(2, "0")}</MenuItem>
            ))}
          </TextField>
          {isPrivileged && (
            <Button variant="contained" disabled={gen} onClick={handleGenerate}>
              Generate payslips
            </Button>
          )}
        </Stack>
      </Stack>

      <Box sx={{ height: 560, bgcolor: "background.paper" }}>
        <DataGrid
          rows={data?.results ?? []}
          columns={columns}
          loading={isFetching}
          getRowId={(r) => r.id}
          disableRowSelectionOnClick
        />
      </Box>
    </Box>
  );
}
