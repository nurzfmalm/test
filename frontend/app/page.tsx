'use client';

import { useEffect, useState } from 'react';
import StatusCard from '../components/StatusCard';
import SignalsCard from '../components/SignalsCard';
import DecisionCard from '../components/DecisionCard';
import HistoryCard from '../components/HistoryCard';
import ScenarioButtons from '../components/ScenarioButtons';

const API = 'http://localhost:8000';

export default function Home() {
  const [mounted, setMounted] = useState(false);
  const [vault, setVault] = useState<any>(null);
  const [policy, setPolicy] = useState<any>(null);
  const [history, setHistory] = useState<any[]>([]);
  const [signals, setSignals] = useState<any>(null);
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setMounted(true);
  }, []);

  const refreshState = async () => {
    const res = await fetch(`${API}/state`);
    const data = await res.json();
    setVault(data.vault);
    setPolicy(data.policy);
    setHistory(data.history);
  };

  useEffect(() => {
    if (mounted) {
      refreshState();
    }
  }, [mounted]);

  const runScenario = async (name: string, execute: boolean) => {
    setLoading(true);
    try {
      const scenarioRes = await fetch(`${API}/scenario/${name}`);
      const scenario = await scenarioRes.json();
      setSignals(scenario.signals);

      const endpoint = execute ? 'execute' : 'evaluate';
      const res = await fetch(`${API}/${endpoint}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ signals: scenario.signals }),
      });

      const data = await res.json();
      setResult(data);
      await refreshState();
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const setPause = async (value: boolean) => {
    setLoading(true);
    try {
      await fetch(`${API}/pause/${value}`, { method: 'POST' });
      await refreshState();
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (!mounted) {
    return (
      <main className="container">
        <h1>Aegis Protocol</h1>
        <p className="small">Loading...</p>
      </main>
    );
  }

  return (
    <main className="container">
      <h1>Aegis Protocol</h1>
      <p className="small">
        AI-driven treasury defense layer, hackathon MVP, mock backend mode for cheap testing.
      </p>

      <div className="grid">
        <ScenarioButtons onRun={runScenario} onPause={setPause} loading={loading} />
        <StatusCard vault={vault} policy={policy} />
        <SignalsCard signals={signals} />
        <DecisionCard result={result} />
        <HistoryCard history={history} />
      </div>
    </main>
  );
}