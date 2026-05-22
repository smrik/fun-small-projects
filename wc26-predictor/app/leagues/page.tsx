"use client";
import Avatar from "@/components/Avatar";

const leagues = [
  { name: "Engineering vs Design", size: 14, my: 3, leader: "Marco D", desc: "Cross-team rivalry. Currently engineering up by 18 pts." },
  { name: "Old guard (2018ers)",   size: 14, my: 5, leader: "Sven O",  desc: "Everyone who was here for the last World Cup." },
  { name: "Coffee chat fantasy",   size: 9,  my: 2, leader: "Aiko T",  desc: "The 11am coffee crowd. Lowest entry barrier." },
];

function ordinal(n: number) {
  return n === 1 ? "st" : n === 2 ? "nd" : n === 3 ? "rd" : "th";
}

export default function LeaguesPage() {
  return (
    <div className="page-wrap">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div>
          <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Mini-leagues</h1>
          <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>Same predictions, smaller groups. Useful for team-vs-team and friend pools.</div>
        </div>
        <button className="btn primary">+ Create league</button>
      </div>

      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 20, marginTop: 28 }}>
        {leagues.map((l, i) => (
          <div key={i} className="card" style={{ padding: "22px 24px" }}>
            <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
              <div>
                <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>{l.name}</h2>
                <div className="mute" style={{ fontSize: 13, marginTop: 4 }}>{l.desc}</div>
              </div>
              <span className="chip on">You: {l.my}{ordinal(l.my)}</span>
            </div>
            <div style={{ display: "flex", gap: 6, marginTop: 18 }}>
              {Array.from({ length: Math.min(l.size, 8) }).map((_, k) => (
                <Avatar key={k} name={`P${k + 1}`} size={28} />
              ))}
              {l.size > 8 && (
                <span className="av" style={{ width: 28, height: 28, fontSize: 11 }}>+{l.size - 8}</span>
              )}
            </div>
            <table className="data-table" style={{ marginTop: 18 }}>
              <tbody>
                {[
                  ["1", l.leader, 142],
                  ["2", "Priya R", 138],
                  ["3", "Marco D", 134],
                ].map(([rank, name, pts], j) => (
                  <tr key={j}>
                    <td className="ranked" style={{ padding: "10px 8px" }}>{rank}</td>
                    <td style={{ padding: "10px 8px" }}>{name}</td>
                    <td className="r" style={{ padding: "10px 8px", fontWeight: 600 }}>{pts}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            <div style={{ display: "flex", gap: 8, marginTop: 14 }}>
              <button className="btn sm">Open league</button>
              <button className="btn sm ghost">Copy invite link</button>
            </div>
          </div>
        ))}

        {/* Create card */}
        <div className="card" style={{ padding: "22px 24px", borderStyle: "dashed", display: "flex", flexDirection: "column", alignItems: "flex-start", gap: 14 }}>
          <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>+ Create a mini-league</h2>
          <div className="mute" style={{ fontSize: 13 }}>Add up to 40 people from the office pool. Same predictions, separate standings.</div>
          <div style={{ width: "100%" }}>
            <label style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", display: "block", marginBottom: 6 }}>League name</label>
            <input className="inp" placeholder="e.g. Marketing chaos team" />
          </div>
          <div style={{ width: "100%" }}>
            <label style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", display: "block", marginBottom: 6 }}>Add members</label>
            <input className="inp" placeholder="Type a name…" />
          </div>
          <button className="btn primary">Create league</button>
        </div>
      </div>
    </div>
  );
}
