import { useCallback, useEffect, useState } from "react";

import { useAuth } from "../../../app/AuthProvider";
import { Modal } from "../../../shared/components/Modal";
import { AccountForm } from "../components/AccountForm";
import {
  createAccount,
  listAccounts,
  setAccountActive,
  updateAccount,
} from "../api/accountsApi";
import styles from "./AccountsPage.module.css";

const SYSTEM_ADMIN = "Administrador do sistema";
const COLLECTIVE_ADMIN = "Administrador do coletivo";
const STAFF_ROLES = ["Professor", "Voluntário"];
const ALL_ROLES = [SYSTEM_ADMIN, COLLECTIVE_ADMIN, ...STAFF_ROLES];

export function AccountsPage() {
  const { account } = useAuth();
  const [accounts, setAccounts] = useState([]);
  const [search, setSearch] = useState("");
  const [editing, setEditing] = useState(null);
  const [formOpen, setFormOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const canCreate = account.permissions.includes("accounts.create");
  const canUpdate = account.permissions.includes("accounts.update");
  const canDeactivate = account.permissions.includes("accounts.deactivate");
  const isSystemAdmin = account.role_name === SYSTEM_ADMIN;
  const availableRoles = isSystemAdmin ? ALL_ROLES : STAFF_ROLES;

  const refresh = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      setAccounts(await listAccounts());
    } catch (reason) {
      setError(reason.message);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    refresh();
  }, [refresh]);

  const visibleAccounts = accounts.filter((item) =>
    `${item.name} ${item.email} ${item.role_name}`
      .toLowerCase()
      .includes(search.toLowerCase()),
  );

  async function saveAccount(data) {
    if (editing) await updateAccount(editing.id, data);
    else await createAccount(data);
    await refresh();
  }

  async function toggleActive(item) {
    const action = item.active ? "inativar" : "reativar";
    if (
      !window.confirm(
        `${action[0].toUpperCase()}${action.slice(1)} a conta de ${item.name}?`,
      )
    )
      return;
    try {
      await setAccountActive(item.id, !item.active);
      await refresh();
    } catch (reason) {
      setError(reason.message);
    }
  }

  function closeForm() {
    setFormOpen(false);
    setEditing(null);
  }

  return (
    <section className={styles.page}>
      <header className={styles.heading}>
        <div>
          <p className="kicker">Acesso ao sistema</p>
          <h1>Contas de acesso</h1>
          <p className={styles.subtitle}>
            Contas e papéis de acesso à plataforma.
          </p>
        </div>
        {canCreate && (
          <button
            className="button buttonPrimary"
            onClick={() => {
              setEditing(null);
              setFormOpen(true);
            }}
          >
            Adicionar conta
          </button>
        )}
      </header>
      <div className={styles.toolbar}>
        <label className={styles.search}>
          <span aria-hidden="true">⌕</span>
          <input
            aria-label="Buscar contas"
            placeholder="Buscar por nome ou e-mail"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
          />
        </label>
        <span className={styles.count}>{visibleAccounts.length} contas</span>
      </div>
      {error && (
        <p className={styles.error} role="alert">
          {error}
        </p>
      )}
      <div className={styles.tableWrap}>
        <table className={styles.table}>
          <thead>
            <tr>
              <th>Nome</th>
              <th>E-mail</th>
              <th>Papel</th>
              <th>Situação</th>
              <th>
                <span className="srOnly">Ações</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr>
                <td className={styles.empty} colSpan="5">
                  Carregando contas…
                </td>
              </tr>
            ) : visibleAccounts.length === 0 ? (
              <tr>
                <td className={styles.empty} colSpan="5">
                  Nenhuma conta encontrada.
                </td>
              </tr>
            ) : (
              visibleAccounts.map((item) => (
                <tr key={item.id}>
                  <td>
                    <div className={styles.person}>
                      <span className={styles.avatar}>
                        {item.name.slice(0, 1).toUpperCase()}
                      </span>
                      <strong>{item.name}</strong>
                    </div>
                  </td>
                  <td>{item.email}</td>
                  <td>{item.role_name}</td>
                  <td>
                    <span
                      className={`${styles.state} ${item.active ? styles.active : styles.inactive}`}
                    >
                      {item.active ? "Ativa" : "Inativa"}
                    </span>
                  </td>
                  <td>
                    <div className={styles.actions}>
                      {canUpdate && (
                        <button
                          className="button buttonSmall buttonQuiet"
                          onClick={() => {
                            setEditing(item);
                            setFormOpen(true);
                          }}
                        >
                          Editar
                        </button>
                      )}
                      {canDeactivate && item.id !== account.id && (
                        <button
                          className="button buttonSmall buttonQuiet"
                          onClick={() => toggleActive(item)}
                        >
                          {item.active ? "Inativar" : "Reativar"}
                        </button>
                      )}
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
      {formOpen && (
        <Modal
          title={editing ? "Editar conta" : "Adicionar conta"}
          onClose={closeForm}
        >
          <AccountForm
            key={editing?.id || "new"}
            account={editing}
            availableRoles={
              editing?.id === account.id ? [editing.role_name] : availableRoles
            }
            onSave={saveAccount}
            onClose={closeForm}
          />
        </Modal>
      )}
    </section>
  );
}
