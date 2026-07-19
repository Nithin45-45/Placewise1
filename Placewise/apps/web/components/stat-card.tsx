export function StatCard({
  label,
  value,
  caption
}: {
  label: string;
  value: string;
  caption: string;
}) {
  return (
    <article className="metric-card animate-rise-in">
      <p className="text-sm text-slate-300">{label}</p>
      <p className="stat-value mt-3">{value}</p>
      <p className="mt-3 text-xs uppercase tracking-[0.16em] text-brand-glow">{caption}</p>
    </article>
  );
}

