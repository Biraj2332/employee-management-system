import { baseApi } from "@/app/api/baseApi";
import type { Paginated, PayPeriod, Payslip } from "@/types";

export const payrollApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listPayPeriods: build.query<Paginated<PayPeriod>, void>({
      query: () => "/payroll/periods/",
      providesTags: [{ type: "PayPeriod", id: "LIST" }],
    }),
    createPayPeriod: build.mutation<PayPeriod, { year: number; month: number }>({
      query: (body) => ({ url: "/payroll/periods/", method: "POST", body }),
      invalidatesTags: [{ type: "PayPeriod", id: "LIST" }],
    }),
    listPayslips: build.query<Paginated<Payslip>, { period?: string; employee?: string } | void>({
      query: (params) => ({ url: "/payroll/payslips/", params: params ?? {} }),
      providesTags: [{ type: "Payslip", id: "LIST" }],
    }),
    generatePayroll: build.mutation<{ detail: string }, { period: string; tax_rate?: number }>({
      query: (body) => ({ url: "/payroll/payslips/generate/", method: "POST", body }),
      invalidatesTags: [{ type: "Payslip", id: "LIST" }],
    }),
  }),
});

export const {
  useListPayPeriodsQuery,
  useCreatePayPeriodMutation,
  useListPayslipsQuery,
  useGeneratePayrollMutation,
} = payrollApi;
