'use client';

import { useState, useRef, useEffect } from 'react';
import { tutorAPI } from '@/lib/api';
import { Message } from '@/lib/types';
import ChatMessage from './components/ChatMessage';
import InputArea from './components/InputArea';

export default function Home() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [problem, setProblem] = useState('');
  const [hintLevel, setHintLevel] = useState(2);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const [showProblem, setShowProblem] = useState(true);
  const [problemProcessed, setProblemProcessed] = useState(false);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, loading]);

  // Auto-help when problem is entered
  useEffect(() => {
    if (problem.trim() && !problemProcessed && messages.length === 0) {
      setProblemProcessed(true);
      // Auto-send initial help request
      setTimeout(() => {
        handleSendMessage('Please help me understand this problem and guide me step by step.');
      }, 500);
    }
  }, [problem, problemProcessed, messages.length]);

  const handleSendMessage = async (message: string) => {
    if (!problem.trim() || !message.trim()) {
      setError('Please enter both problem and message');
      setTimeout(() => setError(''), 5000);
      return;
    }

    setError('');
    setLoading(true);

    try {
      const newMessage: Message = { role: 'user', content: message };
      setMessages([...messages, newMessage]);

      const response = await tutorAPI.chat({
        problem,
        student_message: message,
        history: messages,
        hint_level: hintLevel,
      });

      setMessages((prev) => [
        ...prev,
        { role: 'assistant', content: response.response },
      ]);
    } catch (err) {
      const errorMsg = err instanceof Error ? err.message : 'Error communicating with tutor';
      setError(errorMsg);
      setMessages((prev) => prev.slice(0, -1));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="h-screen flex flex-col bg-gradient-to-b from-slate-950 via-slate-900 to-slate-950">
      {/* Header */}
      <header className="bg-slate-900/60 backdrop-blur-md border-b border-slate-800 px-6 py-4 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="text-4xl">🎓</div>
            <div>
              <h1 className="text-2xl font-bold bg-gradient-to-r from-orange-400 via-yellow-400 to-orange-400 bg-clip-text text-transparent">
                DSA Self Tutor
              </h1>
              <p className="text-xs text-gray-400">AI-Powered Personal Learning Assistant</p>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <span className="w-3 h-3 rounded-full bg-green-500 animate-pulse"></span>
            <span className="text-sm text-gray-300">Ready to Help</span>
          </div>
        </div>
      </header>

      <div className="flex-1 flex overflow-hidden">
        {/* Left Sidebar - Problem Statement */}
        <div className={`${showProblem ? 'w-96' : 'w-0'} bg-slate-900/40 border-r border-slate-800 flex flex-col overflow-hidden transition-all duration-300`}>
          <div className="px-6 py-4 border-b border-slate-800 flex items-center justify-between bg-slate-900/60 backdrop-blur-sm">
            <h2 className="text-lg font-bold text-white">📋 Problem</h2>
            <button
              onClick={() => setShowProblem(!showProblem)}
              className="text-gray-400 hover:text-white transition-colors text-xl"
            >
              ✕
            </button>
          </div>

          {showProblem && (
            <div className="flex-1 flex flex-col p-6 space-y-4 overflow-hidden">
              <textarea
                value={problem}
                onChange={(e) => {
                  setProblem(e.target.value);
                  // Clear messages and reset processed flag when new problem is entered
                  if (e.target.value !== problem) {
                    setMessages([]);
                    setProblemProcessed(false);
                  }
                }}
                placeholder="Paste your DSA problem here...&#10;&#10;Example: Given an array of integers, find the two numbers that add up to the target."
                className="flex-1 w-full p-4 bg-slate-800/50 border border-slate-700 text-white text-base placeholder-gray-500 focus:outline-none focus:border-orange-500 focus:ring-2 focus:ring-orange-500/30 rounded-lg transition resize-none"
              />
              <div className="space-y-2">
                <div className="text-sm text-gray-400 flex items-center justify-between">
                  <span>{problem.length} characters</span>
                  {problem.trim() && <span className="text-green-400">✓ Ready</span>}
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Main Chat Area - Center */}
        <div className="flex-1 flex flex-col overflow-hidden">
          {/* Top Bar with Hint Level */}
          <div className="bg-slate-900/40 border-b border-slate-800 px-6 py-4 backdrop-blur-sm">
            <div className="max-w-3xl mx-auto flex items-center justify-between">
              <div className="flex items-center gap-4">
                <span className="text-sm text-gray-400">Hint Level:</span>
                <div className="flex gap-2">
                  {[1, 2, 3].map((level) => (
                    <button
                      key={level}
                      onClick={() => setHintLevel(level)}
                      className={`px-3 py-1 rounded-lg font-semibold text-sm transition-all ${hintLevel === level
                          ? 'bg-gradient-to-r from-orange-500 to-yellow-500 text-white shadow-lg'
                          : 'bg-slate-800 text-gray-300 hover:bg-slate-700'
                        }`}
                    >
                      {level}
                    </button>
                  ))}
                </div>
              </div>
              <div className="text-xs text-gray-500">
                {hintLevel === 1 && '🤔 Conceptual'}
                {hintLevel === 2 && '💡 Algorithm'}
                {hintLevel === 3 && '📝 Pseudocode'}
              </div>
            </div>
          </div>

          {/* Chat Messages Area */}
          <div className="flex-1 overflow-y-auto">
            <div className="max-w-3xl mx-auto w-full p-8 space-y-6">
              {messages.length === 0 ? (
                <div className="h-full flex flex-col items-center justify-center text-center py-20">
                  <div className="text-7xl mb-6">💬</div>
                  <h2 className="text-3xl font-bold text-white mb-3">Ready to Learn!</h2>
                  <p className="text-lg text-gray-400 max-w-md mb-8">
                    Paste a problem on the left and I'll automatically help you understand it. Choose your help level above and continue asking questions to deepen your learning.
                  </p>
                  <div className="grid grid-cols-3 gap-4">
                    <div className="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                      <div className="text-2xl mb-2">🎯</div>
                      <div className="text-sm font-semibold text-white">3 Help Levels</div>
                      <div className="text-xs text-gray-500">Conceptual → Algorithm → Pseudocode</div>
                    </div>
                    <div className="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                      <div className="text-2xl mb-2">🧠</div>
                      <div className="text-sm font-semibold text-white">Algorithm Focus</div>
                      <div className="text-xs text-gray-500">Learn how, not just what</div>
                    </div>
                    <div className="p-4 bg-slate-800/50 rounded-lg border border-slate-700">
                      <div className="text-2xl mb-2">📊</div>
                      <div className="text-sm font-semibold text-white">Analysis Tools</div>
                      <div className="text-xs text-gray-500">Analyze your code</div>
                    </div>
                  </div>
                </div>
              ) : (
                <>
                  {messages.map((msg, idx) => (
                    <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                      <div className={`flex gap-3 max-w-2xl items-start ${msg.role === 'user' ? 'flex-row-reverse' : ''}`}>
                        <div className={`w-10 h-10 rounded-full flex items-center justify-center text-lg flex-shrink-0 ${msg.role === 'user'
                            ? 'bg-gradient-to-br from-blue-600 to-blue-700'
                            : 'bg-gradient-to-br from-orange-500 to-yellow-600'
                          }`}>
                          {msg.role === 'user' ? '👤' : '🤖'}
                        </div>
                        <div className={`px-5 py-4 rounded-2xl ${msg.role === 'user'
                            ? 'bg-blue-600 text-white'
                            : 'bg-slate-800 text-gray-100'
                          }`}>
                          <p className="text-base leading-relaxed whitespace-pre-wrap">{msg.content}</p>
                        </div>
                      </div>
                    </div>
                  ))}

                  {loading && (
                    <div className="flex justify-start">
                      <div className="flex gap-3 max-w-2xl items-start">
                        <div className="w-10 h-10 rounded-full flex items-center justify-center text-lg flex-shrink-0 bg-gradient-to-br from-orange-500 to-yellow-600">
                          🤖
                        </div>
                        <div className="px-5 py-4 rounded-2xl bg-slate-800">
                          <div className="flex gap-2">
                            <div className="w-3 h-3 rounded-full bg-orange-400 animate-bounce"></div>
                            <div className="w-3 h-3 rounded-full bg-orange-400 animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                            <div className="w-3 h-3 rounded-full bg-orange-400 animate-bounce" style={{ animationDelay: '0.4s' }}></div>
                          </div>
                        </div>
                      </div>
                    </div>
                  )}
                  <div ref={messagesEndRef} />
                </>
              )}
            </div>
          </div>

          {/* Error Message */}
          {error && (
            <div className="max-w-3xl mx-auto w-full px-8 mb-4">
              <div className="px-4 py-3 bg-red-900/30 border border-red-700/50 rounded-lg text-red-300 text-sm flex items-start gap-3">
                <span className="text-lg flex-shrink-0">⚠️</span>
                <span>{error}</span>
              </div>
            </div>
          )}

          {/* Input Area */}
          <div className="bg-slate-900/40 border-t border-slate-800 backdrop-blur-sm">
            <div className="max-w-3xl mx-auto w-full p-6">
              <InputArea onSendMessage={handleSendMessage} loading={loading} disabled={!problem.trim()} />
            </div>
          </div>
        </div>

        {/* Right Sidebar Toggle */}
        {!showProblem && (
          <button
            onClick={() => setShowProblem(true)}
            className="w-12 bg-slate-900 border-l border-slate-800 flex items-center justify-center hover:bg-slate-800 transition-colors text-xl text-gray-400 hover:text-white"
            title="Show problem"
          >
            📋
          </button>
        )}
      </div>
    </div>
  );
}
