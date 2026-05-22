"use client";
import { useState } from "react";
import Flag from "@/components/Flag";
import MatchModal from "@/components/MatchModal";
import { MATCHES } from "@/lib/data";
import type { Match } from "@/lib/data";

function MatchRow({ m, onOpen }: { m: Match; onOpen: () => void }) {
  const locked = m.state === "final" || m.state === "live";
  return (
    <div className={`match-row${locked ? " locked" : ""}`} onClick={onOpen}>
      <span className="mono mute" style={{ fontSize: 12, lineHeight: 1.4 }}>
        <b style={{ display: "block", color: "var(--ink)", fontSize: 13, fontWeight: 600 }}>{m.time}</b>
        {m.date.split(" · ")[1]}
      </span>
      <span style={{ display: "flex", alignItems: "center", gap: 12, fontSize: 15 }}>
        <Flag code={m.a.c} /><span style={{ fontWeight: 600 }}>{m.a.full}</span>
        <span className="mute">v</span>
        <Flag code={m.b.c} /><span style={{ fontWeight: 600 }}>{m.b.full}</span>
        <span className="mute" style={{ fontSize: 11, padding: "2px 6px", border: "1px solid var(--rule)", borderRadius: 999 }}>Group {m.grp}</span>
      </span>
      <span className="mono" style={{ display: "flex", alignItems: "center", gap: 8, fontSize: 14 }}>
        {m.my ? (
          <>
            <span className="mute" style={{ fontSize: 11, textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>You</span>
            <span style={{ display: "inline-flex", alignItems: "center", gap: 4, padding: "3px 10px", border: "1px solid var(--rule-strong)", borderRadius: 6, background: "#fff" }}>
              {m.my.a}–{m.my.b}
            </span>
          </>
        ) : (
          <span className="mute" style={{ fontStyle: "italic" }}>— predict —</span>
        )}
      </span>
      <span className="mono mute" style={{ fontSize: 14, textAlign: "right" }}>
        {m.res ? (
          <><span style={{ fontSize: 11, textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600, marginRight: 8 }}>Final</span>
          <b style={{ color: "var(--ink)" }}>{m.res.a}–{m.res.b}</b></>
        ) : m.ko ? (
          <span style={{ fontSize: 12 }}>locks in {m.ko}</span>
        ) : null}
      </span>
      <span className="mono" style={{ fontSize: 14, fontWeight: 600, textAlign: "right", color: typeof m.pts === "number" && m.pts > 0 ? "var(--pos)" : "var(--mute)" }}>
        {typeof m.pts === "number" ? (m.pts > 0 ? `+${m.pts}` : "0") : ""}
      </span>
      <span className="mute" style={{ textAlign: "right" }}>›</span>
    </div>
  );
}

export default function PredictionsPage() {
  const [openId, setOpenId] = useState<string | null>(null);

  const groups: Record<string, Match[]> = {};
  MATCHES.forEach((m) => { (groups[m.d] = groups[m.d] || []).push(m); });
  const order = ["Today", "Tomorrow", "Yesterday"];
  const flatMatches = order.flatMap((d) => groups[d] ?? []);
  const openIdx = openId ? flatMatches.findIndex((m) => m.id === openId) : -1;

  return (
    <div className="page-wrap">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div>
          <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Your predictions</h1>
          <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>Group stage · matchday 1 · 64 matches total</div>
        </div>
        <div style={{ display: "flex", gap: 8 }}>
          <button className="btn sm">Jump to matchday ▾</button>
          <button className="btn sm">Filter ▾</button>
        </div>
      </div>

      {/* Stat row */}
      <div className="stat-row">
        <div className="stat-cell accent">
          <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>Next deadline</span>
          <span className="mono" style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", lineHeight: 1.05, color: "var(--accent-ink)" }}>2d 14h 22m</span>
          <span className="mute" style={{ fontSize: 12 }}>Spain vs Brazil · Thu Jun 12, 15:00 local</span>
        </div>
        <div className="stat-cell">
          <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>Open today</span>
          <span style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", lineHeight: 1.05 }}>3</span>
          <span className="mute" style={{ fontSize: 12 }}>1 predicted · 2 to go</span>
        </div>
        <div className="stat-cell">
          <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>Banked yesterday</span>
          <span style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", lineHeight: 1.05, color: "var(--pos)" }}>+5</span>
          <span className="mute" style={{ fontSize: 12 }}>MEX 2-1 CAN · exact score</span>
        </div>
        <div className="stat-cell">
          <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>Office rank</span>
          <span style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", lineHeight: 1.05 }}>
            4<span style={{ fontSize: 18, fontWeight: 500 }}>th</span>
          </span>
          <span style={{ fontSize: 12, color: "var(--pos)" }}>▲ 3 since yesterday</span>
        </div>
      </div>

      {/* Match list */}
      <div style={{ marginTop: 28, borderTop: "1px solid var(--rule)" }}>
        {order.map((day) => groups[day] && (
          <div key={day}>
            <div style={{
              padding: "22px 0 10px",
              display: "flex", alignItems: "baseline", justifyContent: "space-between",
              borderBottom: "1px solid var(--rule)",
              position: "sticky", top: 0, background: "var(--paper)", zIndex: 2,
            }}>
              <span style={{ fontSize: 11, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", fontWeight: 600 }}>
                {day} · {groups[day][0].date}
              </span>
              <span className="mute" style={{ fontSize: 12 }}>{groups[day].length} matches</span>
            </div>
            {groups[day].map((m) => (
              <MatchRow key={m.id} m={m} onOpen={() => setOpenId(m.id)} />
            ))}
          </div>
        ))}
      </div>

      <div style={{ marginTop: 24, textAlign: "center" }}>
        <button className="btn sm ghost">Load more matches ↓</button>
      </div>

      {openId && openIdx !== -1 && (
        <MatchModal
          match={flatMatches[openIdx]}
          onClose={() => setOpenId(null)}
          onPrev={openIdx > 0 ? () => setOpenId(flatMatches[openIdx - 1].id) : undefined}
          onNext={openIdx < flatMatches.length - 1 ? () => setOpenId(flatMatches[openIdx + 1].id) : undefined}
        />
      )}
    </div>
  );
}
