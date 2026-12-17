import { useEffect } from "react";

import styles from "./Modal.module.css";

export function Modal({ title, onClose, children }) {
  useEffect(() => {
    function closeOnEscape(event) {
      if (event.key === "Escape") onClose();
    }
    window.addEventListener("keydown", closeOnEscape);
    return () => window.removeEventListener("keydown", closeOnEscape);
  }, [onClose]);

  return <div className={styles.backdrop} onMouseDown={(event) => event.target === event.currentTarget && onClose()}>
    <section className={styles.dialog} role="dialog" aria-modal="true" aria-labelledby="dialog-title">
      <header className={styles.header}><h2 id="dialog-title">{title}</h2><button className={styles.close} type="button" onClick={onClose} aria-label="Fechar diálogo">×</button></header>
      {children}
    </section>
  </div>;
}
