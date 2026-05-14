import { useState } from "react";
import {
  Box, Button, Chip, Dialog, DialogActions, DialogContent, DialogTitle,
  MenuItem, Stack, TextField, Typography,
} from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";
import { useSnackbar } from "notistack";

import {
  useCreateLeaveRequestMutation,
  useDecideLeaveMutation,
  useListLeaveRequestsQuery,
  useListLeaveTypesQuery,
} from "./leavesApi";
import { useAppSelector } from "@/app/hooks";
import type { LeaveRequest } from "@/types";

export default function LeavesPage() {
  const user = useAppSelector((s) => s.auth.user);
  const isPrivileged = user && ["ADMIN", "HR", "MANAGER"].includes(user.role);

  const { data, isFetching } = useListLeaveRequestsQuery();
  const types = useListLeaveTypesQuery();
  const [create, { isLoading: creating }] = useCreateLeaveRequestMutation();
  const [decide] = useDecideLeaveMutation();
  const { enqueueSnackbar } = useSnackbar();

  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({
    leave_type: "", start_date: "", end_date: "", reason: "",
  });

  const handleCreate = async () => {
    try {
      await create(form).unwrap();
      enqueueSnackbar("Leave requested", { variant: "success" });
      setOpen(false);
    } catch {
      enqueueSnackbar("Failed to submit", { variant: "error" });
    }
  };

  const handleDecide = async (id: string, decision: "APPROVED" | "REJECTED") => {
    try {
      await decide({ id, decision }).unwrap();
      enqueueSnackbar(`Leave ${decision.toLowerCase()}`, { variant: "success" });
    } catch {
      enqueueSnackbar("Action failed", { variant: "error" });
    }
  };

  const columns: GridColDef<LeaveRequest>[] = [
    { field: "employee_name", headerName: "Employee", flex: 1 },
    { field: "leave_type_name", headerName: "Type", width: 150 },
    { field: "start_date", headerName: "Start", width: 120 },
    { field: "end_date", headerName: "End", width: 120 },
    { field: "days", headerName: "Days", width: 80 },
    {
      field: "status", headerName: "Status", width: 130,
      renderCell: ({ value }) => (
        <Chip size="small" label={value}
          color={value === "APPROVED" ? "success"
            : value === "REJECTED" ? "error"
            : value === "PENDING" ? "warning" : "default"} />
      ),
    },
    {
      field: "actions", headerName: "Actions", width: 220, sortable: false,
      renderCell: ({ row }) =>
        isPrivileged && row.status === "PENDING" ? (
          <Stack direction="row" spacing={1}>
            <Button size="small" variant="contained"
              onClick={() => handleDecide(row.id, "APPROVED")}>Approve</Button>
            <Button size="small" color="error" variant="outlined"
              onClick={() => handleDecide(row.id, "REJECTED")}>Reject</Button>
          </Stack>
        ) : null,
    },
  ];

  return (
    <Box>
      <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
        <Typography variant="h5" sx={{ fontWeight: 700 }}>Leaves</Typography>
        <Button variant="contained" onClick={() => setOpen(true)}>+ Request leave</Button>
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

      <Dialog open={open} onClose={() => setOpen(false)} fullWidth maxWidth="sm">
        <DialogTitle>Request leave</DialogTitle>
        <DialogContent>
          <Stack spacing={2} sx={{ mt: 1 }}>
            <TextField select label="Leave type" value={form.leave_type}
              onChange={(e) => setForm({ ...form, leave_type: e.target.value })}>
              {(types.data?.results ?? []).map((t) => (
                <MenuItem key={t.id} value={t.id}>{t.name}</MenuItem>
              ))}
            </TextField>
            <TextField type="date" label="Start date" InputLabelProps={{ shrink: true }}
              value={form.start_date}
              onChange={(e) => setForm({ ...form, start_date: e.target.value })} />
            <TextField type="date" label="End date" InputLabelProps={{ shrink: true }}
              value={form.end_date}
              onChange={(e) => setForm({ ...form, end_date: e.target.value })} />
            <TextField label="Reason" multiline rows={3} value={form.reason}
              onChange={(e) => setForm({ ...form, reason: e.target.value })} />
          </Stack>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Cancel</Button>
          <Button variant="contained" onClick={handleCreate} disabled={creating}>Submit</Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}
