import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  images: {
    unoptimized: true,
  },
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "X-Frame-Options", value: "DENY" },
          { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
        ],
      },
    ];
  },
  async redirects() {
    return [
      { source: "/talleres/del-papel-a-la-ceramica", destination: "/talleres/experimentacion-pictorica-sobre-ceramica", permanent: true },
      { source: "/talleres/bodegones-en-porcelana", destination: "/talleres/sirviendo-un-plato-bodegon", permanent: true },
      { source: "/talleres/arcillas-silvestres", destination: "/talleres/arcillas-silvestres-y-paisaje-urbano", permanent: true },
      // Documentos legales: las direcciones cortas llevan al PDF vigente de public/legal.
      { source: "/aviso-legal", destination: "/legal/aviso-legal.pdf", permanent: false },
      { source: "/politica-de-privacidad", destination: "/legal/politica-de-privacidad.pdf", permanent: false },
      { source: "/politica-de-cookies", destination: "/legal/politica-de-cookies.pdf", permanent: false },
      { source: "/condiciones", destination: "/legal/condiciones-de-contratacion.pdf", permanent: false },
    ];
  },
};

export default nextConfig;
