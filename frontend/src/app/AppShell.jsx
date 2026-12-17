import { useState } from "react";
import { NavLink, Outlet, useNavigate } from "react-router-dom";

import { useAuth } from "./AuthProvider";
import styles from "./AppShell.module.css";

const navItems = [
  { to: "/", label: "Visão geral", icon: "⌂", permission: null },
  {
    to: "/pacientes",
    label: "Pacientes",
    icon: "♧",
    permission: "patients.read",
  },
  {
    to: "/contas",
    label: "Contas de acesso",
    icon: "◉",
    permission: "accounts.read",
  },
  {
    to: "/permissoes",
    label: "Permissões",
    icon: "▦",
    permission: "roles.permissions.read",
  },
];

export function AppShell() {
  const { account, logout } = useAuth();
  const [menuOpen, setMenuOpen] = useState(false);
  const navigate = useNavigate();
  const permissions = new Set(account?.permissions || []);
  const items = navItems.filter(
    (item) => !item.permission || permissions.has(item.permission),
  );

  async function leave() {
    await logout();
    navigate("/entrar", { replace: true });
  }

  return (
    <div className={styles.frame}>
      <aside className={`${styles.sidebar} ${menuOpen ? styles.sidebarOpen : ""}`}>
        <a className={styles.brand} href="/" onClick={(event) => {
          event.preventDefault();
          navigate("/");
          }}>
          <span className={styles.brandMark}>PV</span>
          <span>
            Coletivo
            <br />
            Preta Velha
          </span>
        </a>
        <p className={styles.navHeading}>Menus de gestão</p>
        <nav aria-label="Navegação principal" className={styles.navigation}>
          {items.map((item) => (
            <NavLink
              key={item.to}
              to={item.to}
              end={item.to === "/"}
              onClick={() => setMenuOpen(false)}
              className={({ isActive }) =>
                `${styles.navLink} ${isActive ? styles.navLinkActive : ""}`}>
              <span aria-hidden="true" className={styles.navIcon}>
                {item.icon}
              </span>
              {item.label}
            </NavLink>
          ))}
        </nav>
        { /* Imagem e Infos do usuário atual */}
        <div className={styles.accountBlock}>
          <span className={styles.avatar}>
            {account?.name?.slice(0, 1).toUpperCase()}
          </span>
          <span className={styles.accountText}>
            <strong>{account?.name}</strong>
            <small>{account?.role_name}</small>
          </span>
          <button
            className={styles.logout}
            onClick={leave}
            aria-label="Sair da conta"
            title="Sair"> ↗ </button>
        </div>
      </aside>
      {menuOpen && (
        <button
          className={styles.scrim}
          onClick={() => setMenuOpen(false)}
          aria-label="Fechar navegação"
        />
      )}
      <main className={styles.main}>
        <header className={styles.mobileHeader}>
          <button
            className={styles.menuButton}
            onClick={() => setMenuOpen((open) => !open)}
            aria-expanded={menuOpen}
            aria-label={menuOpen ? "Fechar menu" : "Abrir menu"}
          >
            ☰
          </button>
          <span>Coletivo Preta Velha</span>
        </header>
        <div className={styles.content}>
          <Outlet />
        </div>
      </main>
    </div>
  );
}
