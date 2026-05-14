import { useState } from "react";
import {
  Box, Button, Dialog, DialogActions, DialogContent, DialogTitle,
  Stack, TextField, Typography,
} from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";
import { useSnackbar } from "notistack";

import {
  useCreateDepartmentMutation,
  useListDepartmentsQuery,
} from "./departmentsApi";
import type { Department } from "@/types";

export default function DepartmentsPage() {
  const { data, isFetching } = useListDepartmentsQuery();
  const [createDepartment, { isLoading: creating }] = useCreateDepartmentMutation();
  const { enqueueSnackbar } = useSnackbar();

  const [open, setOpen] = useState(false);
  const [form, setForm] = useState({ name: "", code: "", description: "" });

  const handleCreate = async () => {
    try {
      await createDepartment(form).unwrap();
      enqueueSnackbar("Department created", { variant: "success" });
      setOpen(false);
      setForm({ name: "", code: "", description: "" });
    } catch {
      enqueueSnackbar("Failed to create department", { variant: "error" });
    }
  };

  const columns: GridColDef<Department>[] = [
    { field: "name", headerName: "Name", flex: 1 },
    { field: "code", headerName: "Code", width: 120 },
    { field: "employee_count", headerName: "Employees", width: 130 },
    { field: "description", headerName: "Description", flex: 1 },
  ];

  return (
    <Box>
      <Stack direction="row" justifyContent="space-between" alignItems="center" sx={{ mb: 2 }}>
        <Typography variant="h5" sx={{ fontWeight: 700 }}>Departments</Typography>
        <Button variant="contained" onClick={() => setOpen(true)}>+ New department</Button>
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
        <DialogTitle>Create department</DialogTitle>
        <DialogContent>
          <Stack spacing={2} sx={{ mt: 1 }}>
            <TextField label="Name" value={form.name}
              onChange={(e) => setForm({ ...form, name: e.target.value })} />
            <TextField label="Code" value={form.code}
              onChange={(e) => setForm({ ...form, code: e.target.value.toUpperCase() })} />
            <TextField label="Description" multiline rows={3}
              value={form.description}
              onChange={(e) => setForm({ ...form, description: e.target.value })} />
          </Stack>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setOpen(false)}>Cancel</Button>
          <Button variant="contained" onClick={handleCreate} disabled={creating}>
            Create
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
}
