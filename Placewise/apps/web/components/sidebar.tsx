import type { Route } from "next";
import Link from "next/link";

export type SidebarItem = {
  href: Route;
  hash?: string;
  label: string;
};

export function Sidebar({
  title,
  subtitle,
  items
}: {
  title: string;
  subtitle: string;
  items: SidebarItem[];
}) {
  return (
    <aside className="glass-panel sticky top-6 hidden h-fit w-72 flex-col p-6 lg:flex">
      <div className="mb-8 space-y-2">
        <p className="text-xs uppercase tracking-[0.24em] text-brand-soft">{subtitle}</p>
        <h2 className="text-2xl font-semibold text-white">{title}</h2>
      </div>
      <nav className="space-y-3">
        {items.map((item) => {
          const href = item.hash ? { pathname: item.href, hash: item.hash } : item.href;
          const key = item.hash ? `${item.href}#${item.hash}` : item.href;

          return (
            <Link
              className="block rounded-2xl border border-transparent bg-white/5 px-4 py-3 text-sm text-slate-200 transition hover:border-brand/50 hover:bg-brand/10"
              href={href}
              key={key}
            >
              {item.label}
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
