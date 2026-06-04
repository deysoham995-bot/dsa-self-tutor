'use client';

import { useState } from 'react';
import { tutorAPI } from '@/lib/api';
import { HintResponse } from '@/lib/types';

interface HintPanelProps {
  problem: string;
  hintLevel: number;
}

export default function HintPanel({ problem, hintLevel }: HintPanelProps) {
  const [hint, setHint] = useState<HintResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleGetHint = async () => {
    if (!problem.trim()) {
      setError('Please enter a problem first');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await tutorAPI.getHints({ problem, hint_level: hintLevel });
      setHint(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to get hint');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <button
        onClick={handleGetHint}
        disabled={loading}
        className="w-full bg-purple-600 hover:bg-purple-700 disabled:bg-slate-600 text-white py-2 px-4 rounded mb-3 text-sm font-bold transition"
      >
        {loading ? '⏳' : '💡'} Get Level {hintLevel}
      </button>

      {error && <div className="bg-red-900/30 border border-red-700 rounded p-2 text-red-300 text-xs mb-2">{error}</div>}

      {hint && (
        <div className="space-y-3">
          <div className="bg-purple-900/40 border border-purple-700/60 rounded p-3">
            <p className="text-xs text-purple-100 whitespace-pre-wrap">{hint.hint}</p>
          </div>
          {hint.next_steps.length > 0 && (
            <div>
              <p className="text-xs font-bold text-gray-300 mb-2">Next Steps:</p>
              <ul className="space-y-1">
                {hint.next_steps.map((step, idx) => (
                  <li key={idx} className="text-xs text-gray-400">
                    → {step}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
