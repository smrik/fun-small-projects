import Avatar from "@/components/Avatar";

const recentPicks = [
  ["Wed Jun 11", "MEX", "CAN", "2-1", "2-1", 5, "exact"],
  ["Wed Jun 11", "USA", "JAM", "2-0", "1-1", 0, "wrong"],
  ["Tue Jun 10", "BRA", "CMR", "3-1", "3-1", 5, "exact"],
  ["Tue Jun 10", "ESP", "PER", "2-0", "3-0", 3, "goal-diff"],
  ["Mon Jun 9",  "FRA", "NZL", "4-0", "4-0", 5, "exact"],
  ["Mon Jun 9",  "GER", "TUN", "2-1", "1-1", 0, "wrong"],
] as const;

const pointSources = [
  ["Exact scores (7)", "35 pts", 56],
  ["Goal difference (14)", "28 pts", 45],
  ["Correct outcome (21)", "21 pts", 34],
  ["Group winners (so far)", "9 pts", 15],
  ["Bonus picks (pending)", "35 pts", 56],
] as const;

export default function ProfilePage() {
  return (
    <div className="page-wrap">
      <div style={{ display: "flex", alignItems: "center", gap: 20 }}>
        <Avatar name="Jamie K" size={64} />
        <div>
          <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Jamie K</h1>
          <div className="mute" style={{ marginTop: 4, fontSize: 14 }}>jamie@fm.co · joined the pool Jun 4, 2026</div>
        </div>
      </div>

      {/* Stat row */}
      <div className="stat-row" style={{ gridTemplateColumns: "repeat(5,1fr)" }}>
        {[
          { lbl: "Total points", big: "128", sub: "4th of 42" },
          { lbl: "Exact scores", big: "7", sub: "+35 pts banked" },
          { lbl: "Correct outcomes", big: "21 / 32", sub: "65.6% hit rate" },
          { lbl: "Avg per match", big: "4.0", sub: "office avg 3.4" },
          { lbl: "Best matchday", big: "+18", sub: "Wed Jun 11 · 3/3 exact" },
        ].map((s, i) => (
          <div key={i} className="stat-cell">
            <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>{s.lbl}</span>
            <span style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", lineHeight: 1.05 }}>{s.big}</span>
            <span className="mute" style={{ fontSize: 12 }}>{s.sub}</span>
          </div>
        ))}
      </div>

      {/* Body */}
      <div style={{ display: "grid", gridTemplateColumns: "1.6fr 1fr", gap: 36, marginTop: 36 }}>
        <div>
          <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Recent picks</h2>
          <table className="data-table" style={{ marginTop: 14 }}>
            <thead>
              <tr>
                <th>Match</th>
                <th style={{ textAlign: "right" }}>Your pick</th>
                <th style={{ textAlign: "right" }}>Result</th>
                <th style={{ textAlign: "right" }}>Points</th>
              </tr>
            </thead>
            <tbody>
              {recentPicks.map((r, i) => (
                <tr key={i}>
                  <td>
                    <span className="mute" style={{ fontSize: 12 }}>{r[0]}</span>
                    <br />
                    <span style={{ fontWeight: 500 }}>{r[1]} vs {r[2]}</span>
                  </td>
                  <td className="r">{r[3]}</td>
                  <td className="r" style={{ fontWeight: 600 }}>{r[4]}</td>
                  <td className="r">
                    <span style={{ color: (r[5] as number) > 0 ? "var(--pos)" : "var(--mute)", fontWeight: 600 }}>
                      +{r[5]}
                    </span>
                    <br />
                    <span style={{ fontSize: 11, color: "var(--mute)" }}>{r[6]}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div>
          <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Where points came from</h2>
          <div style={{ marginTop: 14, display: "flex", flexDirection: "column", gap: 14 }}>
            {pointSources.map(([label, pts, pct], i) => (
              <div key={i}>
                <div style={{ display: "flex", justifyContent: "space-between", fontSize: 13 }}>
                  <span>{label}</span>
                  <span className="mono" style={{ fontWeight: 600 }}>{pts}</span>
                </div>
                <div style={{ height: 6, background: "#e7e2d4", borderRadius: 99, marginTop: 6, overflow: "hidden" }}>
                  <div style={{ width: `${pct}%`, height: "100%", background: "var(--accent)" }} />
                </div>
              </div>
            ))}
          </div>

          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginTop: 28 }}>Favorite pick</div>
          <div style={{ marginTop: 6, fontSize: 14 }}>
            You pick <b>Spain to win</b> more than anyone else in the office (8 of 12 matches involving Spain).
          </div>
        </div>
      </div>
    </div>
  );
}
