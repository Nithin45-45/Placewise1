export function SectionCard({
  eyebrow,
  title,
  description,
  children
}: {
  eyebrow: string;
  title: string;
  description: string;
  children: React.ReactNode;
}) {
  return (
    <section className="glass-panel p-6 md:p-8">
      <div className="mb-6 flex flex-col gap-2">
        <p className="section-heading">{eyebrow}</p>
        <h2 className="text-2xl font-semibold text-white">{title}</h2>
        <p className="max-w-3xl text-sm text-slate-300">{description}</p>
      </div>
      {children}
    </section>
  );
}

