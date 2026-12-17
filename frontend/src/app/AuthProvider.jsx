import { createContext, useContext, useEffect, useState } from "react";

import {
  getCurrentAccount,
  signIn,
  signOut,
} from "../features/auth/api/authApi";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [account, setAccount] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;

    async function restoreSession() {
      try {
        const { account: currentAccount } = await getCurrentAccount();
        if (!cancelled) setAccount(currentAccount);
      } catch {
        if (!cancelled) setAccount(null);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    restoreSession();

    return () => {
      cancelled = true;
    };
  }, []);

  async function login(credentials) {
    const result = await signIn(credentials);
    setAccount(result.account);
    return result.account;
  }

  async function logout() {
    await signOut();
    setAccount(null);
  }

  return (
    <AuthContext.Provider
      value={{ account, loading, login, logout, setAccount }}
    >
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const value = useContext(AuthContext);
  if (!value) throw new Error("useAuth precisa estar dentro de AuthProvider");
  return value;
}
