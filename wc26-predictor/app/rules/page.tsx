export default function RulesPage() {
  return (
    <div className="page-wrap" style={{ maxWidth: 820 }}>
      <h1 style={{ fontSize: 28, fontWeight: 700, letterSpacing: "-0.02em", margin: 0 }}>How scoring works</h1>
      <div className="mute" style={{ marginTop: 6, fontSize: 14 }}>Tiered: you get credit for being close, more for being exact.</div>

      <div style={{ marginTop: 36 }}>
        <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Per-match scoring</h2>
        <table className="data-table" style={{ marginTop: 14 }}>
          <thead>
            <tr>
              <th>What you got right</th>
              <th style={{ textAlign: "right" }}>Points</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>
                Correct outcome (win / draw / loss)
                <br /><span className="mute" style={{ fontSize: 12 }}>e.g. picked Spain to win, Spain won</span>
              </td>
              <td className="r" style={{ fontWeight: 600 }}>+1</td>
            </tr>
            <tr>
              <td>
                Correct goal difference
                <br /><span className="mute" style={{ fontSize: 12 }}>e.g. picked 2-0, actual 3-1</span>
              </td>
              <td className="r" style={{ fontWeight: 600 }}>
                +2 <span className="mute" style={{ fontSize: 11, fontWeight: 400 }}>(stacks with outcome)</span>
              </td>
            </tr>
            <tr>
              <td>
                Exact score
                <br /><span className="mute" style={{ fontSize: 12 }}>e.g. picked 2-1, actual 2-1</span>
              </td>
              <td className="r" style={{ fontWeight: 600, color: "var(--accent-ink)" }}>
                +5 <span className="mute" style={{ fontSize: 11, fontWeight: 400 }}>(replaces +1/+2)</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div style={{ marginTop: 36 }}>
        <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Knockout bonus</h2>
        <table className="data-table" style={{ marginTop: 14 }}>
          <thead>
            <tr>
              <th>What you got right</th>
              <th style={{ textAlign: "right" }}>Points</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Correct team advances</td>
              <td className="r" style={{ fontWeight: 600 }}>+4 per round</td>
            </tr>
          </tbody>
        </table>
        <div className="mute" style={{ marginTop: 10, fontSize: 13 }}>
          Stacks per round. Picking Spain to make the final earns +4 (R16) + +4 (QF) + +4 (SF) = +12.
        </div>
      </div>

      <div style={{ marginTop: 36 }}>
        <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Pre-tournament bonuses</h2>
        <table className="data-table" style={{ marginTop: 14 }}>
          <thead>
            <tr>
              <th>What you got right</th>
              <th style={{ textAlign: "right" }}>Points</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Correct group winner (1st)</td>
              <td className="r" style={{ fontWeight: 600 }}>+3 each · 8 groups</td>
            </tr>
            <tr>
              <td>Tournament champion</td>
              <td className="r" style={{ fontWeight: 600, color: "var(--accent-ink)" }}>+25</td>
            </tr>
            <tr>
              <td>Golden Boot (top scorer)</td>
              <td className="r" style={{ fontWeight: 600, color: "var(--accent-ink)" }}>+15</td>
            </tr>
          </tbody>
        </table>
        <div className="mute" style={{ marginTop: 10, fontSize: 13 }}>
          All bonus picks lock at first whistle of the tournament (Thu Jun 11, 16:00 UTC).
        </div>
      </div>

      <div style={{ marginTop: 36, padding: "22px 24px", background: "var(--accent-soft)", border: "1px solid var(--rule)", borderRadius: 10 }}>
        <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0, color: "var(--accent-ink)" }}>Maximum possible: 530 pts</h2>
        <div style={{ marginTop: 8, fontSize: 13, lineHeight: 1.6 }}>
          104 matches × +5 (exact) = 520. + Champion 25, Golden Boot 15, 8 group winners × 3 = 24, KO progression × +4 = up to 60.
          <br />
          <span className="mute">In a typical year the leader finishes around 180–220 pts.</span>
        </div>
      </div>

      <div style={{ marginTop: 36 }}>
        <h2 style={{ fontSize: 18, fontWeight: 600, margin: 0 }}>Tiebreakers</h2>
        <ol style={{ fontSize: 14, lineHeight: 1.7, marginTop: 12, paddingLeft: 20 }}>
          <li>Number of exact scores</li>
          <li>Number of correct outcomes</li>
          <li>Total predictions submitted (the engaged win)</li>
          <li>Coin flip in the office, broadcast on Slack</li>
        </ol>
      </div>
    </div>
  );
}
