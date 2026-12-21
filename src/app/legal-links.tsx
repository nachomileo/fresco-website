export const legalDocuments = [
  { href: "/aviso-legal", label: "Aviso legal" },
  { href: "/politica-de-privacidad", label: "Privacidad" },
  { href: "/politica-de-cookies", label: "Cookies" },
  { href: "/condiciones", label: "Condiciones" },
];

export function LegalLinks() {
  return (
    <nav className="site-footer-legal" aria-label="Información legal">
      {legalDocuments.map(({ href, label }) => <a href={href} target="_blank" rel="noreferrer" key={href}>{label}</a>)}
    </nav>
  );
}
