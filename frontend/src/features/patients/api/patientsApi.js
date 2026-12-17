import { api } from "../../../shared/api/client";

export const listPatients = ({ search = "", active = "true" } = {}) => {
  const query = new URLSearchParams();
  if (search) query.set("search", search);
  if (active !== "all") query.set("active", active);
  return api(`/patients?${query.toString()}`);
};

export const createPatient = (data) =>
  api("/patients", { method: "POST", body: JSON.stringify(data) });

export const updatePatient = (id, data) =>
  api(`/patients/${id}`, { method: "PATCH", body: JSON.stringify(data) });

export const setPatientActive = (id, active) => {
  api(`/patients/${id}/${active ? "reactivate" : "deactivate"}`, {
    method: "POST",
  });
};
