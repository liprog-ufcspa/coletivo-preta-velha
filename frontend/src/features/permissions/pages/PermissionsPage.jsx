import { useEffect, useState } from "react";

import {
  getPermissionMatrix,
  savePermissionMatrix,
} from "../api/permissionsApi";
import styles from "./PermissionsPage.module.css";

export function PermissionsPage() {
  const [matrix, setMatrix] = useState(null);
  const [grants, setGrants] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function loadMatrix() {
      try {
        const data = await getPermissionMatrix();
        if (cancelled) return;

        setMatrix(data);
        setGrants(data.grants);
      } catch (reason) {
        if (!cancelled) setError(reason.message);
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    void loadMatrix();

    return () => {
      cancelled = true;
    };
  }, []);

  function toggle(role, permissionKey) {
    setMessage("");
    setGrants((current) => {
      const selected = new Set(current[role]);
      if (selected.has(permissionKey)) selected.delete(permissionKey);
      else selected.add(permissionKey);
      return { ...current, [role]: [...selected] };
    });
  }

  async function save() {
    setSaving(true);
    setError("");
    setMessage("");
    try {
      const result = savePermissionMatrix(grants);
      setMatrix(result);
      setGrants(result.grants);
      setMessage("Permissões atualizadas.");
    } catch (reason) {
      setError(reason.message);
    } finally {
      setSaving(false);
    }
  }

  const groups =
    matrix?.permissions.reduce((result, permission) => {
      result[permission.group] ||= [];
      result[permission.group].push(permission);
      return result;
    }, {}) || {};

  if (loading) return <p role="status">Carregando permissões…</p>;
  if (!matrix || !grants)
    return (
      <p className={styles.error} role="alert">
        {error || "Não foi possível carregar as permissões."}
      </p>
    );

  return (
    <section className={styles.page}>
      <header className={styles.heading}>
        <div>
          <p className="kicker">Acesso ao sistema</p>
          <h1>Permissões</h1>
          <p className={styles.subtitle}>
            Defina o que Professores e Voluntários podem fazer.
          </p>
        </div>
      </header>
      <div className={styles.matrix}>
        <div className={styles.matrixHeader}>
          <span>Ação</span>
          {matrix.roles.map((role) => (
            <span className={styles.roleHeading} key={role}>
              {role}
            </span>
          ))}
        </div>
        {Object.entries(groups).map(([group, permissions]) => (
          <section className={styles.group} key={group} aria-label={group}>
            <h2>{group}</h2>
            {permissions.map((permission) => (
              <div className={styles.permissionRow} key={permission.key}>
                <span>{permission.label}</span>
                {matrix.roles.map((role) => (
                  <label className={styles.checkCell} key={role}>
                    <input
                      type="checkbox"
                      checked={grants[role].includes(permission.key)}
                      onChange={() => toggle(role, permission.key)}
                      aria-label={`${permission.label}: ${role}`}
                    />
                  </label>
                ))}
              </div>
            ))}
          </section>
        ))}
      </div>
      <footer className={styles.footer}>
        {error && (
          <p className={styles.error} role="alert">
            {error}
          </p>
        )}
        {message && (
          <p className={styles.success} role="status">
            {message}
          </p>
        )}
        <button
          className="button buttonPrimary"
          onClick={save}
          disabled={saving}
        >
          {saving ? "Salvando…" : "Salvar permissões"}
        </button>
      </footer>
    </section>
  );
}
