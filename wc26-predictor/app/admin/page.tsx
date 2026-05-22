"use client";
import Flag from "@/components/Flag";
import Link from "next/link";

const recentOverrides = [
  ["Jun 10", "GER 2-1 TUN", "API had 1-1", "Priya R"],
  ["Jun 9",  "FRA 4-0 NZL", "manual entry", "Priya R"],
];

export default function AdminPage() {
  return (
    <div className="page-wrap" style={{ maxWidth: 920 }}>
      <div className="mute" style={{ fontSize: 12, marginBottom: 8 }}>
        <Link href="/" style={{ color: "var(--accent)" }}>Admin</Link>
        <span className="mute"> › </span>
        Override result
      </div>
      <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Admin tools</h1>
      <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>Results come from the FIFA API automatically. Use this only when the API is wrong or missing.</div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 280px", gap: 32, marginTop: 32 }}>
        {/* Main form */}
        <div>
          <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Override a match result</h2>
          <div style={{ marginTop: 18, padding: "22px 24px", border: "1px solid var(--rule)", borderRadius: 10, background: "#fff" }}>
            <div>
              <label style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", display: "block", marginBottom: 6 }}>Match</label>
              <div style={{ display: "flex", alignItems: "center", gap: 12, padding: "10px 12px", border: "1px solid var(--rule-strong)", borderRadius: 7, background: "var(--paper)" }}>
                <Flag code="ES" /><span style={{ fontWeight: 600 }}>Spain</span>
                <span className="mute">vs</span>
                <Flag code="BR" /><span style={{ fontWeight: 600 }}>Brazil</span>
                <span className="mute" style={{ marginLeft: "auto", fontSize: 12 }}>Thu Jun 12 · 15:00 · Group C</span>
              </div>
            </div>

            <div style={{ marginTop: 18 }}>
              <label style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", display: "block", marginBottom: 6 }}>Final score</label>
              <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                <input
                  className="inp mono"
                  defaultValue="2"
                  style={{ width: 80, textAlign: "center", fontSize: 18, fontWeight: 600, height: 50 }}
                />
                <span className="mute" style={{ fontSize: 20 }}>:</span>
                <input
                  className="inp mono"
                  defaultValue="1"
                  style={{ width: 80, textAlign: "center", fontSize: 18, fontWeight: 600, height: 50 }}
                />
              </div>
            </div>

            <div style={{ marginTop: 18 }}>
              <label style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", display: "block", marginBottom: 6 }}>Reason (visible to players)</label>
              <input className="inp" defaultValue="API delay — confirmed from FIFA.com" />
            </div>

            <div style={{ marginTop: 20, padding: "14px 16px", background: "var(--accent-soft)", borderRadius: 8, fontSize: 13, lineHeight: 1.6 }}>
              <b>This will:</b>
              <ul style={{ margin: "8px 0 0", paddingLeft: 18 }}>
                <li>Recalculate points for 32 players</li>
                <li>Send a Slack notice to <span className="mono">#wc-pool</span></li>
                <li>Log the override under your name</li>
              </ul>
            </div>

            <div style={{ display: "flex", gap: 10, marginTop: 24 }}>
              <button className="btn primary">Apply override</button>
              <button className="btn ghost">Cancel</button>
            </div>
          </div>
        </div>

        {/* Sidebar */}
        <aside>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em" }}>Recent overrides</div>
          <div style={{ display: "flex", flexDirection: "column", gap: 14, marginTop: 14, fontSize: 13 }}>
            {recentOverrides.map(([date, match, reason, by], i) => (
              <div key={i} style={{ paddingBottom: 10, borderBottom: "1px solid var(--rule)" }}>
                <div className="mono mute" style={{ fontSize: 12 }}>{date}</div>
                <div style={{ fontWeight: 600, marginTop: 2 }}>{match}</div>
                <div className="mute" style={{ fontSize: 12, marginTop: 2 }}>{reason} · {by}</div>
              </div>
            ))}
          </div>

          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginTop: 28 }}>Other admin</div>
          <div style={{ display: "flex", flexDirection: "column", gap: 8, marginTop: 10 }}>
            <button className="btn sm">Manage players (42)</button>
            <button className="btn sm">Resend invites</button>
            <button className="btn sm">Edit scoring rules</button>
            <button className="btn sm">Force recap email</button>
          </div>
        </aside>
      </div>
    </div>
  );
}
