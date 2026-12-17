import { api } from "../../../shared/api/client";

export const getPermissionMatrix = () => api("/permissions");
export const savePermissionMatrix = (roles) => {
  api("/permissions", { method: "PUT", body: JSON.stringify({ roles }) });
};
