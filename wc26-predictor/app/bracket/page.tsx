"use client";
import { useState } from "react";
import Flag from "@/components/Flag";
import Avatar from "@/components/Avatar";
import MatchModal from "@/components/MatchModal";
import { TEAMS, MATCHES } from "@/lib/data";

interface BracketMatch {
  a: typeof TEAMS.ESP;
  b: typeof TEAMS.ESP;
  sa: string;
  sb: string;
  pick: "a" | "b" | "";
  label?: string;
}

function BracketCard({ m }: { m: BracketMatch }) {
  return (
    <div className="card" style={{ padding: "10px 12px" }}>
      {m.label && (
        <div style={{ fontSize: 10, color: "var(--mute)", fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em", marginBottom: 4 }}>
          {m.label}
        </div>
      )}
      <div style={{ display: "grid", gridTemplateColumns: "24px 1fr 28px", gap: 8, alignItems: "center", padding: "4px 0", fontSize: 13, fontWeight: m.pick === "a" ? 600 : 400, borderBottom: "1px solid var(--rule)" }}>
        <Flag code={m.a.f} /><span>{m.a.full}</span><span className="mono" style={{ textAlign: "right" }}>{m.sa}</span>
      </div>
      <div style={{ display: "grid", gridTemplateColumns: "24px 1fr 28px", gap: 8, alignItems: "center", padding: "4px 0", fontSize: 13, fontWeight: m.pick === "b" ? 600 : 400 }}>
        <Flag code={m.b.f} /><span>{m.b.full}</span><span className="mono" style={{ textAlign: "right" }}>{m.sb}</span>
      </div>
    </div>
  );
}

const T = TEAMS;

const R16: BracketMatch[] = [
  { a: T.ESP, b: T.AUS, sa: "2", sb: "0", pick: "a" },
  { a: T.POR, b: T.JPN, sa: "3", sb: "1", pick: "a" },
  { a: T.NED, b: T.SEN, sa: "1", sb: "0", pick: "a" },
  { a: T.ARG, b: T.KOR, sa: "2", sb: "0", pick: "a" },
  { a: T.BRA, b: T.MEX, sa: "3", sb: "1", pick: "a" },
  { a: T.FRA, b: T.CRC, sa: "2", sb: "0", pick: "a" },
  { a: T.ENG, b: T.JPN, sa: "1", sb: "0", pick: "a" },
  { a: T.GER, b: T.USA, sa: "2", sb: "0", pick: "a" },
];

const QF: BracketMatch[] = [
  { a: T.ESP, b: T.POR, sa: "2", sb: "1", pick: "a" },
  { a: T.NED, b: T.ARG, sa: "1", sb: "2", pick: "b" },
  { a: T.BRA, b: T.FRA, sa: "1", sb: "3", pick: "b" },
  { a: T.ENG, b: T.GER, sa: "1", sb: "1", pick: "" },
];

const SF: BracketMatch[] = [
  { a: T.ESP, b: T.ARG, sa: "2", sb: "1", pick: "a" },
  { a: T.FRA, b: T.ENG, sa: "1", sb: "0", pick: "a" },
];

const FINAL: BracketMatch[] = [
  { a: T.ESP, b: T.FRA, sa: "2", sb: "0", pick: "a" },
];

export default function BracketPage() {
  const [showModal, setShowModal] = useState(false);
  const matchForModal = MATCHES[0];

  return (
    <div className="page-wrap">
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
        <div>
          <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>Bracket &amp; bonus picks</h1>
          <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>Locks at first knockout kickoff · Jul 4, 18:00 UTC</div>
        </div>
        <div style={{ display: "flex", gap: 8 }}>
          <button className="btn sm">Compare with…</button>
          <button className="btn sm">Reset bracket</button>
        </div>
      </div>

      {/* Bonus cards */}
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", gap: 16, marginTop: 24 }}>
        <div className="card" style={{ padding: "18px 20px" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em" }}>Tournament champion · +25 pts</div>
          <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 10 }}>
            <Flag code="ES" big />
            <div>
              <div style={{ fontSize: 17, fontWeight: 600 }}>Spain</div>
              <div className="mute" style={{ fontSize: 12 }}>Office consensus: Brazil (28%)</div>
            </div>
            <button className="btn sm ghost" style={{ marginLeft: "auto" }}>Change</button>
          </div>
        </div>
        <div className="card" style={{ padding: "18px 20px" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em" }}>Golden Boot · +15 pts</div>
          <div style={{ display: "flex", alignItems: "center", gap: 12, marginTop: 10 }}>
            <Avatar name="Lamine Yamal" size={40} />
            <div>
              <div style={{ fontSize: 17, fontWeight: 600 }}>Lamine Yamal</div>
              <div className="mute" style={{ fontSize: 12 }}>Spain · forward</div>
            </div>
            <button className="btn sm ghost" style={{ marginLeft: "auto" }}>Change</button>
          </div>
        </div>
        <div className="card" style={{ padding: "18px 20px" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em" }}>Group winners · +3 pts each</div>
          <div style={{ display: "flex", flexWrap: "wrap", gap: 6, marginTop: 10 }}>
            {[["A","MEX"],["B","ESP"],["C","ESP"],["D","FRA"],["E","ARG"],["F","GER"],["G","NED"],["H","POR"]].map(([g, code]) => (
              <span key={g} className="chip" style={{ padding: "4px 8px" }}>
                <span className="mute" style={{ fontSize: 10, fontWeight: 600 }}>{g}</span>
                <Flag code={code} />
              </span>
            ))}
          </div>
        </div>
      </div>

      {/* Bracket */}
      <h2 style={{ fontSize: 18, fontWeight: 600, margin: "36px 0 0" }}>Knockout bracket</h2>
      <div className="mute" style={{ fontSize: 13, marginTop: 4 }}>Click any match to set both score and winner.</div>

      <div className="bracket-wrap">
        <div className="bracket-col">
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginBottom: 4 }}>Round of 16</div>
          {R16.map((m, i) => <BracketCard key={i} m={m} />)}
        </div>
        <div className="bracket-col" style={{ justifyContent: "space-around" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginBottom: 4 }}>Quarter-finals</div>
          {QF.map((m, i) => <BracketCard key={i} m={m} />)}
        </div>
        <div className="bracket-col" style={{ justifyContent: "space-around" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginBottom: 4 }}>Semi-finals</div>
          {SF.map((m, i) => <BracketCard key={i} m={m} />)}
        </div>
        <div className="bracket-col" style={{ justifyContent: "center" }}>
          <div style={{ fontSize: 11, fontWeight: 600, color: "var(--mute)", textTransform: "uppercase", letterSpacing: ".08em", marginBottom: 4 }}>Final</div>
          {FINAL.map((m, i) => <BracketCard key={i} m={m} />)}
          <div style={{ textAlign: "center", marginTop: 14, padding: 14, background: "var(--accent-soft)", borderRadius: 8 }}>
            <div className="mute" style={{ fontSize: 11, fontWeight: 600, textTransform: "uppercase", letterSpacing: ".08em" }}>Your champion</div>
            <div style={{ marginTop: 6, display: "flex", alignItems: "center", gap: 8, justifyContent: "center" }}>
              <Flag code="ES" /><span style={{ fontSize: 17, fontWeight: 600 }}>Spain</span>
            </div>
          </div>
        </div>
      </div>

      {showModal && (
        <MatchModal match={matchForModal} onClose={() => setShowModal(false)} />
      )}
    </div>
  );
}
