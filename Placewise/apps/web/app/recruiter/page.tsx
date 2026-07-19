import { AppShell } from "@/components/app-shell";
import { SectionCard } from "@/components/section-card";
import { StatCard } from "@/components/stat-card";
import type { SidebarItem } from "@/components/sidebar";
import { recruiterDashboard } from "@/lib/dashboard-data";

const sidebarItems: SidebarItem[] = [
  { href: "/recruiter", label: "Overview" },
  { href: "/recruiter", hash: "jobs", label: "Job Posting" },
  { href: "/recruiter", hash: "discover", label: "Candidate Discovery" },
  { href: "/recruiter", hash: "interviews", label: "Interview Scheduling" },
  { href: "/recruiter", hash: "offers", label: "Offers" }
];

export default function RecruiterDashboardPage() {
  return (
    <AppShell items={sidebarItems} subtitle="Recruiter Portal" title="Recruiter Workspace">
      <SectionCard
        eyebrow="Hiring Console"
        title="Discover, rank, and engage qualified campus talent"
        description="Recruiters can register their company, post jobs, discover candidates who meet eligibility, schedule interviews, and handle offer letters in one place."
      >
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {recruiterDashboard.stats.map((stat) => (
            <StatCard key={stat.label} caption={stat.caption} label={stat.label} value={stat.value} />
          ))}
        </div>
      </SectionCard>

      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <SectionCard
          eyebrow="Company Profile"
          title="Recruiter registration and job posting"
          description="The recruiter portal supports company onboarding, role details, compensation, required skills, and application timelines."
        >
          <div className="grid gap-4 md:grid-cols-2" id="jobs">
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Company name" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Role title" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Compensation" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Location" />
            <textarea className="md:col-span-2 min-h-28 rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Role responsibilities and required skills" />
            <button className="rounded-2xl bg-brand px-4 py-3 text-sm font-semibold text-white">Publish Opening</button>
            <button className="rounded-2xl border border-white/10 px-4 py-3 text-sm font-semibold text-white">Save Draft</button>
          </div>
          <div className="mt-6 space-y-3">
            {recruiterDashboard.jobs.map((job) => (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={job.title}>
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <div>
                    <p className="font-medium text-white">{job.title}</p>
                    <p className="text-sm text-slate-300">{job.salary}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-semibold text-brand-glow">{job.stage}</p>
                    <p className="text-xs uppercase tracking-[0.16em] text-slate-400">{job.applicants} applicants</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="AI Candidate Ranking"
          title="Eligible candidate discovery and fit scoring"
          description="Candidate ranking combines academic eligibility, skill overlap, resume quality, interview history, and recruiter-specific requirements."
        >
          <div className="space-y-3" id="discover">
            {recruiterDashboard.rankedCandidates.map((candidate) => (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={candidate.name}>
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <div>
                    <p className="font-medium text-white">{candidate.name}</p>
                    <p className="text-sm text-slate-300">{candidate.note}</p>
                  </div>
                  <span className="rounded-full bg-success/15 px-3 py-1 text-xs font-semibold uppercase tracking-[0.14em] text-success">
                    {candidate.fit}% fit
                  </span>
                </div>
              </div>
            ))}
          </div>
        </SectionCard>
      </div>

      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <SectionCard
          eyebrow="Interview Scheduling"
          title="Structured interview coordination"
          description="Interview rounds, slots, feedback, and panel allocations can be managed with real-time notifications to students and placement officers."
        >
          <div className="space-y-4" id="interviews">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <p className="text-sm text-slate-300">Upcoming Slot</p>
              <p className="mt-2 text-white">Technical Round • April 15 • 11:00 AM IST • 12 shortlisted candidates</p>
            </div>
            <button className="rounded-2xl bg-brand px-4 py-3 text-sm font-semibold text-white">Schedule Interviews</button>
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Offer Handling"
          title="Offer letter status and acceptance tracking"
          description="Recruiters can issue offers, monitor acceptance, and coordinate final placement outcomes with the college placement office."
        >
          <div className="space-y-4" id="offers">
            <div className="rounded-2xl border border-success/20 bg-success/10 p-5 text-sm text-slate-100">
              14 offers released, 11 accepted, 2 pending, 1 declined.
            </div>
            <button className="rounded-2xl border border-white/10 px-4 py-3 text-sm font-semibold text-white">Generate Offer Letter</button>
          </div>
        </SectionCard>
      </div>
    </AppShell>
  );
}
