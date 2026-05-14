import { Box, Button, Typography } from "@mui/material";
import { Link } from "react-router-dom";

export default function ForbiddenPage() {
  return (
    <Box sx={{ p: 6, textAlign: "center" }}>
      <Typography variant="h3" sx={{ fontWeight: 800 }}>403</Typography>
      <Typography variant="h6" sx={{ mb: 2 }}>You do not have access to this resource.</Typography>
      <Button variant="contained" component={Link} to="/dashboard">Back to dashboard</Button>
    </Box>
  );
}
