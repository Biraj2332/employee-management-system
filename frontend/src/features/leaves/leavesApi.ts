import { baseApi } from "@/app/api/baseApi";
import type { LeaveRequest, LeaveType, Paginated } from "@/types";

export const leavesApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listLeaveTypes: build.query<Paginated<LeaveType>, void>({
      query: () => "/leaves/types/",
      providesTags: [{ type: "LeaveType", id: "LIST" }],
    }),
    listLeaveRequests: build.query<Paginated<LeaveRequest>, { status?: string; page?: number } | void>({
      query: (params) => ({ url: "/leaves/requests/", params: params ?? {} }),
      providesTags: [{ type: "LeaveRequest", id: "LIST" }],
    }),
    createLeaveRequest: build.mutation<LeaveRequest, Partial<LeaveRequest>>({
      query: (body) => ({ url: "/leaves/requests/", method: "POST", body }),
      invalidatesTags: [{ type: "LeaveRequest", id: "LIST" }],
    }),
    decideLeave: build.mutation<LeaveRequest, { id: string; decision: "APPROVED" | "REJECTED"; note?: string }>({
      query: ({ id, ...body }) => ({ url: `/leaves/requests/${id}/decide/`, method: "POST", body }),
      invalidatesTags: [{ type: "LeaveRequest", id: "LIST" }],
    }),
    cancelLeave: build.mutation<LeaveRequest, string>({
      query: (id) => ({ url: `/leaves/requests/${id}/cancel/`, method: "POST" }),
      invalidatesTags: [{ type: "LeaveRequest", id: "LIST" }],
    }),
  }),
});

export const {
  useListLeaveTypesQuery,
  useListLeaveRequestsQuery,
  useCreateLeaveRequestMutation,
  useDecideLeaveMutation,
  useCancelLeaveMutation,
} = leavesApi;
