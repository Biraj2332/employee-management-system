import { baseApi } from "@/app/api/baseApi";
import type { Paginated, PerformanceReview } from "@/types";

export const performanceApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    listReviews: build.query<Paginated<PerformanceReview>, { employee?: string } | void>({
      query: (params) => ({ url: "/performance/reviews/", params: params ?? {} }),
      providesTags: [{ type: "Review", id: "LIST" }],
    }),
    createReview: build.mutation<PerformanceReview, Partial<PerformanceReview>>({
      query: (body) => ({ url: "/performance/reviews/", method: "POST", body }),
      invalidatesTags: [{ type: "Review", id: "LIST" }],
    }),
  }),
});

export const { useListReviewsQuery, useCreateReviewMutation } = performanceApi;
