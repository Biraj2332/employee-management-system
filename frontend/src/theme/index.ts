import { createTheme } from "@mui/material/styles";

export const theme = createTheme({
  palette: {
    mode: "light",
    primary: { main: "#0f172a" },     // slate-900
    secondary: { main: "#dc2626" },   // Nepal flag crimson
    background: { default: "#f8fafc" },
  },
  shape: { borderRadius: 10 },
  typography: {
    fontFamily: `"Inter", "Roboto", "Helvetica", "Arial", sans-serif`,
    h6: { fontWeight: 600 },
  },
  components: {
    MuiButton: {
      styleOverrides: { root: { textTransform: "none", fontWeight: 600 } },
    },
    MuiAppBar: {
      styleOverrides: { root: { boxShadow: "0 1px 2px rgba(0,0,0,0.06)" } },
    },
  },
});
