import Link from "next/link";

const roles = [
  {
    title: "Student Login",
    description: "Manage your profile, resume, applications, readiness score, and mock interviews.",
    href: "/student"
  },
  {
    title: "Placement Officer",
    description: "Run drives, filter eligible candidates, monitor placement analytics, and export reports.",
    href: "/officer"
  },
  {
    title: "Recruiter Portal",
    description: "Post jobs, discover matched candidates, rank applicants, schedule interviews, and release offers.",
    href: "/recruiter"
  }
] as const;

export default function LoginPage() {
  return (
    <main className="grid min-h-screen place-items-center px-4 py-10">
      <div className="glass-panel w-full max-w-5xl p-6 md:p-10">
        <div className="grid gap-8 lg:grid-cols-[0.95fr_1.05fr]">
          <div className="space-y-4">
            <p className="section-heading">Secure Access</p>
            <h1 className="text-4xl font-semibold text-white">Unified authentication for every stakeholder</h1>
            <p className="text-sm text-slate-300">
              The backend uses JWT access tokens, role guards, indexed user lookups, and secure API boundaries. This page
              represents the entry point into those dashboards.
            </p>
            <div className="rounded-3xl border border-white/10 bg-slate-950/60 p-5">
              <label className="mb-2 block text-xs uppercase tracking-[0.16em] text-slate-400">Email</label>
              <input className="w-full rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm outline-none ring-0" placeholder="user@college.edu" />
              <label className="mb-2 mt-4 block text-xs uppercase tracking-[0.16em] text-slate-400">Password</label>
              <input className="w-full rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm outline-none ring-0" placeholder="Enter password" type="password" />
              <button className="mt-5 w-full rounded-2xl bg-brand px-4 py-3 text-sm font-semibold text-white transition hover:bg-brand-soft">
                Authenticate with JWT API
              </button>
            </div>
          </div>
          <div className="grid gap-4">
            {roles.map((role) => (
              <Link className="rounded-3xl border border-white/10 bg-white/5 p-6 transition hover:border-brand/50 hover:bg-brand/10" href={role.href} key={role.title}>
                <h2 className="text-xl font-semibold text-white">{role.title}</h2>
                <p className="mt-3 text-sm text-slate-300">{role.description}</p>
              </Link>
            ))}
          </div>
        </div>
      </div>
    </main>
  );
}
