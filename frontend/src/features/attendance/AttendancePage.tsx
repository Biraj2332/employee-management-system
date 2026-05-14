import { Box, Button, Card, CardContent, Chip, Stack, Typography } from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";
import { useSnackbar } from "notistack";

import {
  useCheckInMutation, useCheckOutMutation, useListAttendanceQuery,
} from "./attendanceApi";
import type { Attendance } from "@/types";

export default function AttendancePage() {
  const { data, isFetching } = useListAttendanceQuery();
  const [checkIn, { isLoading: ci }] = useCheckInMutation();
  const [checkOut, { isLoading: co }] = useCheckOutMutation();
  const { enqueueSnackbar } = useSnackbar();

  const handle = async (fn: () => Promise<unknown>, ok: string) => {
    try {
      await fn();
      enqueueSnackbar(ok, { variant: "success" });
    } catch (e: unknown) {
      const msg = (e as { data?: { message?: string } })?.data?.message ?? "Action failed";
      enqueueSnackbar(msg, { variant: "error" });
    }
  };

  const columns: GridColDef<Attendance>[] = [
    { field: "date", headerName: "Date", width: 130 },
    { field: "employee_code", headerName: "Code", width: 130 },
    { field: "employee_name", headerName: "Employee", flex: 1 },
    { field: "check_in", headerName: "Check-in", width: 200 },
    { field: "check_out", headerName: "Check-out", width: 200 },
    { field: "hours_worked", headerName: "Hours", width: 100 },
    {
      field: "status", headerName: "Status", width: 130,
      renderCell: ({ value }) => <Chip size="small" label={value} />,
    },
  ];

  return (
    <Box>
      <Typography variant="h5" sx={{ fontWeight: 700, mb: 2 }}>Attendance</Typography>

      <Card sx={{ mb: 2 }}>
        <CardContent>
          <Stack direction="row" spacing={2} alignItems="center">
            <Typography sx={{ flex: 1 }}>Mark your attendance for today.</Typography>
            <Button variant="contained" disabled={ci}
              onClick={() => handle(() => checkIn().unwrap(), "Checked in")}>
              Check in
            </Button>
            <Button variant="outlined" disabled={co}
              onClick={() => handle(() => checkOut().unwrap(), "Checked out")}>
              Check out
            </Button>
          </Stack>
        </CardContent>
      </Card>

      <Box sx={{ height: 540, bgcolor: "background.paper" }}>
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
