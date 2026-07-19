import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Placewise | AI Placement Management",
  description: "AI-powered campus placement management platform for students, officers, and recruiters."
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}

