import { AlertCircle, BarChart3, CheckCircle2, RefreshCw } from 'lucide-react';
import type { AccuracyResponse } from '../types';

interface AccuracySectionProps {
  data: AccuracyResponse | null;
  loading: boolean;
  error: string | null;
  onRetry: () => void;
}

const SHORT_LABELS: Record<string, string> = {
  'Bubble Sort': 'Bubble',
  'Selection Sort': 'Selection',
  'Insertion Sort': 'Insertion',
  'Merge Sort': 'Merge',
  'Quick Sort': 'Quick',
  'Linear Search': 'Linear',
  'Binary Search': 'Binary',
  BFS: 'BFS',
  DFS: 'DFS',
};

export function AccuracySection({ data, loading, error, onRetry }: AccuracySectionProps) {
  if (loading) {
    return (
      <div className="rounded-xl border border-slate-200 bg-white p-8 text-center shadow-sm">
        <RefreshCw className="mx-auto mb-3 h-6 w-6 animate-spin text-indigo-600" />
        <p className="text-sm text-slate-600">Loading evaluation metrics from backend...</p>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="rounded-xl border border-rose-200 bg-rose-50 p-6 shadow-sm">
        <div className="flex items-start gap-3">
          <AlertCircle className="mt-0.5 h-5 w-5 shrink-0 text-rose-600" />
          <div className="flex-1">
            <h3 className="text-sm font-semibold text-rose-900">Could not load model metrics</h3>
            <p className="mt-1 text-sm text-rose-700">
              {error ?? 'No metrics returned from /accuracy.'}
            </p>
            <button
              type="button"
              onClick={onRetry}
              className="mt-3 inline-flex items-center gap-1.5 rounded-lg bg-rose-600 px-3 py-1.5 text-xs font-medium text-white hover:bg-rose-700"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              Retry
            </button>
          </div>
        </div>
      </div>
    );
  }

  const maxCell = Math.max(1, ...data.confusion_matrix.flat());

  return (
    <section className="space-y-6">
      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex flex-wrap items-center justify-between gap-4 border-b border-slate-100 pb-4">
          <div className="flex items-center gap-2.5">
            <BarChart3 className="h-5 w-5 text-indigo-600" />
            <div>
              <h2 className="text-lg font-semibold text-slate-900">Model Accuracy & Evaluation</h2>
              <p className="text-xs text-slate-500">
                80/20 stratified train-test split ({data.train_size} train / {data.test_size} test across{' '}
                {data.dataset_size} samples)
              </p>
            </div>
          </div>
          <span className="inline-flex items-center gap-1.5 rounded-full bg-emerald-50 px-3 py-1 text-xs font-semibold text-emerald-700 ring-1 ring-emerald-200">
            <CheckCircle2 className="h-3.5 w-3.5" />
            Active Model: {data.best_model}
          </span>
        </div>

        <div className="mt-5 grid grid-cols-2 gap-3 sm:grid-cols-4">
          <div className="rounded-lg bg-slate-50 p-3.5 ring-1 ring-slate-200/70">
            <p className="text-xs font-medium text-slate-500">Test Accuracy</p>
            <p className="mt-1 text-2xl font-bold text-slate-900">
              {(data.accuracy * 100).toFixed(1)}%
            </p>
          </div>
          <div className="rounded-lg bg-slate-50 p-3.5 ring-1 ring-slate-200/70">
            <p className="text-xs font-medium text-slate-500">Weighted Precision</p>
            <p className="mt-1 text-2xl font-bold text-slate-900">
              {(data.precision * 100).toFixed(1)}%
            </p>
          </div>
          <div className="rounded-lg bg-slate-50 p-3.5 ring-1 ring-slate-200/70">
            <p className="text-xs font-medium text-slate-500">Weighted Recall</p>
            <p className="mt-1 text-2xl font-bold text-slate-900">
              {(data.recall * 100).toFixed(1)}%
            </p>
          </div>
          <div className="rounded-lg bg-slate-50 p-3.5 ring-1 ring-slate-200/70">
            <p className="text-xs font-medium text-slate-500">Weighted F1</p>
            <p className="mt-1 text-2xl font-bold text-slate-900">
              {(data.f1 * 100).toFixed(1)}%
            </p>
          </div>
        </div>

        {data.models && (
          <div className="mt-6">
            <h3 className="mb-2.5 text-sm font-semibold text-slate-800">Classifier Comparison</h3>
            <div className="overflow-x-auto rounded-lg border border-slate-200">
              <table className="min-w-full divide-y divide-slate-200 text-left text-sm">
                <thead className="bg-slate-50 text-xs font-semibold uppercase tracking-wide text-slate-500">
                  <tr>
                    <th className="px-4 py-2.5">Model</th>
                    <th className="px-4 py-2.5">Accuracy</th>
                    <th className="px-4 py-2.5">Precision</th>
                    <th className="px-4 py-2.5">Recall</th>
                    <th className="px-4 py-2.5">F1-Score</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100 bg-white">
                  {Object.entries(data.models).map(([name, m]) => {
                    const isBest = name === data.best_model;
                    return (
                      <tr key={name} className={isBest ? 'bg-indigo-50/60 font-medium' : ''}>
                        <td className="px-4 py-2.5 text-slate-900">
                          {name}
                          {isBest && (
                            <span className="ml-2 rounded bg-indigo-100 px-1.5 py-0.5 text-[11px] font-semibold text-indigo-700">
                              Selected
                            </span>
                          )}
                        </td>
                        <td className="px-4 py-2.5 text-slate-700">{(m.accuracy * 100).toFixed(1)}%</td>
                        <td className="px-4 py-2.5 text-slate-700">{(m.precision * 100).toFixed(1)}%</td>
                        <td className="px-4 py-2.5 text-slate-700">{(m.recall * 100).toFixed(1)}%</td>
                        <td className="px-4 py-2.5 text-slate-700">{(m.f1 * 100).toFixed(1)}%</td>
                      </tr>
                    );
                  })}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>

      <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="mb-4">
          <h3 className="text-base font-semibold text-slate-900">
            Confusion Matrix ({data.best_model})
          </h3>
          <p className="text-xs text-slate-500">
            Rows = Actual algorithm, Columns = Predicted algorithm (test set)
          </p>
        </div>

        <div className="overflow-x-auto">
          <table className="w-full border-collapse text-center text-xs">
            <thead>
              <tr>
                <th className="border border-slate-200 bg-slate-50 px-2 py-2 text-left font-semibold text-slate-600">
                  Actual \ Pred
                </th>
                {data.labels.map((label) => (
                  <th
                    key={label}
                    className="border border-slate-200 bg-slate-50 px-2 py-2 font-semibold text-slate-700"
                    title={label}
                  >
                    {SHORT_LABELS[label] ?? label}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {data.confusion_matrix.map((row, rIdx) => (
                <tr key={data.labels[rIdx]}>
                  <th
                    className="border border-slate-200 bg-slate-50 px-2 py-2 text-left font-semibold text-slate-700"
                    title={data.labels[rIdx]}
                  >
                    {SHORT_LABELS[data.labels[rIdx]] ?? data.labels[rIdx]}
                  </th>
                  {row.map((val, cIdx) => {
                    const isDiag = rIdx === cIdx;
                    const intensity = val / maxCell;
                    let cellClass = 'bg-white text-slate-400';
                    if (val > 0 && isDiag) {
                      cellClass =
                        intensity > 0.6
                          ? 'bg-emerald-600 text-white font-semibold'
                          : 'bg-emerald-100 text-emerald-900 font-semibold';
                    } else if (val > 0 && !isDiag) {
                      cellClass = 'bg-rose-100 text-rose-800 font-semibold';
                    }
                    return (
                      <td
                        key={`${rIdx}-${cIdx}`}
                        className={`border border-slate-200 px-2 py-2 tabular-nums ${cellClass}`}
                      >
                        {val}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
