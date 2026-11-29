import type { Metadata } from "next";
import type { ReactNode } from "react";

import "./globals.css";
import { RiskDisclaimer } from "../components/disclaimers/RiskDisclaimer";
import { AppShell } from "../components/layout/AppShell";

export const metadata: Metadata = {
  title: "AI Quant MVP",
  description: "Local-first AI quant trading MVP",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <AppShell>
          <div className="space-y-6">
            <RiskDisclaimer />
            {children}
          </div>
        </AppShell>
      </body>
    </html>
  );
}
