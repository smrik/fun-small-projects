"use client";
import { useState } from "react";
import Avatar from "@/components/Avatar";
import { PLAYERS, ME_NAME } from "@/lib/data";

export default function LeaderboardPage() {
  const [league, setLeague] = useState("Office (42)");
  const [range, setRange] = useState("This week");

  const leagues = ["Office (42)", "Engineering vs Design (14)", "Old guard (14)", "Coffee chat (9)"];
  const ranges = ["All time", "This week", "Today"];

  return (
    <div className="page-wrap">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div>
          <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Leaderboard</h1>
          <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>42 players · positions update within 30 seconds of every goal.</div>
        </div>
        <div style={{ display: "flex", gap: 8, alignItems: "center" }}>
          <span style={{ display: "inline-flex", alignItems: "center", gap: 6, fontSize: 12, color: "var(--pos)", fontWeight: 600 }}>
            <span className="live-dot" style={{ width: 8, height: 8, borderRadius: "50%", background: "var(--pos)", display: "inline-block" }} />
            Live
          </span>
          <button className="btn sm">Export CSV</button>
        </div>
      </div>

      {/* Filter chips */}
      <div style={{ display: "flex", gap: 8, marginTop: 20, flexWrap: "wrap" }}>
        {leagues.map((l) => (
          <span key={l} className={`chip${league === l ? " on" : ""}`} onClick={() => setLeague(l)}>{l}</span>
        ))}
        <span style={{ flex: 1 }} />
        {ranges.map((r) => (
          <span key={r} className={`chip${range === r ? " on" : ""}`} onClick={() => setRange(r)}>{r}</span>
        ))}
      </div>

      <table className="data-table" style={{ marginTop: 20 }}>
        <thead>
          <tr>
            <th style={{ width: 48 }}>#</th>
            <th>Player</th>
            <th style={{ width: 90, textAlign: "right" }}>Points</th>
            <th style={{ width: 90, textAlign: "right" }}>This wk</th>
            <th style={{ width: 90, textAlign: "right" }}>Exact</th>
            <th style={{ width: 90, textAlign: "right" }}>Hit rate</th>
            <th style={{ width: 80, textAlign: "right" }}>Trend</th>
          </tr>
        </thead>
        <tbody>
          {PLAYERS.map((p, i) => {
            const isMe = p.n === ME_NAME;
            const trend = p.d === "up" ? "up" : p.d === "down" ? "dn" : "flat";
            const arrow = p.d === "up" ? "▲" : p.d === "down" ? "▼" : "—";
            return (
              <tr key={i} className={isMe ? "me" : ""}>
                <td className="ranked">{i + 1}</td>
                <td>
                  <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
                    <Avatar name={p.n} size={24} />
                    {p.n}
                    {isMe && <span style={{ fontSize: 11, color: "var(--accent-ink)", fontWeight: 600 }}>· you</span>}
                  </div>
                </td>
                <td className="r" style={{ fontWeight: 600 }}>{p.p}</td>
                <td className="r">+{Math.round(p.p * 0.12)}</td>
                <td className="r">{Math.floor(p.p / 22)} / {Math.floor(p.p / 14)}</td>
                <td className="r">{60 - i * 2}%</td>
                <td className="r">
                  <span className={`trend-${trend}`}>{arrow} {p.t}</span>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>

      <div className="mute" style={{ marginTop: 14, fontSize: 12, textAlign: "center" }}>
        … 30 more players.{" "}
        <a style={{ color: "var(--accent)", cursor: "pointer" }}>Show all 42</a>
      </div>
    </div>
  );
}
