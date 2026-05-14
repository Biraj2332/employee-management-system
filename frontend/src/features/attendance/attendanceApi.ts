import { baseApi } from "@/app/api/baseApi";
import type { Attendance, Paginated } from "@/types";

export const attendanceApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listAttendance: build.query<Paginated<Attendance>, { page?: number; date?: string; employee?: string } | void>({
      query: (params) => ({ url: "/attendance/", params: params ?? {} }),
      providesTags: [{ type: "Attendance", id: "LIST" }],
    }),
    checkIn: build.mutation<Attendance, void>({
      query: () => ({ url: "/attendance/check-in/", method: "POST" }),
      invalidatesTags: [{ type: "Attendance", id: "LIST" }],
    }),
    checkOut: build.mutation<Attendance, void>({
      query: () => ({ url: "/attendance/check-out/", method: "POST" }),
      invalidatesTags: [{ type: "Attendance", id: "LIST" }],
    }),
  }),
});

export const { useListAttendanceQuery, useCheckInMutation, useCheckOutMutation } = attendanceApi;
