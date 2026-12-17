import { useState } from "react";

import styles from "./AccountForm.module.css";

const emptyAccount = {
  name: "",
  email: "",
  role_name: "Professor",
  password: "",
};

export function AccountForm({ account, availableRoles, onSave, onClose }) {
  const [form, setForm] = useState(() =>
    account
      ? { ...account, password: "" }
      : {
          ...emptyAccount,
          role_name: availableRoles.includes("Professor")
            ? "Professor"
            : availableRoles[0],
        },
  );
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  function updateField(event) {
    setForm((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError("");
    try {
      const data = {
        name: form.name,
        email: form.email,
        role_name: form.role_name,
      };
      if (form.password) data.password = form.password;
      await onSave(data);
      onClose();
    } catch (reason) {
      setError(reason.message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className={styles.form} onSubmit={submit}>
      <label>
        Nome
        <input
          name="name"
          value={form.name}
          onChange={updateField}
          required
          minLength={2}
          autoFocus
        />
      </label>
      <label>
        E-mail
        <input
          type="email"
          name="email"
          value={form.email}
          onChange={updateField}
          required
        />
      </label>
      <label>
        Papel
        <select name="role_name" value={form.role_name} onChange={updateField}>
          {availableRoles.map((role) => (
            <option key={role} value={role}>
              {role}
            </option>
          ))}
        </select>
      </label>
      <label>
        {account ? "Nova senha (opcional)" : "Senha inicial"}
        <input
          type="password"
          name="password"
          value={form.password}
          onChange={updateField}
          required={!account}
          minLength={10}
          autoComplete="new-password"
        />
        {!account && (
          <small>Defina uma senha com pelo menos 10 caracteres.</small>
        )}
      </label>
      {error && (
        <p className={styles.error} role="alert">
          {error}
        </p>
      )}
      <div className={styles.actions}>
        <button className="button buttonQuiet" type="button" onClick={onClose}>
          Cancelar
        </button>
        <button className="button buttonPrimary" disabled={busy}>
          {busy ? "Salvando…" : "Salvar conta"}
        </button>
      </div>
    </form>
  );
}
