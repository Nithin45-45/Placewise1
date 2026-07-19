import Link from "next/link";
import { SectionCard } from "@/components/section-card";
import { landingMetrics } from "@/lib/dashboard-data";

const featureGroups = [
  {
    title: "AI-first placement pipeline",
    body: "Resume parsing, ATS scoring, skill extraction, job matching, predictive placement scoring, and guided interview readiness."
  },
  {
    title: "Role-based SaaS dashboards",
    body: "Dedicated experiences for students, placement officers, and recruiters with analytics, status tracking, and workflow automation."
  },
  {
    title: "Production-shaped backend",
    body: "FastAPI, MongoDB, JWT auth, WebSockets, upload APIs, notification hooks, and extensible service boundaries."
  }
];

export default function HomePage() {
  return (
    <main className="grid-sheen min-h-screen px-4 py-6 md:px-8">
      <div className="mx-auto max-w-7xl space-y-6">
        <section className="glass-panel overflow-hidden p-6 md:p-10">
          <div className="grid gap-10 lg:grid-cols-[1.3fr_0.7fr]">
            <div className="space-y-6">
              <p className="section-heading">AI-Powered Student Placement SaaS</p>
              <h1 className="max-w-4xl text-4xl font-semibold leading-tight text-white md:text-6xl">
                Modern campus recruitment, redesigned with intelligence, speed, and clarity.
              </h1>
              <p className="max-w-2xl text-base text-slate-300 md:text-lg">
                Placewise helps colleges automate placement workflows end to end, from student readiness and resume scoring
                to recruiter ranking, interview scheduling, offer handling, and analytics.
              </p>
              <div className="flex flex-wrap gap-3">
                <Link className="rounded-full bg-brand px-5 py-3 text-sm font-semibold text-white transition hover:bg-brand-soft" href="/student">
                  Open Student Portal
                </Link>
                <Link className="rounded-full border border-white/15 px-5 py-3 text-sm font-semibold text-white transition hover:border-brand/50 hover:bg-white/5" href="/officer">
                  Placement Officer Dashboard
                </Link>
                <Link className="rounded-full border border-white/15 px-5 py-3 text-sm font-semibold text-white transition hover:border-brand/50 hover:bg-white/5" href="/recruiter">
                  Recruiter Workspace
                </Link>
              </div>
            </div>

            <div className="glass-panel relative overflow-hidden border border-brand/20 p-6">
              <div className="absolute right-0 top-0 h-40 w-40 rounded-full bg-brand/20 blur-3xl" />
              <div className="absolute bottom-0 left-0 h-32 w-32 rounded-full bg-accent/15 blur-3xl" />
              <div className="relative space-y-4">
                <p className="text-sm uppercase tracking-[0.2em] text-brand-glow">Live Intelligence Snapshot</p>
                {landingMetrics.map((metric) => (
                  <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-4" key={metric.label}>
                    <div className="flex items-center justify-between gap-4">
                      <span className="text-sm text-slate-300">{metric.label}</span>
                      <span className="text-xs uppercase tracking-[0.16em] text-success">{metric.delta}</span>
                    </div>
                    <p className="mt-2 text-3xl font-semibold text-white">{metric.value}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </section>

        <SectionCard
          eyebrow="Platform Layers"
          title="Everything a final-year placement platform should demonstrate"
          description="This codebase is structured like a production SaaS application while still being approachable enough for a B.Tech final-year project presentation and extension."
        >
          <div className="grid gap-4 md:grid-cols-3">
            {featureGroups.map((feature) => (
              <div className="rounded-3xl border border-white/10 bg-white/5 p-5" key={feature.title}>
                <h3 className="text-lg font-semibold text-white">{feature.title}</h3>
                <p className="mt-3 text-sm text-slate-300">{feature.body}</p>
              </div>
            ))}
          </div>
        </SectionCard>
      </div>
    </main>
  );
}

