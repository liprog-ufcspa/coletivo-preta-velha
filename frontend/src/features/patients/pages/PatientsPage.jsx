import { useCallback, useEffect, useState } from "react";

import { useAuth } from "../../../app/AuthProvider";
import { Modal } from "../../../shared/components/Modal";
import {
  createPatient,
  listPatients,
  setPatientActive,
  updatePatient,
} from "../api/patientsApi";
import { PatientForm } from "../components/PatientForm";
import styles from "./PatientsPage.module.css";

function formatDate(value) {
  return value
    ? new Intl.DateTimeFormat("pt-BR", { timeZone: "UTC" }).format(
        new Date(`${value}T00:00:00Z`),
      )
    : "—";
}

export function PatientsPage() {
  const { account } = useAuth();
  const permissions = new Set(account.permissions);
  const canCreate = permissions.has("patients.create");
  const canUpdate = permissions.has("patients.update");
  const canDeactivate = permissions.has("patients.deactivate");
  const [patients, setPatients] = useState([]);
  const [search, setSearch] = useState("");
  const [activeFilter, setActiveFilter] = useState("all");
  const [editing, setEditing] = useState(null);
  const [formOpen, setFormOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  const refresh = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const data = await listPatients({ search, active: activeFilter });
      setPatients(data);
    } catch (reason) {
      setError(reason.message);
    } finally {
      setLoading(false);
    }
  }, [search, activeFilter]);

  useEffect(() => {
    refresh();
  }, [refresh]);

  async function savePatient(data) {
    if (editing) {
      await updatePatient(editing.id, data);
    } else {
      await createPatient(data);
    }

    await refresh();
  }

  async function toggleActive(patient) {
    const action = patient.active ? "inativar" : "reativar";

    if (!window.confirm(`Deseja ${action} o cadastro de ${patient.full_name}?`))
      return;

    try {
      setPatientActive(patient.id, !patient.active);
      await refresh();
    } catch (reason) {
      setError(reason.message);
    }
  }

  function openCreate() {
    setEditing(null);
    setFormOpen(true);
  }
  function openEdit(patient) {
    setEditing(patient);
    setFormOpen(true);
  }
  function closeForm() {
    setFormOpen(false);
    setEditing(null);
  }

  return (
    <section className={styles.page}>
      <header className={styles.heading}>
        <div>
          <p className="kicker">Cadastros</p>
          <h1>Pacientes</h1>
          <p className={styles.subtitle}>
            Informações para acompanhar o vínculo com o coletivo.
          </p>
        </div>
        {canCreate && (
          <button className="button buttonPrimary" onClick={openCreate}>
            Novo paciente
          </button>
        )}
      </header>
      <div className={styles.toolbar}>
        <label className={styles.search}>
          <span aria-hidden="true">⌕</span>
          <input
            aria-label="Buscar pacientes"
            placeholder="Buscar por nome ou ID"
            value={search}
            onChange={(event) => setSearch(event.target.value)}
          />
        </label>
        <label className={styles.filter}>
          Situação
          <select
            value={activeFilter}
            onChange={(event) => setActiveFilter(event.target.value)}
          >
            <option value="true">Ativos</option>
            <option value="false">Inativos</option>
            <option value="all">Todos</option>
          </select>
        </label>
        <span className={styles.resultCount}>
          {patients.length} {patients.length === 1 ? "cadastro" : "cadastros"}
        </span>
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
              <th>ID</th>
              <th>Nome</th>
              <th>Nascimento</th>
              <th>Telefone</th>
              <th>Situação</th>
              <th>
                <span className="srOnly">Ações</span>
              </th>
            </tr>
          </thead>
          <tbody>
            {loading ? (
              <tr>
                <td className={styles.empty} colSpan="6">
                  Carregando cadastros…
                </td>
              </tr>
            ) : patients.length === 0 ? (
              <tr>
                <td className={styles.empty} colSpan="6">
                  Nenhum paciente encontrado.{" "}
                  {search
                    ? "Tente outro termo de busca."
                    : "Cadastros novos aparecerão aqui."}
                </td>
              </tr>
            ) : (
              patients.map((patient) => (
                <tr key={patient.id}>
                  <td className={styles.id}>
                    #{String(patient.display_id).padStart(5, "0")}
                  </td>
                  <td>
                    <strong>{patient.full_name}</strong>
                  </td>
                  <td>{formatDate(patient.birth_date)}</td>
                  <td>{patient.phone || "—"}</td>
                  <td>
                    <span
                      className={`${styles.status} ${patient.active ? styles.active : styles.inactive}`}
                    >
                      {patient.active ? "Ativo" : "Inativo"}
                    </span>
                  </td>
                  <td>
                    <div className={styles.rowActions}>
                      {canUpdate && (
                        <button
                          className="button buttonSmall buttonQuiet"
                          onClick={() => openEdit(patient)}
                        >
                          Editar
                        </button>
                      )}
                      {canDeactivate && (
                        <button
                          className="button buttonSmall buttonQuiet"
                          onClick={() => toggleActive(patient)}
                        >
                          {patient.active ? "Inativar" : "Reativar"}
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
          title={editing ? "Editar paciente" : "Cadastrar paciente"}
          onClose={closeForm}
        >
          <PatientForm
            key={editing?.id || "new"}
            patient={editing}
            onSave={savePatient}
            onClose={closeForm}
          />
        </Modal>
      )}
    </section>
  );
}
