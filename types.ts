export type Language = 'python' | 'cpp';

export interface TopPrediction {
  algorithm: string;
  confidence: number;
}

export interface TimeComplexity {
  best: string;
  average: string;
  worst: string;
}

export interface PredictResponse {
  algorithm: string;
  confidence: number;
  top3: TopPrediction[];
  time_complexity: TimeComplexity;
  space_complexity: string;
  explanation: string;
}

export interface ModelScores {
  accuracy: number;
  precision: number;
  recall: number;
  f1: number;
  confusion_matrix: number[][];
}

export interface AccuracyResponse {
  best_model: string;
  accuracy: number;
  precision: number;
  recall: number;
  f1: number;
  labels: string[];
  confusion_matrix: number[][];
  dataset_size: number;
  train_size: number;
  test_size: number;
  models: Record<string, ModelScores>;
}
