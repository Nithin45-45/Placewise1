import { AppShell } from "@/components/app-shell";
import { PipelineChart } from "@/components/charts/pipeline-chart";
import { SectionCard } from "@/components/section-card";
import { StatCard } from "@/components/stat-card";
import type { SidebarItem } from "@/components/sidebar";
import { officerDashboard } from "@/lib/dashboard-data";

const sidebarItems: SidebarItem[] = [
  { href: "/officer", label: "Overview" },
  { href: "/officer", hash: "drives", label: "Placement Drives" },
  { href: "/officer", hash: "filters", label: "Eligibility Filters" },
  { href: "/officer", hash: "shortlist", label: "AI Shortlist" },
  { href: "/officer", hash: "analytics", label: "Analytics" },
];

export default function OfficerDashboardPage() {
  return (
    <AppShell items={sidebarItems} subtitle="Placement Office" title="Placement Officer">
      <SectionCard
        eyebrow="Command Center"
        title="Drive management and institutional analytics"
        description="Placement officers can create drives, manage eligibility, shortlist candidates with AI, notify students, and monitor placement trends at scale."
      >
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {officerDashboard.stats.map((stat) => (
            <StatCard key={stat.label} caption={stat.caption} label={stat.label} value={stat.value} />
          ))}
        </div>
      </SectionCard>

      <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <SectionCard
          eyebrow="Placement Drives"
          title="Create and manage active campus drives"
          description="Drive configuration supports recruiter details, eligibility rules, automatic notifications, and data exports."
        >
          <div className="grid gap-4 md:grid-cols-2" id="drives">
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Drive title" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Eligible streams" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Minimum CGPA" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Last application date" />
            <textarea className="md:col-span-2 min-h-28 rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Job description and drive notes" />
            <button className="rounded-2xl bg-brand px-4 py-3 text-sm font-semibold text-white">Publish Drive</button>
            <button className="rounded-2xl border border-white/10 px-4 py-3 text-sm font-semibold text-white">Export Report</button>
          </div>
          <div className="mt-6 space-y-3">
            {officerDashboard.drives.map((drive) => (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={drive.name}>
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <div>
                    <p className="font-medium text-white">{drive.name}</p>
                    <p className="text-sm text-slate-300">{drive.stream}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-semibold text-brand-glow">{drive.cutoff}</p>
                    <p className="text-xs uppercase tracking-[0.14em] text-slate-400">{drive.candidates} candidates</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Analytics"
          title="Season progress at a glance"
          description="Visual summaries help officers review application throughput, shortlist conversion, interviews, and placement outcomes."
        >
          <div id="analytics">
            <PipelineChart />
          </div>
        </SectionCard>
      </div>

      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <SectionCard
          eyebrow="Eligibility Filters"
          title="AI-aware candidate discovery"
          description="Run cutoff-based filtering and enrich it with resume quality, skill confidence, and interview preparedness signals."
        >
          <div className="grid gap-4" id="filters">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <p className="text-sm text-slate-300">Configured Rules</p>
              <p className="mt-2 text-base text-white">CGPA ≥ 7.5, no active backlogs, skills contain Python or Java, readiness score above 70.</p>
            </div>
            <div className="rounded-2xl border border-brand/20 bg-brand/10 p-5 text-sm text-slate-100">
              AI suggestion: widen the pool by including students with strong project depth but CGPA between 7.2 and 7.5 for backend-heavy roles.
            </div>
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Shortlist Engine"
          title="Top recommended students for the selected drive"
          description="The shortlisting service combines eligibility, job match, ATS score, predicted success probability, and interview performance."
        >
          <div className="space-y-3" id="shortlist">
            {officerDashboard.shortlist.map((student) => (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={student.student}>
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <div>
                    <p className="font-medium text-white">{student.student}</p>
                    <p className="text-sm text-slate-300">{student.reason}</p>
                  </div>
                  <span className="rounded-full bg-success/15 px-3 py-1 text-xs font-semibold uppercase tracking-[0.14em] text-success">
                    {student.score}/100
                  </span>
                </div>
              </div>
            ))}
          </div>
        </SectionCard>
      </div>
    </AppShell>
  );
}
