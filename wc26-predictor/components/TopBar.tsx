"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import Avatar from "./Avatar";
import { ME_NAME } from "@/lib/data";

const NAV = [
  ["/", "Predictions"],
  ["/bracket", "Bracket & bonuses"],
  ["/leaderboard", "Leaderboard"],
  ["/leagues", "Mini-leagues"],
  ["/profile", "My history"],
  ["/rules", "Rules"],
] as const;

export default function TopBar() {
  const path = usePathname();

  return (
    <div className="top-bar">
      <div style={{ display: "flex", alignItems: "baseline", gap: 10 }}>
        <span style={{ fontWeight: 700, fontSize: 18, letterSpacing: "-0.01em" }}>FootyMail</span>
        <span className="mono mute" style={{ fontSize: 11, letterSpacing: ".08em", textTransform: "uppercase" }}>
          WC 2026 · Office Pool
        </span>
      </div>

      <nav style={{ display: "flex", gap: 28 }}>
        {NAV.map(([href, label]) => {
          const active = path === href || (href !== "/" && path.startsWith(href));
          return (
            <Link
              key={href}
              href={href}
              className={`nav-link${active ? " active" : ""}`}
              style={{
                fontSize: 13,
                color: active ? "var(--ink)" : "var(--mute)",
                textDecoration: "none",
                fontWeight: active ? 600 : 400,
                padding: "4px 0",
              }}
            >
              {label}
            </Link>
          );
        })}
      </nav>

      <div style={{ display: "flex", alignItems: "center", gap: 12, fontSize: 13 }}>
        <span className="mute">Jamie K · 4th</span>
        <span className="mono" style={{ fontWeight: 600 }}>128 pts</span>
        <Avatar name={ME_NAME} size={24} />
      </div>
    </div>
  );
}
