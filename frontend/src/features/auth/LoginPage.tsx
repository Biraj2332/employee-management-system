import { useNavigate, useLocation } from "react-router-dom";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { useSnackbar } from "notistack";
import {
  Box, Button, Card, CardContent, Container, Stack, TextField, Typography,
} from "@mui/material";

import { useAppDispatch } from "@/app/hooks";
import { setCredentials } from "./authSlice";
import { useLoginMutation } from "./authApi";

const schema = z.object({
  email: z.string().email("Enter a valid email"),
  password: z.string().min(6, "Min 6 characters"),
});
type FormValues = z.infer<typeof schema>;

export default function LoginPage() {
  const dispatch = useAppDispatch();
  const navigate = useNavigate();
  const location = useLocation();
  const { enqueueSnackbar } = useSnackbar();
  const [login, { isLoading }] = useLoginMutation();

  const { register, handleSubmit, formState: { errors } } = useForm<FormValues>({
    resolver: zodResolver(schema),
    defaultValues: { email: "admin@ems.np", password: "Admin@12345" },
  });

  const onSubmit = async (values: FormValues) => {
    try {
      const res = await login(values).unwrap();
      dispatch(setCredentials({ access: res.access, refresh: res.refresh, user: res.user }));
      const dest = (location.state as { from?: Location } | null)?.from?.pathname ?? "/dashboard";
      navigate(dest, { replace: true });
    } catch (err: unknown) {
      const msg = (err as { data?: { message?: string } })?.data?.message ?? "Invalid credentials";
      enqueueSnackbar(msg, { variant: "error" });
    }
  };

  return (
    <Box sx={{
      minHeight: "100vh",
      display: "flex", alignItems: "center", justifyContent: "center",
      bgcolor: "background.default",
    }}>
      <Container maxWidth="xs">
        <Card>
          <CardContent>
            <Stack spacing={3} component="form" onSubmit={handleSubmit(onSubmit)}>
              <Box>
                <Typography variant="h5" sx={{ fontWeight: 700 }}>
                  EMS Sign in
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Employee Management System · नेपाल
                </Typography>
              </Box>
              <TextField
                label="Email"
                fullWidth
                {...register("email")}
                error={!!errors.email}
                helperText={errors.email?.message}
              />
              <TextField
                label="Password"
                type="password"
                fullWidth
                {...register("password")}
                error={!!errors.password}
                helperText={errors.password?.message}
              />
              <Button
                type="submit"
                variant="contained"
                size="large"
                disabled={isLoading}
              >
                {isLoading ? "Signing in…" : "Sign in"}
              </Button>
            </Stack>
          </CardContent>
        </Card>
      </Container>
    </Box>
  );
}
