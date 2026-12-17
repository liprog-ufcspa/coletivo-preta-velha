import { useState } from "react";

import styles from "./PatientForm.module.css";

const emptyPatient = { full_name: "", birth_date: "", phone: "", notes: "" };

export function PatientForm({ patient, onSave, onClose }) {
  const [form, setForm] = useState(patient ? { ...patient, birth_date: patient.birth_date || "" } : emptyPatient);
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
      await onSave({
        ...form,
        birth_date: form.birth_date || null,
        phone: form.phone || null,
        notes: form.notes || null,
      });
      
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
        Nome completo
        <input
          name="full_name"
          value={form.full_name}
          onChange={updateField}
          required
          minLength={2}
          autoFocus/>
      </label>
      <div className={styles.row}>
        <label>
          Data de nascimento
          <input
            type="date"
            name="birth_date"
            value={form.birth_date}
            onChange={updateField}/>
        </label>
        <label>
          Telefone
          <input
            name="phone"
            value={form.phone || ""}
            onChange={updateField}
            inputMode="tel"/>
        </label>
      </div>
      <label>
        Observações
        <textarea
          name="notes"
          rows="4"
          value={form.notes || ""}
          onChange={updateField}/>
      </label>
      {error && (
        <p className={styles.error} role="alert">
          {error}
        </p>)}
      <div className={styles.actions}>
        <button className="button buttonQuiet" type="button" onClick={onClose}>
          Cancelar
        </button>
        <button className="button buttonPrimary" disabled={busy}>
          {busy ? "Salvando…" : "Salvar paciente"}
        </button>
      </div>
    </form>
  );
}
