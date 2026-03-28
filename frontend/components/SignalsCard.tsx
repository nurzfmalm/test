type Props = {
  signals: any;
};

export default function SignalsCard({ signals }: Props) {
  return (
    <div className="card" style={{ gridColumn: 'span 6' }}>
      <h2>Signals</h2>
      <p>Volatility: <b>{signals?.volatility ?? '-'}</b></p>
      <p>Drawdown: <b>{signals?.drawdown ?? '-'}</b></p>
      <p>Liquidity stress: <b>{signals?.liquidity_stress ?? '-'}</b></p>
      <p>Trend fragility: <b>{signals?.trend_fragility ?? '-'}</b></p>
    </div>
  );
}
