type Props = {
  result: any;
};

export default function DecisionCard({ result }: Props) {
  if (!result) {
    return (
      <div className="card" style={{ gridColumn: 'span 12' }}>
        <h2>Decision</h2>
        <p className="small">Run a scenario to see AI decision and policy verdict.</p>
      </div>
    );
  }

  const verdict = result?.policy?.verdict;
  const badgeClass =
    verdict === 'ALLOW' ? 'allow' : verdict === 'BLOCK' ? 'block' : 'suggest';

  const reasons = Array.isArray(result?.policy?.reasons) ? result.policy.reasons : [];

  return (
    <div className="card" style={{ gridColumn: 'span 12' }}>
      <h2>Decision</h2>
      <p>Risk score: <b>{result.decision?.risk_score ?? '-'}</b></p>
      <p>Proposed mode: <b>{result.decision?.proposed_mode_name ?? '-'}</b></p>
      <p>Confidence: <b>{result.decision?.confidence ?? '-'}</b></p>
      <p>
        Verdict: <span className={`badge ${badgeClass}`}>{verdict ?? '-'}</span>
      </p>
      <p>Explanation: {result.decision?.explanation ?? '-'}</p>

      <p>Reasons:</p>
      {reasons.length ? (
        <ul>
          {reasons.map((r: string, idx: number) => (
            <li key={idx}>{r}</li>
          ))}
        </ul>
      ) : (
        <p className="small">No reasons.</p>
      )}

      <p>Note: <b>{result.note ?? 'No execution yet.'}</b></p>
      <p>Record tx: <span className="code">{result.tx_record_decision ?? '-'}</span></p>
      <p>Switch tx: <span className="code">{result.tx_switch_mode ?? '-'}</span></p>
    </div>
  );
}