import { Navigate, Route, Routes } from "react-router-dom";

import { useAuth } from "./AuthProvider";
import { AppShell } from "./AppShell";
import { LoginPage } from "../features/auth/pages/LoginPage";
import { DashboardPage } from "../features/dashboard/pages/DashboardPage";
import { PatientsPage } from "../features/patients/pages/PatientsPage";
import { AccountsPage } from "../features/accounts/pages/AccountsPage";
import { PermissionsPage } from "../features/permissions/pages/PermissionsPage";

function ProtectedApp() {
  const { account, loading } = useAuth();
  if (loading) return <main className="loadingScreen" role="status">Carregando plataforma…</main>;
  if (!account) return <Navigate to="/entrar" replace />;
  return <AppShell />;
}

export default function App() {
  return <Routes>
    <Route path="/entrar" element={<LoginPage />} />
    <Route element={<ProtectedApp />}>
      <Route path="/" element={<DashboardPage />} />
      <Route path="/pacientes" element={<PatientsPage />} />
      <Route path="/contas" element={<AccountsPage />} />
      <Route path="/permissoes" element={<PermissionsPage />} />
    </Route>
    <Route path="*" element={<Navigate to="/" replace />} />
  </Routes>;
}
