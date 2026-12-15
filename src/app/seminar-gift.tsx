export function SeminarGift({ title }: { title: string }) {
  const subject = encodeURIComponent(`Tarjeta regalo — ${title}`);

  return (
    <div className="workshop-hero-action">
      <div className="workshop-gift-copy">
        <p className="eyebrow">Tarjeta regalo disponible</p>
        <p>Regala la reserva de una plaza en este seminario y apoya la práctica artística de alguien cercano. Escríbenos y te enviamos la tarjeta regalo.</p>
      </div>
      <a href={`mailto:info@fresco.art?subject=${subject}`}>Solicitar tarjeta regalo <span aria-hidden="true">↗</span></a>
    </div>
  );
}
