"use client";
import { useState, useEffect, useCallback } from "react";
import Flag from "./Flag";
import type { Match } from "@/lib/data";

interface Props {
  match: Match;
  onClose: () => void;
  onPrev?: () => void;
  onNext?: () => void;
}

export default function MatchModal({ match, onClose, onPrev, onNext }: Props) {
  const locked = match.state === "final" || match.state === "live";
  const [scoreA, setScoreA] = useState(match.my?.a ?? 0);
  const [scoreB, setScoreB] = useState(match.my?.b ?? 0);
  const [activeChip, setActiveChip] = useState<string | null>(null);

  const quickPicks = ["1-0", "2-1", "2-0", "3-1", "1-1", "2-2"];

  const applyChip = (chip: string) => {
    const [a, b] = chip.split("-").map(Number);
    setScoreA(a);
    setScoreB(b);
    setActiveChip(chip);
  };

  const handleKey = useCallback(
    (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
      if (e.key === "ArrowLeft" && onPrev) onPrev();
      if (e.key === "ArrowRight" && onNext) onNext();
    },
    [onClose, onPrev, onNext]
  );

  useEffect(() => {
    window.addEventListener("keydown", handleKey);
    return () => window.removeEventListener("keydown", handleKey);
  }, [handleKey]);

  return (
    <div
      className="modal-scrim"
      onClick={(e) => e.target === e.currentTarget && onClose()}
    >
      <div className="modal-box">
        {/* Header */}
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start", padding: "22px 32px", borderBottom: "1px solid var(--rule)" }}>
          <div>
            <div className="mute" style={{ fontSize: 12 }}>
              Group {match.grp} · Matchday 1{match.venue ? ` · ${match.venue}` : ""}
            </div>
            <h2 style={{ fontSize: 18, fontWeight: 600, margin: "4px 0 0" }}>
              {match.a.full} vs {match.b.full} · {match.date.split(" · ")[1]}, {match.time}
            </h2>
          </div>
          <button className="btn ghost" onClick={onClose} style={{ fontSize: 16 }}>✕</button>
        </div>

        {/* Body */}
        <div style={{ padding: "28px 36px 36px" }}>
          {/* Score entry */}
          {locked ? (
            <div style={{ textAlign: "center" }}>
              <div style={{ display: "grid", gridTemplateColumns: "1fr auto 1fr", alignItems: "center", gap: 24 }}>
                <div style={{ textAlign: "center" }}>
                  <Flag code={match.a.f} big />
                  <div style={{ fontSize: 20, fontWeight: 600, marginTop: 10 }}>{match.a.full}</div>
                </div>
                <div style={{ textAlign: "center" }}>
                  <div className="mono" style={{ fontSize: 40, fontWeight: 700, letterSpacing: "0.05em" }}>
                    {match.res?.a ?? "?"} – {match.res?.b ?? "?"}
                  </div>
                  <div className="mute" style={{ fontSize: 12, marginTop: 4 }}>Final</div>
                  {match.my && (
                    <div style={{ marginTop: 8, fontSize: 13 }}>
                      Your pick: <span className="mono" style={{ fontWeight: 600 }}>{match.my.a}–{match.my.b}</span>
                      {match.pts !== undefined && (
                        <span style={{ marginLeft: 8, color: match.pts > 0 ? "var(--pos)" : "var(--mute)", fontWeight: 600 }}>
                          {match.pts > 0 ? `+${match.pts}` : "0 pts"}
                        </span>
                      )}
                    </div>
                  )}
                </div>
                <div style={{ textAlign: "center" }}>
                  <Flag code={match.b.f} big />
                  <div style={{ fontSize: 20, fontWeight: 600, marginTop: 10 }}>{match.b.full}</div>
                </div>
              </div>
            </div>
          ) : (
            <>
              <div style={{ display: "grid", gridTemplateColumns: "1fr auto 1fr", alignItems: "center", gap: 24 }}>
                <div style={{ textAlign: "center" }}>
                  <Flag code={match.a.f} big />
                  <div style={{ fontSize: 20, fontWeight: 600, marginTop: 10 }}>{match.a.full}</div>
                  <div className="mute" style={{ fontSize: 12, marginTop: 2 }}>FIFA #2 · WWDWW</div>
                </div>
                <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
                  <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
                    <button className="step-btn" onClick={() => setScoreA(Math.max(0, scoreA - 1))}>−</button>
                    <span className="step-val">{scoreA}</span>
                    <button className="step-btn" onClick={() => setScoreA(scoreA + 1)}>+</button>
                  </div>
                  <span className="mono mute" style={{ fontSize: 20 }}>:</span>
                  <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
                    <button className="step-btn" onClick={() => setScoreB(Math.max(0, scoreB - 1))}>−</button>
                    <span className="step-val">{scoreB}</span>
                    <button className="step-btn" onClick={() => setScoreB(scoreB + 1)}>+</button>
                  </div>
                </div>
                <div style={{ textAlign: "center" }}>
                  <Flag code={match.b.f} big />
                  <div style={{ fontSize: 20, fontWeight: 600, marginTop: 10 }}>{match.b.full}</div>
                  <div className="mute" style={{ fontSize: 12, marginTop: 2 }}>FIFA #5 · WDWWD</div>
                </div>
              </div>

              {/* Quick picks */}
              <div style={{ display: "flex", gap: 8, justifyContent: "center", marginTop: 18, flexWrap: "wrap" }}>
                <span className="mute" style={{ fontSize: 11, fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em", alignSelf: "center", marginRight: 6 }}>Quick picks</span>
                {quickPicks.map((s) => (
                  <span key={s} className={`chip${activeChip === s ? " on" : ""}`} onClick={() => applyChip(s)}>{s}</span>
                ))}
              </div>

              {/* Info row */}
              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: 18, marginTop: 32 }}>
                <div>
                  <div className="mute" style={{ fontSize: 11, fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em" }}>Office prediction split</div>
                  <div style={{ marginTop: 10 }}>
                    <div style={{ display: "flex", height: 8, borderRadius: 99, overflow: "hidden" }}>
                      <div style={{ flex: 41, background: "var(--accent)" }} />
                      <div style={{ flex: 22, background: "#cbc4b3" }} />
                      <div style={{ flex: 37, background: "#1a1a1a" }} />
                    </div>
                    <div style={{ display: "flex", justifyContent: "space-between", marginTop: 8, fontSize: 12 }} className="mono">
                      <span>{match.a.c} win · 41%</span>
                      <span>Draw · 22%</span>
                      <span>{match.b.c} win · 37%</span>
                    </div>
                    <div className="mute" style={{ fontSize: 12, marginTop: 8 }}>
                      32 / 42 players have picked. Most popular score: <b style={{ color: "var(--ink)" }}>2-1 {match.a.c}</b>.
                    </div>
                  </div>
                </div>
                <div>
                  <div className="mute" style={{ fontSize: 11, fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em" }}>Possible points</div>
                  <div style={{ marginTop: 10, fontSize: 13, display: "flex", flexDirection: "column", gap: 6 }}>
                    {[
                      [`${match.a.full} to win`, "+1"],
                      ["Correct goal difference (+1)", "+2"],
                      [`Exact score ${scoreA}-${scoreB}`, "+5"],
                    ].map(([k, v], i) => (
                      <div key={i} style={{ display: "flex", justifyContent: "space-between", padding: "6px 0", borderBottom: "1px solid var(--rule)" }}>
                        <span>{k}</span>
                        <span className="mono" style={{ fontWeight: 600 }}>{v}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>

              {/* H2H */}
              <div style={{ marginTop: 32 }}>
                <div className="mute" style={{ fontSize: 11, fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em" }}>Last 5 head-to-head</div>
                <div style={{ display: "flex", gap: 10, marginTop: 10, flexWrap: "wrap" }}>
                  {["ESP 2-1 BRA", "BRA 3-3 ESP", "ESP 0-1 BRA", "BRA 1-2 ESP", "ESP 2-2 BRA"].map((x, i) => (
                    <span key={i} className="mono" style={{ padding: "5px 10px", border: "1px solid var(--rule)", borderRadius: 6, fontSize: 12, background: "#fbf8f1" }}>{x}</span>
                  ))}
                </div>
              </div>
            </>
          )}

          {/* Footer */}
          <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center", marginTop: 36, paddingTop: 20, borderTop: "1px solid var(--rule)" }}>
            <div className="mute" style={{ fontSize: 12 }}>
              {locked ? (
                "Match has finished."
              ) : (
                <>Locks in <span className="mono" style={{ color: "var(--ink)", fontWeight: 600 }}>{match.ko}</span> · auto-saved while you tweak</>
              )}
            </div>
            <div style={{ display: "flex", gap: 10 }}>
              {onPrev && <button className="btn" onClick={onPrev}>◀ Previous</button>}
              {onNext && <button className="btn primary" onClick={onNext}>Save · next ▶</button>}
              {!onNext && <button className="btn primary" onClick={onClose}>Close</button>}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
