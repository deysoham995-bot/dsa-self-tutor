export interface Message {
  role: 'user' | 'assistant' | 'system';
  content: string;
}

export interface ChatRequest {
  problem: string;
  student_message: string;
  history: Message[];
  hint_level: number;
}

export interface ChatResponse {
  response: string;
  hint_level: number;
}

export interface HintRequest {
  problem: string;
  current_code?: string;
  hint_level: number;
}

export interface HintResponse {
  hint: string;
  level: number;
  next_steps: string[];
}

export interface CodeAnalysisRequest {
  code: string;
  problem?: string;
}

export interface CodeAnalysisResponse {
  complexity: string;
  issues: string[];
  suggestions: string[];
}

export interface EvaluationRequest {
  code: string;
  problem?: string;
}

export interface EvaluationResponse {
  feedback: string[];
  quality_score: number;
  suggestions: string[];
}

export interface Conversation {
  id: string;
  problem: string;
  messages: Message[];
  createdAt: Date;
}
