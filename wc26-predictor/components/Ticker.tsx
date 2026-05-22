"use client";
import { PLAYERS, ME_NAME } from "@/lib/data";

export default function Ticker() {
  const stream = [...PLAYERS, ...PLAYERS];
  return (
    <div
      className="ticker-wrap"
      style={{
        position: "relative",
        overflow: "hidden",
        background: "#1a1a1a",
        color: "#fbf8f1",
        flexShrink: 0,
      }}
      title="Office leaderboard · live"
    >
      <div
        className="ticker-inner mono"
        style={{ display: "flex", gap: 32, padding: "9px 0", whiteSpace: "nowrap" }}
      >
        {stream.map((p, i) => {
          const isMe = p.n === ME_NAME;
          const cls =
            p.d === "up" ? { color: "oklch(0.78 0.16 145)" } :
            p.d === "down" ? { color: "oklch(0.72 0.16 28)" } :
            { color: "#a39e94" };
          const arrow = p.d === "up" ? "▲" : p.d === "down" ? "▼" : "·";
          return (
            <span key={i} style={{ display: "inline-flex", alignItems: "baseline", gap: 8, fontSize: 12 }}>
              <span style={{ color: "#a39e94" }}>{(i % PLAYERS.length) + 1}.</span>
              {isMe ? (
                <span style={{ background: "var(--accent)", color: "#fff", padding: "2px 8px", borderRadius: 999, fontWeight: 600 }}>{p.n}</span>
              ) : (
                <span style={{ fontWeight: 600 }}>{p.n}</span>
              )}
              <span>{p.p}</span>
              <span style={cls}>{arrow} {p.t}</span>
            </span>
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 0, bottom: 0, left: 0, width: 60, background: "linear-gradient(to right, #1a1a1a, transparent)", pointerEvents: "none" }} />
      <div style={{ position: "absolute", top: 0, bottom: 0, right: 0, width: 60, background: "linear-gradient(to left, #1a1a1a, transparent)", pointerEvents: "none" }} />
    </div>
  );
}
