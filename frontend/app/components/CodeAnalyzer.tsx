'use client';

import { useState } from 'react';
import { tutorAPI } from '@/lib/api';
import { CodeAnalysisResponse } from '@/lib/types';

interface CodeAnalyzerProps {
  code: string;
  onCodeChange: (code: string) => void;
  problem?: string;
}

export default function CodeAnalyzer({ code, onCodeChange, problem }: CodeAnalyzerProps) {
  const [analysis, setAnalysis] = useState<CodeAnalysisResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleAnalyze = async () => {
    if (!code.trim()) {
      setError('Please enter code');
      return;
    }

    setLoading(true);
    setError('');

    try {
      const response = await tutorAPI.analyzeCode({ code, problem });
      setAnalysis(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <textarea
        value={code}
        onChange={(e) => onCodeChange(e.target.value)}
        placeholder="Paste your code here..."
        className="w-full h-24 p-2 bg-slate-800 border border-slate-600 text-white text-xs font-mono placeholder-gray-600 focus:outline-none focus:border-blue-500 rounded mb-2 resize-none"
      />

      <button
        onClick={handleAnalyze}
        disabled={loading}
        className="w-full bg-blue-600 hover:bg-blue-700 disabled:bg-slate-600 text-white py-2 px-4 rounded mb-3 text-sm font-bold transition"
      >
        {loading ? '⏳' : '🔍'} Analyze
      </button>

      {error && <div className="bg-red-900/30 border border-red-700 rounded p-2 text-red-300 text-xs mb-2">{error}</div>}

      {analysis && (
        <div className="space-y-2 text-xs">
          <div className="bg-blue-900/40 border border-blue-700/60 rounded p-2">
            <p className="font-bold text-blue-200">⏱️ {analysis.complexity}</p>
          </div>

          {analysis.issues.length > 0 && (
            <div className="bg-yellow-900/40 border border-yellow-700/60 rounded p-2">
              <p className="font-bold text-yellow-200 mb-1">⚠️ Issues:</p>
              {analysis.issues.map((issue, idx) => (
                <p key={idx} className="text-yellow-100 text-xs">• {issue}</p>
              ))}
            </div>
          )}

          {analysis.suggestions.length > 0 && (
            <div className="bg-green-900/40 border border-green-700/60 rounded p-2">
              <p className="font-bold text-green-200 mb-1">✅ Suggestions:</p>
              {analysis.suggestions.map((sugg, idx) => (
                <p key={idx} className="text-green-100 text-xs">• {sugg}</p>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
