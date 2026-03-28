type Props = {
  onRun: (name: string, execute: boolean) => void;
  onPause: (value: boolean) => void;
  loading: boolean;
};

export default function ScenarioButtons({ onRun, onPause, loading }: Props) {
  return (
    <div className="card" style={{ gridColumn: 'span 12' }}>
      <h2>Scenarios</h2>
      <div className="button-row">
        <button onClick={() => onRun('calm', false)} disabled={loading}>Evaluate Calm</button>
        <button onClick={() => onRun('calm', true)} disabled={loading}>Execute Calm</button>
        <button onClick={() => onRun('stress', false)} disabled={loading}>Evaluate Stress</button>
        <button onClick={() => onRun('stress', true)} disabled={loading}>Execute Stress</button>
        <button onClick={() => onRun('blocked', true)} disabled={loading}>Execute Blocked</button>
        <button className="secondary" onClick={() => onPause(true)} disabled={loading}>Pause Vault</button>
        <button className="danger" onClick={() => onPause(false)} disabled={loading}>Unpause Vault</button>
      </div>
    </div>
  );
}
