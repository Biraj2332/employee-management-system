import { baseApi } from "@/app/api/baseApi";
import type { Employee, Paginated } from "@/types";

interface ListParams {
  page?: number;
  search?: string;
  department?: string;
  status?: string;
}

export const employeesApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listEmployees: build.query<Paginated<Employee>, ListParams | void>({
      query: (params) => ({ url: "/employees/", params: params ?? {} }),
      providesTags: (res) =>
        res
          ? [...res.results.map(({ id }) => ({ type: "Employee" as const, id })),
             { type: "Employee", id: "LIST" }]
          : [{ type: "Employee", id: "LIST" }],
    }),
    getEmployee: build.query<Employee, string>({
      query: (id) => `/employees/${id}/`,
      providesTags: (_r, _e, id) => [{ type: "Employee", id }],
    }),
    getMyEmployee: build.query<Employee, void>({
      query: () => "/employees/me/",
      providesTags: ["Employee"],
    }),
    createEmployee: build.mutation<Employee, Record<string, unknown>>({
      query: (body) => ({ url: "/employees/", method: "POST", body }),
      invalidatesTags: [{ type: "Employee", id: "LIST" }],
    }),
    updateEmployee: build.mutation<Employee, { id: string; data: Partial<Employee> }>({
      query: ({ id, data }) => ({ url: `/employees/${id}/`, method: "PATCH", body: data }),
      invalidatesTags: (_r, _e, { id }) => [{ type: "Employee", id }, { type: "Employee", id: "LIST" }],
    }),
    deleteEmployee: build.mutation<void, string>({
      query: (id) => ({ url: `/employees/${id}/`, method: "DELETE" }),
      invalidatesTags: [{ type: "Employee", id: "LIST" }],
    }),
  }),
});

export const {
  useListEmployeesQuery,
  useGetEmployeeQuery,
  useGetMyEmployeeQuery,
  useCreateEmployeeMutation,
  useUpdateEmployeeMutation,
  useDeleteEmployeeMutation,
} = employeesApi;
