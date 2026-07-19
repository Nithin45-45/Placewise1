const columns = [
  { label: "Applied", value: 126 },
  { label: "Shortlisted", value: 84 },
  { label: "Interviewed", value: 48 },
  { label: "Offered", value: 31 }
];

export function PipelineChart() {
  const max = Math.max(...columns.map((item) => item.value));

  return (
    <div className="grid gap-4 md:grid-cols-4">
      {columns.map((item) => (
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={item.label}>
          <p className="text-xs uppercase tracking-[0.16em] text-slate-400">{item.label}</p>
          <div className="mt-4 h-36 rounded-2xl bg-slate-950/70 p-3">
            <div
              className="h-full rounded-xl bg-gradient-to-t from-brand to-accent"
              style={{ height: `${(item.value / max) * 100}%` }}
            />
          </div>
          <p className="mt-4 text-2xl font-semibold text-white">{item.value}</p>
        </div>
      ))}
    </div>
  );
}

