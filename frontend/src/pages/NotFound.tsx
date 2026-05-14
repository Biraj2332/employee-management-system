import { Box, Button, Typography } from "@mui/material";
import { Link } from "react-router-dom";

export default function NotFoundPage() {
  return (
    <Box sx={{ p: 6, textAlign: "center" }}>
      <Typography variant="h3" sx={{ fontWeight: 800 }}>404</Typography>
      <Typography variant="h6" sx={{ mb: 2 }}>Page not found.</Typography>
      <Button variant="contained" component={Link} to="/dashboard">Go home</Button>
    </Box>
  );
}
