'use client';

import { useState } from 'react';

interface InputAreaProps {
  onSendMessage: (message: string) => void;
  loading: boolean;
  disabled?: boolean;
}

export default function InputArea({ onSendMessage, loading, disabled = false }: InputAreaProps) {
  const [input, setInput] = useState('');

  const handleSend = () => {
    if (input.trim() && !disabled) {
      onSendMessage(input);
      setInput('');
    }
  };

  return (
    <div className="space-y-3">
      <textarea
        value={input}
        onChange={(e) => setInput(e.target.value)}
        onKeyPress={(e) => {
          if (e.key === 'Enter' && !e.shiftKey && !disabled) {
            e.preventDefault();
            handleSend();
          }
        }}
        placeholder={disabled ? "Please enter a problem first..." : "Ask me anything about the algorithm, approach, or debugging... (Shift+Enter for new line)"}
        className="w-full p-4 bg-slate-800 border-2 border-slate-700 rounded-lg text-white text-base placeholder-gray-500 focus:outline-none focus:border-orange-500 focus:ring-2 focus:ring-orange-500/30 resize-none max-h-32 transition-all"
        disabled={loading || disabled}
        rows={3}
      />
      <button
        onClick={handleSend}
        disabled={loading || !input.trim() || disabled}
        className="w-full bg-gradient-to-r from-orange-600 to-yellow-600 hover:from-orange-700 hover:to-yellow-700 disabled:from-slate-600 disabled:to-slate-600 text-white py-3 rounded-lg font-bold text-base transition-all transform hover:scale-105 active:scale-95 disabled:cursor-not-allowed flex items-center justify-center gap-2"
      >
        {loading ? (
          <>
            <span className="animate-spin">⏳</span> Thinking...
          </>
        ) : (
          <>
            <span>Send</span>
            <span>→</span>
          </>
        )}
      </button>
      <p className="text-xs text-gray-500 text-center">💡 Tip: Try asking "What algorithm should I use?" or "How do I solve this step by step?"</p>
    </div>
  );
}
