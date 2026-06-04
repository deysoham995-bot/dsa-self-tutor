import axios from 'axios';
import {
  ChatRequest,
  ChatResponse,
  HintRequest,
  HintResponse,
  CodeAnalysisRequest,
  CodeAnalysisResponse,
  EvaluationRequest,
  EvaluationResponse,
} from './types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 30000, // 30 second timeout
});

// Add response interceptor for better error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    console.error('API Error:', {
      message: error.message,
      status: error.response?.status,
      data: error.response?.data,
      url: error.config?.url,
    });
    return Promise.reject(error);
  }
);

export const tutorAPI = {
  async chat(request: ChatRequest): Promise<ChatResponse> {
    try {
      const response = await apiClient.post<ChatResponse>('/tutor/chat', request);
      return response.data;
    } catch (error) {
      if (axios.isAxiosError(error)) {
        if (error.code === 'ECONNABORTED') {
          throw new Error('Request timeout. Backend might be busy or not responding. Try again in a moment.');
        }
        if (!error.response) {
          throw new Error(`Cannot connect to server at ${API_BASE_URL}. Make sure backend is running on http://localhost:8000`);
        }
        throw new Error(error.response.data?.detail || error.message || 'Failed to get response from tutor');
      }
      throw error;
    }
  },

  async getHints(request: HintRequest): Promise<HintResponse> {
    const response = await apiClient.post<HintResponse>('/tutor/hints', request);
    return response.data;
  },

  async analyzeCode(request: CodeAnalysisRequest): Promise<CodeAnalysisResponse> {
    const response = await apiClient.post<CodeAnalysisResponse>('/tutor/analyze', request);
    return response.data;
  },

  async evaluateCode(request: EvaluationRequest): Promise<EvaluationResponse> {
    const response = await apiClient.post<EvaluationResponse>('/tutor/evaluate', request);
    return response.data;
  },
};

export default apiClient;
