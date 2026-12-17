import { api } from "../../../shared/api/client";

export const getCurrentAccount = () => api("/auth/me");
export const signIn = (credentials) => api("/auth/login", { method: "POST", body: JSON.stringify(credentials) });
export const signOut = () => api("/auth/logout", { method: "POST" });
