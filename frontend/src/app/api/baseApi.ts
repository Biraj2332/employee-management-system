import {
  BaseQueryFn,
  FetchArgs,
  FetchBaseQueryError,
  createApi,
  fetchBaseQuery,
} from "@reduxjs/toolkit/query/react";

import type { RootState } from "@/app/store";
import { logout, setTokens } from "@/features/auth/authSlice";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api/v1";

const rawBaseQuery = fetchBaseQuery({
  baseUrl: API_URL,
  prepareHeaders: (headers, { getState }) => {
    const token = (getState() as RootState).auth.access;
    if (token) headers.set("Authorization", `Bearer ${token}`);
    return headers;
  },
});

/**
 * Wraps the base query so that on a 401 we attempt to refresh the access token
 * once and retry the original request. If refresh fails we log the user out.
 */
const baseQueryWithReauth: BaseQueryFn<
  string | FetchArgs,
  unknown,
  FetchBaseQueryError
> = async (args, api, extraOptions) => {
  let result = await rawBaseQuery(args, api, extraOptions);
  if (result.error?.status === 401) {
    const refresh = (api.getState() as RootState).auth.refresh;
    if (refresh) {
      const refreshResult = await rawBaseQuery(
        { url: "/auth/refresh/", method: "POST", body: { refresh } },
        api,
        extraOptions
      );
      if (refreshResult.data) {
        const { access, refresh: newRefresh } = refreshResult.data as {
          access: string;
          refresh?: string;
        };
        api.dispatch(setTokens({ access, refresh: newRefresh ?? refresh }));
        result = await rawBaseQuery(args, api, extraOptions);
      } else {
        api.dispatch(logout());
      }
    } else {
      api.dispatch(logout());
    }
  }
  return result;
};

export const baseApi = createApi({
  reducerPath: "api",
  baseQuery: baseQueryWithReauth,
  tagTypes: [
    "Auth",
    "User",
    "Employee",
    "Department",
    "Designation",
    "Attendance",
    "LeaveType",
    "LeaveRequest",
    "PayPeriod",
    "Payslip",
    "Review",
  ],
  endpoints: () => ({}),
});
