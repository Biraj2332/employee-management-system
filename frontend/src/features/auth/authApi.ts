import { baseApi } from "@/app/api/baseApi";
import type { User } from "@/types";

interface LoginRequest {
  email: string;
  password: string;
}

interface LoginResponse {
  access: string;
  refresh: string;
  user: User;
}

export const authApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    login: build.mutation<LoginResponse, LoginRequest>({
      query: (body) => ({ url: "/auth/login/", method: "POST", body }),
    }),
    me: build.query<User, void>({
      query: () => "/auth/me/",
      providesTags: ["Auth"],
    }),
    changePassword: build.mutation<{ detail: string }, { old_password: string; new_password: string }>({
      query: (body) => ({ url: "/auth/change-password/", method: "POST", body }),
    }),
  }),
});

export const { useLoginMutation, useMeQuery, useChangePasswordMutation } = authApi;
