import axios from 'axios';

const api = axios.create({
    baseURL: 'http://localhost:8000/api',
    headers: {
        'Content-Type': 'application/json',
    },
});

export interface AnalysisResponse {
    match_score: number;
    ad8_evidence: Array<{ Hook: string; Quote: string; Citation: string }>;
    scout_report: {
        topic?: string;
        overall_sentiment?: number;
        articles?: Array<{ title: string; url: string; sentiment: { polarity: number } }>;
    };
    features: Record<string, any>;
}

export const analyzeProject = async (topic: string, text?: string) => {
    const response = await api.post<AnalysisResponse>('/analyze', {
        project_topic: topic,
        input_text: text,
    });
    return response.data;
};

export default api;
