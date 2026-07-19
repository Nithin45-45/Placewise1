export const landingMetrics = [
  { label: "Students matched", value: "8,420", delta: "+18%" },
  { label: "Recruiters onboarded", value: "142", delta: "+12%" },
  { label: "Offer conversion", value: "73%", delta: "+9%" },
  { label: "AI shortlisting time", value: "4 min", delta: "-61%" }
];

export const studentDashboard = {
  stats: [
    { label: "Placement readiness", value: "86", caption: "AI score / 100" },
    { label: "ATS score", value: "91%", caption: "Against top target role" },
    { label: "Open applications", value: "07", caption: "2 interviews scheduled" },
    { label: "Skill gap items", value: "03", caption: "Highest impact recommendations" }
  ],
  recommendations: [
    { title: "Software Engineer Intern", company: "Blue Orbit Labs", match: 94, location: "Bengaluru" },
    { title: "Data Analyst Graduate", company: "Insight Forge", match: 89, location: "Hyderabad" },
    { title: "Backend Developer", company: "Axiom Stack", match: 86, location: "Pune" }
  ],
  applications: [
    { company: "Blue Orbit Labs", role: "Software Engineer Intern", status: "Interview", updated: "Today" },
    { company: "Insight Forge", role: "Data Analyst Graduate", status: "Applied", updated: "Yesterday" },
    { company: "Axiom Stack", role: "Backend Developer", status: "Shortlisted", updated: "2 days ago" }
  ],
  skillGaps: [
    { skill: "System Design", priority: "High", resource: "Designing Data-Intensive Applications study track" },
    { skill: "SQL Optimization", priority: "Medium", resource: "Advanced SQL query tuning workshop" },
    { skill: "Behavioral Interview Stories", priority: "High", resource: "STAR framework mock interview pack" }
  ]
};

export const officerDashboard = {
  stats: [
    { label: "Eligible students", value: "1,284", caption: "Across 6 programs" },
    { label: "Active placement drives", value: "18", caption: "5 closing this week" },
    { label: "Placed students", value: "742", caption: "57.8% current season" },
    { label: "Avg shortlist accuracy", value: "88%", caption: "Based on recruiter feedback" }
  ],
  drives: [
    { name: "Global Systems 2026 Hiring", stream: "CSE, IT", cutoff: "CGPA 7.5+", candidates: 214 },
    { name: "Nova Analytics Associate Drive", stream: "CSE, ECE, MBA", cutoff: "CGPA 7.0+", candidates: 167 },
    { name: "Hexaware Consulting Drive", stream: "All branches", cutoff: "CGPA 6.5+", candidates: 442 }
  ],
  shortlist: [
    { student: "Aarav Sharma", score: 96, reason: "Strong DSA profile and internship relevance" },
    { student: "Diya Nair", score: 92, reason: "High ATS resume score and strong mock interview trend" },
    { student: "Rahul Menon", score: 90, reason: "Excellent project portfolio and communication score" }
  ]
};

export const recruiterDashboard = {
  stats: [
    { label: "Eligible candidates", value: "326", caption: "Auto-discovered for current opening" },
    { label: "Interview slots filled", value: "41", caption: "This week" },
    { label: "Offer acceptance", value: "82%", caption: "Rolling quarter average" },
    { label: "Screening time saved", value: "68%", caption: "Using AI ranking" }
  ],
  jobs: [
    { title: "Graduate Software Engineer", applicants: 118, stage: "Screening", salary: "8.5 LPA" },
    { title: "Business Analyst", applicants: 74, stage: "Interviewing", salary: "7.2 LPA" },
    { title: "Data Engineer Trainee", applicants: 56, stage: "Offers", salary: "9.1 LPA" }
  ],
  rankedCandidates: [
    { name: "Nisha Patel", fit: 95, note: "Excellent Python, FastAPI, DBMS, and capstone alignment" },
    { name: "Kabir Singh", fit: 91, note: "Strong communication and consistent coding round performance" },
    { name: "Sana Mirza", fit: 89, note: "High ML relevance and internship-backed project maturity" }
  ]
};

