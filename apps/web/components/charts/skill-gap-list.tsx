export function SkillGapList({
  items
}: {
  items: Array<{ skill: string; priority: string; resource: string }>;
}) {
  return (
    <div className="space-y-4">
      {items.map((item) => (
        <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={item.skill}>
          <div className="flex items-center justify-between gap-4">
            <h3 className="text-base font-medium text-white">{item.skill}</h3>
            <span className="rounded-full bg-brand/15 px-3 py-1 text-xs uppercase tracking-[0.14em] text-brand-glow">
              {item.priority}
            </span>
          </div>
          <p className="mt-2 text-sm text-slate-300">{item.resource}</p>
        </div>
      ))}
    </div>
  );
}
