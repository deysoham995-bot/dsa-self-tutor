import { Message } from '@/lib/types';

export default function ChatMessage({ message }: { message: Message }) {
  const isUser = message.role === 'user';
  
  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'}`}>
      <div className={`flex gap-4 max-w-2xl ${isUser ? 'flex-row-reverse' : ''}`}>
        <div className={`w-10 h-10 rounded-full flex items-center justify-center text-lg flex-shrink-0 ${
          isUser
            ? 'bg-gradient-to-br from-blue-600 to-blue-700'
            : 'bg-gradient-to-br from-orange-500 to-yellow-600'
        }`}>
          {isUser ? '👤' : '🤖'}
        </div>
        <div className={`px-6 py-4 rounded-2xl ${
          isUser
            ? 'bg-blue-600 text-white'
            : 'bg-slate-800 text-gray-100 border border-slate-700'
        }`}>
          <p className="text-base leading-relaxed whitespace-pre-wrap">{message.content}</p>
        </div>
      </div>
    </div>
  );
}
