import { Sidebar, type SidebarItem } from "@/components/sidebar";

export function AppShell({
  title,
  subtitle,
  items,
  children
}: {
  title: string;
  subtitle: string;
  items: SidebarItem[];
  children: React.ReactNode;
}) {
  return (
    <main className="min-h-screen px-4 py-6 md:px-8">
      <div className="mx-auto flex max-w-7xl gap-6">
        <Sidebar items={items} subtitle={subtitle} title={title} />
        <div className="flex-1 space-y-6">{children}</div>
      </div>
    </main>
  );
}
