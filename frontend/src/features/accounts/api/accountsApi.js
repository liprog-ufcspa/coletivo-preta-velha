import { api } from "../../../shared/api/client";

export const listAccounts = () => api("/accounts");

export const createAccount = (data) =>
  api("/accounts", { method: "POST", body: JSON.stringify(data) });

export const updateAccount = (id, data) =>
  api(`/accounts/${id}`, { method: "PATCH", body: JSON.stringify(data) });

export const setAccountActive = (id, active) =>
  api(`/accounts/${id}/${active ? "reactivate" : "deactivate"}`, {
    method: "POST",
  });
