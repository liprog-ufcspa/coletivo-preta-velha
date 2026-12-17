import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { useAuth } from "../../../app/AuthProvider";
import { listAccounts } from "../../accounts/api/accountsApi";
import { listPatients } from "../../patients/api/patientsApi";
import styles from "./DashboardPage.module.css";

export function DashboardPage() {
  const { account } = useAuth();
  const [summary, setSummary] = useState({ patients: null, accounts: null });
  const [error, setError] = useState("");
  const canReadPatients = account.permissions.includes("patients.read");
  const canReadAccounts = account.permissions.includes("accounts.read");

  useEffect(() => {
    let cancelled = false;

    async function loadSummary() {
      setError("");

      try {
        const [patients, accounts] = await Promise.all([
          canReadPatients
            ? listPatients({ active: "true" })
            : Promise.resolve(null),
          canReadAccounts ? listAccounts() : Promise.resolve(null),
        ]);

        if (cancelled) return;

        setSummary({
          patients,
          accounts: accounts?.filter((item) => item.active) ?? null,
        });
      } catch (reason) {
        if (!cancelled) setError(reason.message);
      }
    }

    loadSummary();

    return () => {
      cancelled = true;
    };
  }, [canReadPatients, canReadAccounts]);

  return (
    <section className={styles.page}>
      <header className={styles.heading}>
        <p className="kicker">Coletivo Preta Velha</p>
        <h1>Olá, {account.name.split(" ")[0]}.</h1>
        <p>Esse é o resumo dos cadastros do coletivo.</p>
      </header>
      {error && (
        <p className={styles.error} role="alert">
          {error}
        </p>
      )}

      {/* Cards de dados (pacientes e contas ativas) */}

      <div className={styles.metrics}>
        {summary.patients && (
          <article className={styles.metric}>
            <span className={styles.label}>Pacientes ativos</span>
            <strong>{summary.patients.length}</strong>
            <Link to="/pacientes">Ver todos pacientes</Link>
          </article>
        )}
        {summary.accounts && (
          <article className={styles.metric}>
            <span className={styles.label}>Contas ativas no sistema</span>
            <strong>{summary.accounts.length}</strong>
            <Link to="/contas">Gerenciar contas do sistema</Link>
          </article>
        )}
      </div>
    </section>
  );
}
