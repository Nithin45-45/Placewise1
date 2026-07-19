import { AppShell } from "@/components/app-shell";
import { PipelineChart } from "@/components/charts/pipeline-chart";
import { SkillGapList } from "@/components/charts/skill-gap-list";
import { SectionCard } from "@/components/section-card";
import { StatCard } from "@/components/stat-card";
import type { SidebarItem } from "@/components/sidebar";
import { studentDashboard } from "@/lib/dashboard-data";

const sidebarItems: SidebarItem[] = [
  { href: "/student", label: "Overview" },
  { href: "/student", hash: "profile", label: "Profile Builder" },
  { href: "/student", hash: "resume", label: "Resume Intelligence" },
  { href: "/student", hash: "applications", label: "Applications" },
  { href: "/student", hash: "interview", label: "Mock Interview Coach" }
];

export default function StudentDashboardPage() {
  return (
    <AppShell items={sidebarItems} subtitle="Student Portal" title="Placewise Student">
      <SectionCard
        eyebrow="Career Pulse"
        title="A single workspace for readiness, matching, and applications"
        description="Students can complete their profile, upload resumes, evaluate ATS quality, discover high-fit jobs, and track progress across the full placement lifecycle."
      >
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          {studentDashboard.stats.map((stat) => (
            <StatCard key={stat.label} caption={stat.caption} label={stat.label} value={stat.value} />
          ))}
        </div>
      </SectionCard>

      <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <SectionCard
          eyebrow="Profile Builder"
          title="Structured student profile"
          description="This form captures the exact attributes used by the AI services: CGPA, skills, projects, certifications, experience, and preferred roles."
        >
          <div className="grid gap-4 md:grid-cols-2" id="profile">
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" defaultValue="8.46" placeholder="CGPA" />
            <input className="rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" defaultValue="Backend, Python, React, SQL" placeholder="Skills" />
            <textarea className="md:col-span-2 min-h-28 rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" defaultValue="Capstone: AI placement prediction, Final internship: backend APIs, Project: ATS resume analyzer" />
            <button className="rounded-2xl bg-brand px-4 py-3 text-sm font-semibold text-white">Save Profile</button>
            <button className="rounded-2xl border border-white/10 px-4 py-3 text-sm font-semibold text-white">Generate AI Resume</button>
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Placement Pipeline"
          title="Applications and outcomes"
          description="Students can track every application stage from submission to offer handling with real-time status updates."
        >
          <PipelineChart />
        </SectionCard>
      </div>

      <div className="grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
        <SectionCard
          eyebrow="AI Resume Intelligence"
          title="ATS score, parser insights, and job recommendations"
          description="The Python AI layer extracts skills and keywords from uploaded PDFs, compares them with job requirements, and produces readiness guidance."
        >
          <div className="grid gap-4 lg:grid-cols-2" id="resume">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <p className="text-sm uppercase tracking-[0.14em] text-brand-glow">Resume Upload</p>
              <div className="mt-4 rounded-2xl border border-dashed border-brand/35 bg-brand/10 p-6 text-sm text-slate-300">
                Drag and drop PDF resume here
              </div>
              <p className="mt-4 text-sm text-slate-400">Parsed skills: Python, FastAPI, React, MongoDB, SQL, NLP</p>
            </div>
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <p className="text-sm uppercase tracking-[0.14em] text-brand-glow">Recommended Jobs</p>
              <div className="mt-4 space-y-3">
                {studentDashboard.recommendations.map((job) => (
                  <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={`${job.company}-${job.title}`}>
                    <div className="flex items-center justify-between gap-4">
                      <div>
                        <p className="font-medium text-white">{job.title}</p>
                        <p className="text-sm text-slate-300">{job.company}</p>
                      </div>
                      <span className="rounded-full bg-success/15 px-3 py-1 text-xs font-semibold uppercase tracking-[0.14em] text-success">
                        {job.match}% fit
                      </span>
                    </div>
                    <p className="mt-3 text-xs uppercase tracking-[0.14em] text-slate-400">{job.location}</p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Skill Gap Engine"
          title="Highest impact next steps"
          description="The recommendation engine compares student skills with target job clusters and suggests the smallest high-value learning path."
        >
          <SkillGapList items={studentDashboard.skillGaps} />
        </SectionCard>
      </div>

      <div className="grid gap-6 xl:grid-cols-[1fr_1fr]">
        <SectionCard
          eyebrow="Application Tracking"
          title="Current applications"
          description="Students can monitor their job applications, recruiter interest, shortlist progress, and upcoming actions."
        >
          <div className="space-y-3" id="applications">
            {studentDashboard.applications.map((application) => (
              <div className="rounded-2xl border border-white/10 bg-white/5 p-4" key={`${application.company}-${application.role}`}>
                <div className="flex flex-wrap items-center justify-between gap-4">
                  <div>
                    <p className="font-medium text-white">{application.role}</p>
                    <p className="text-sm text-slate-300">{application.company}</p>
                  </div>
                  <div className="text-right">
                    <p className="text-sm font-semibold text-brand-glow">{application.status}</p>
                    <p className="text-xs uppercase tracking-[0.16em] text-slate-400">{application.updated}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </SectionCard>

        <SectionCard
          eyebrow="Mock Interview Assistant"
          title="Role-aware interview practice"
          description="The interview coach can generate role-specific questions, evaluate answers, and score communication, technical depth, and confidence."
        >
          <div className="space-y-4" id="interview">
            <div className="rounded-2xl border border-white/10 bg-slate-950/60 p-5">
              <p className="text-sm text-slate-300">Prompt</p>
              <p className="mt-2 text-base text-white">Explain how you would optimize a slow API endpoint backed by MongoDB.</p>
            </div>
            <textarea className="min-h-36 rounded-2xl border border-white/10 bg-white/5 px-4 py-3 text-sm" placeholder="Speak or type your answer here..." />
            <div className="rounded-2xl border border-success/20 bg-success/10 p-4 text-sm text-slate-100">
              AI feedback: strong backend concepts, add quantifiable impact, and mention indexing plus async I/O to improve recruiter confidence.
            </div>
          </div>
        </SectionCard>
      </div>
    </AppShell>
  );
}
