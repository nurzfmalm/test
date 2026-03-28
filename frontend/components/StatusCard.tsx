type Props = {
  vault: any;
  policy: any;
};

const modeName = (m: number) => (m === 0 ? 'Growth' : m === 1 ? 'Neutral' : 'Defensive');

export default function StatusCard({ vault, policy }: Props) {
  return (
    <div className="card" style={{ gridColumn: 'span 6' }}>
      <h2>Vault Status</h2>
      <p>Current mode: <b>{modeName(vault?.current_mode ?? 1)}</b></p>
      <p>Paused: <b>{String(vault?.paused)}</b></p>
      <p>Target allocation: <b>SOL {vault?.target_sol_pct ?? 50}% / USDC {vault?.target_usdc_pct ?? 50}%</b></p>
      <p>Pending rebalance: <b>{String(vault?.pending_rebalance)}</b></p>
      <hr style={{ borderColor: '#22304f' }} />
      <h3>Policy</h3>
      <p>Min confidence: <b>{policy?.min_confidence ?? 70}</b></p>
      <p>Cooldown secs: <b>{policy?.cooldown_secs ?? 60}</b></p>
    </div>
  );
}
