import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "DSA Self-Tutor",
  description: "Learn Data Structures and Algorithms with AI-powered step-by-step guidance",
  keywords: ["DSA", "algorithms", "data structures", "coding", "LeetCode", "learning"],
  authors: [{ name: "DSA Self-Tutor" }],
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <head>
        <style>{`
          @keyframes pulse-slow {
            0%, 100% { opacity: 0.3; }
            50% { opacity: 0.8; }
          }
          @keyframes animation-delay-2000 {
            animation-delay: 2s;
          }
          @keyframes animation-delay-4000 {
            animation-delay: 4s;
          }
          .animate-pulse {
            animation: pulse-slow 3s cubic-bezier(0.4, 0, 0.6, 1) infinite;
          }
          .animation-delay-2000 {
            animation-delay: 2s;
          }
          .animation-delay-4000 {
            animation-delay: 4s;
          }
        `}</style>
      </head>
      <body className="bg-slate-950">
        {children}
      </body>
    </html>
  );
}
