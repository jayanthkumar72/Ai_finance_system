import axios from "axios";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api";

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000
});

export const getHealth = async () => {
  const response = await api.get("/health");
  return response.data;
};

export const getTransactions = async () => {
  const response = await api.get("/transactions");
  return response.data;
};

export const createTransaction = async (payload) => {
  const response = await api.post("/transactions", payload);
  return response.data;
};

export const getSummary = async () => {
  const response = await api.get("/summary");
  return response.data;
};

export const getExpenseBreakdown = async () => {
  const response = await api.get("/summary/category-breakdown", {
    params: { type: "expense" }
  });
  return response.data;
};

export const getInsights = async (payload = {}) => {
  const response = await api.post("/insights", payload);
  return response.data;
};

export default api;