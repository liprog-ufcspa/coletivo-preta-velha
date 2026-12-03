import { useEffect, useState } from "react";

export default function App() {
  const [apiStatus, setApiStatus] = useState("Verificando API...");

  useEffect(() => {
    fetch("/api/health")
      .then((response) => {
        if (!response.ok) throw new Error("API indisponível");
        return response.json();
      })
      .then((result) => setApiStatus(`API: ${result.status}`))
      .catch(() => setApiStatus("API indisponível"));
  }, []);

  return (
    <main className="page">
      <section className="card" aria-labelledby="page-title">
        <p className="eyebrow">Coletivo Preta Velha</p>
        <h1 id="page-title">Plataforma de gestão</h1>
        <p className="description">Ambiente inicial de desenvolvimento.</p>
        <p className="status" role="status">{apiStatus}</p>
      </section>
    </main>
  );
}
