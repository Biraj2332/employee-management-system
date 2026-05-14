import { baseApi } from "@/app/api/baseApi";
import type { Department, Designation, Paginated } from "@/types";

export const departmentsApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listDepartments: build.query<Paginated<Department>, { page?: number; search?: string } | void>({
      query: (params) => ({ url: "/departments/", params: params ?? {} }),
      providesTags: (res) =>
        res
          ? [...res.results.map(({ id }) => ({ type: "Department" as const, id })),
             { type: "Department", id: "LIST" }]
          : [{ type: "Department", id: "LIST" }],
    }),
    getDepartment: build.query<Department, string>({
      query: (id) => `/departments/${id}/`,
      providesTags: (_r, _e, id) => [{ type: "Department", id }],
    }),
    createDepartment: build.mutation<Department, Partial<Department>>({
      query: (body) => ({ url: "/departments/", method: "POST", body }),
      invalidatesTags: [{ type: "Department", id: "LIST" }],
    }),
    updateDepartment: build.mutation<Department, { id: string; data: Partial<Department> }>({
      query: ({ id, data }) => ({ url: `/departments/${id}/`, method: "PATCH", body: data }),
      invalidatesTags: (_r, _e, { id }) => [{ type: "Department", id }, { type: "Department", id: "LIST" }],
    }),
    deleteDepartment: build.mutation<void, string>({
      query: (id) => ({ url: `/departments/${id}/`, method: "DELETE" }),
      invalidatesTags: [{ type: "Department", id: "LIST" }],
    }),
    listDesignations: build.query<Paginated<Designation>, { department?: string } | void>({
      query: (params) => ({ url: "/departments/designations/", params: params ?? {} }),
      providesTags: [{ type: "Designation", id: "LIST" }],
    }),
  }),
});

export const {
  useListDepartmentsQuery,
  useGetDepartmentQuery,
  useCreateDepartmentMutation,
  useUpdateDepartmentMutation,
  useDeleteDepartmentMutation,
  useListDesignationsQuery,
} = departmentsApi;
