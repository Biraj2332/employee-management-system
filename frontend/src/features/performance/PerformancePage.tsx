import { Box, Chip, Rating, Typography } from "@mui/material";
import { DataGrid, GridColDef } from "@mui/x-data-grid";

import { useListReviewsQuery } from "./performanceApi";
import type { PerformanceReview } from "@/types";

export default function PerformancePage() {
  const { data, isFetching } = useListReviewsQuery();

  const columns: GridColDef<PerformanceReview>[] = [
    { field: "employee_name", headerName: "Employee", flex: 1 },
    { field: "period_year", headerName: "Year", width: 90 },
    {
      field: "cycle", headerName: "Cycle", width: 110,
      renderCell: ({ value }) => <Chip size="small" label={value} />,
    },
    {
      field: "rating", headerName: "Rating", width: 160,
      renderCell: ({ value }) => <Rating value={Number(value)} readOnly size="small" />,
    },
    { field: "reviewer_email", headerName: "Reviewer", flex: 1 },
    { field: "comments", headerName: "Comments", flex: 1 },
  ];

  return (
    <Box>
      <Typography variant="h5" sx={{ fontWeight: 700, mb: 2 }}>Performance reviews</Typography>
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
