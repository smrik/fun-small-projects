import type { Metadata } from "next";
import "./globals.css";
import TopBar from "@/components/TopBar";
import Ticker from "@/components/Ticker";

export const metadata: Metadata = {
  title: "WC 2026 · Office Prediction Pool",
  description: "FootyMail World Cup 2026 internal prediction pool",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" style={{ height: "100%" }}>
      <body style={{ minHeight: "100%", display: "flex", flexDirection: "column" }}>
        <TopBar />
        <Ticker />
        <main style={{ flex: 1 }}>
          {children}
        </main>
      </body>
    </html>
  );
}
