type Props = {
  history: any[];
};

const modeName = (m: number) => (m === 0 ? 'Growth' : m === 1 ? 'Neutral' : 'Defensive');

export default function HistoryCard({ history }: Props) {
  return (
    <div className="card" style={{ gridColumn: 'span 12' }}>
      <h2>Decision History</h2>
      <table className="table">
        <thead>
          <tr>
            <th>TX</th>
            <th>Old</th>
            <th>New</th>
            <th>Confidence</th>
            <th>Risk</th>
            <th>Verdict</th>
          </tr>
        </thead>
        <tbody>
          {history?.length ? (
            history.map((item, idx) => (
              <tr key={idx}>
                <td>{item.tx}</td>
                <td>{modeName(item.old_mode)}</td>
                <td>{modeName(item.new_mode)}</td>
                <td>{item.confidence}</td>
                <td>{item.risk_score}</td>
                <td>{item.verdict}</td>
              </tr>
            ))
          ) : (
            <tr>
              <td colSpan={6}>No history yet.</td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
