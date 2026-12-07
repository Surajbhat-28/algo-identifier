import { useCallback, useEffect, useState } from 'react';
import {
  AlertCircle,
  BarChart3,
  Clock,
  Code2,
  Cpu,
  HardDrive,
  Loader2,
  Sparkles,
  Trash2,
} from 'lucide-react';
import { AccuracySection } from './components/AccuracySection';
import { CODE_EXAMPLES } from './examples';
import type { AccuracyResponse, Language, PredictResponse } from './types';

const API_URL = (import.meta.env.VITE_API_URL as string | undefined)?.replace(/\/+$/, '') || 'http://localhost:8000';

type ActiveTab = 'identifier' | 'accuracy';

export function App() {
  const [activeTab, setActiveTab] = useState<ActiveTab>('identifier');
  const [code, setCode] = useState<string>(CODE_EXAMPLES[0].code);
  const [language, setLanguage] = useState<Language>(CODE_EXAMPLES[0].language);

  const [result, setResult] = useState<PredictResponse | null>(null);
  const [predictLoading, setPredictLoading] = useState<boolean>(false);
  const [predictError, setPredictError] = useState<string | null>(null);

  const [accuracyData, setAccuracyData] = useState<AccuracyResponse | null>(null);
  const [accuracyLoading, setAccuracyLoading] = useState<boolean>(true);
  const [accuracyError, setAccuracyError] = useState<string | null>(null);

  const fetchAccuracy = useCallback(async () => {
    try {
      const res = await fetch(`${API_URL}/accuracy`);
      if (!res.ok) {
        throw new Error(`Backend returned ${res.status}`);
      }
      const json: AccuracyResponse = await res.json();
      setAccuracyData(json);
      setAccuracyError(null);
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Unable to reach API';
      setAccuracyError(`Failed to fetch /accuracy from ${API_URL} (${msg}).`);
    } finally {
      setAccuracyLoading(false);
    }
  }, []);

  const handleRetryAccuracy = useCallback(() => {
    setAccuracyLoading(true);
    setAccuracyError(null);
    void fetchAccuracy();
  }, [fetchAccuracy]);

  useEffect(() => {
    let cancelled = false;
    fetch(`${API_URL}/accuracy`)
      .then(async (res) => {
        if (!res.ok) {
          throw new Error(`Backend returned ${res.status}`);
        }
        return (await res.json()) as AccuracyResponse;
      })
      .then((json) => {
        if (!cancelled) {
          setAccuracyData(json);
          setAccuracyError(null);
        }
      })
      .catch((err: unknown) => {
        if (!cancelled) {
          const msg = err instanceof Error ? err.message : 'Unable to reach API';
          setAccuracyError(`Failed to fetch /accuracy from ${API_URL} (${msg}).`);
        }
      })
      .finally(() => {
        if (!cancelled) {
          setAccuracyLoading(false);
        }
      });
    return () => {
      cancelled = true;
    };
  }, []);

  const handleIdentify = async () => {
    if (!code.trim()) {
      setPredictError('Please paste Python or C++ code before clicking Identify.');
      return;
    }

    setPredictLoading(true);
    setPredictError(null);

    try {
      const res = await fetch(`${API_URL}/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code, language }),
      });

      if (!res.ok) {
        let detail = `Server error (${res.status})`;
        try {
          const errJson = (await res.json()) as { detail?: string };
          if (errJson.detail) detail = errJson.detail;
        } catch {
          // ignore non-JSON error body
        }
        throw new Error(detail);
      }

      const data: PredictResponse = await res.json();
      setResult(data);
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Request failed';
      setPredictError(`Could not identify algorithm: ${msg}. Make sure the backend is running at ${API_URL}.`);
    } finally {
      setPredictLoading(false);
    }
  };

  const handleSelectExample = (exampleId: string) => {
    const found = CODE_EXAMPLES.find((ex) => ex.id === exampleId);
    if (!found) return;
    setCode(found.code);
    setLanguage(found.language);
    setPredictError(null);
  };

  const handleClear = () => {
    setCode('');
    setResult(null);
    setPredictError(null);
  };

  const confidencePct = result ? Math.round(result.confidence * 1000) / 10 : 0;

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <header className="border-b border-slate-200 bg-white">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-4 px-4 py-4 sm:px-6">
          <div className="flex items-center gap-3">
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-indigo-600 text-white shadow-sm">
              <Cpu className="h-5 w-5" />
            </div>
            <div>
              <h1 className="text-lg font-bold tracking-tight text-slate-900">Algo Identifier</h1>
              <p className="text-xs text-slate-500">
                ML classifier for Python &amp; C++ algorithms + time/space complexity
              </p>
            </div>
          </div>

          <nav className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => setActiveTab('identifier')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3.5 py-2 text-sm font-medium transition ${
                activeTab === 'identifier'
                  ? 'bg-indigo-600 text-white shadow-sm'
                  : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
              }`}
            >
              <Code2 className="h-4 w-4" />
              Identifier
            </button>
            <button
              type="button"
              onClick={() => setActiveTab('accuracy')}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3.5 py-2 text-sm font-medium transition ${
                activeTab === 'accuracy'
                  ? 'bg-indigo-600 text-white shadow-sm'
                  : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
              }`}
            >
              <BarChart3 className="h-4 w-4" />
              Model Accuracy
              {accuracyData && (
                <span
                  className={`ml-1 rounded-full px-2 py-0.5 text-xs font-semibold ${
                    activeTab === 'accuracy'
                      ? 'bg-indigo-500 text-white'
                      : 'bg-emerald-100 text-emerald-800'
                  }`}
                >
                  {(accuracyData.accuracy * 100).toFixed(1)}%
                </span>
              )}
            </button>
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-6 sm:px-6 sm:py-8">
        {activeTab === 'identifier' ? (
          <div className="grid gap-6 lg:grid-cols-12">
            {/* Left column: Code input & controls */}
            <section className="space-y-4 lg:col-span-7">
              <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
                <div className="mb-3 flex flex-wrap items-center justify-between gap-3">
                  <span className="text-sm font-semibold text-slate-800">Paste Code Snippet</span>

                  <div className="flex items-center gap-2">
                    <label htmlFor="language-select" className="text-xs font-medium text-slate-500">
                      Language:
                    </label>
                    <select
                      id="language-select"
                      value={language}
                      onChange={(e) => setLanguage(e.target.value as Language)}
                      className="rounded-lg border border-slate-300 bg-white px-3 py-1.5 text-sm font-medium text-slate-800 shadow-xs focus:border-indigo-500 focus:ring-2 focus:ring-indigo-500/20 focus:outline-none"
                    >
                      <option value="python">Python</option>
                      <option value="cpp">C++</option>
                    </select>
                  </div>
                </div>

                {/* Quick demo examples */}
                <div className="mb-3">
                  <p className="mb-1.5 text-xs font-medium text-slate-500">Quick Examples:</p>
                  <div className="flex flex-wrap gap-1.5">
                    {CODE_EXAMPLES.map((ex) => (
                      <button
                        key={ex.id}
                        type="button"
                        onClick={() => handleSelectExample(ex.id)}
                        className="rounded-md border border-slate-200 bg-slate-50 px-2.5 py-1 text-xs font-medium text-slate-700 transition hover:border-indigo-300 hover:bg-indigo-50 hover:text-indigo-700"
                      >
                        {ex.label}
                      </button>
                    ))}
                  </div>
                </div>

                <textarea
                  value={code}
                  onChange={(e) => setCode(e.target.value)}
                  rows={15}
                  spellCheck={false}
                  placeholder="Paste a Python or C++ algorithm implementation here (sorting, searching, BFS, or DFS)..."
                  className="w-full resize-y rounded-lg border border-slate-300 bg-slate-950 p-4 font-mono text-sm leading-relaxed text-slate-100 placeholder:text-slate-500 focus:border-indigo-500 focus:ring-2 focus:ring-indigo-500/25 focus:outline-none"
                />

                {predictError && (
                  <div className="mt-3 flex items-start gap-2 rounded-lg border border-rose-200 bg-rose-50 px-3.5 py-2.5 text-sm text-rose-800">
                    <AlertCircle className="mt-0.5 h-4 w-4 shrink-0 text-rose-600" />
                    <span>{predictError}</span>
                  </div>
                )}

                <div className="mt-4 flex flex-wrap items-center justify-between gap-3">
                  <button
                    type="button"
                    onClick={handleClear}
                    className="inline-flex items-center gap-1.5 rounded-lg border border-slate-300 bg-white px-3.5 py-2 text-sm font-medium text-slate-700 transition hover:bg-slate-50"
                  >
                    <Trash2 className="h-4 w-4" />
                    Clear
                  </button>

                  <button
                    type="button"
                    onClick={handleIdentify}
                    disabled={predictLoading}
                    className="inline-flex items-center gap-2 rounded-lg bg-indigo-600 px-5 py-2.5 text-sm font-semibold text-white shadow-sm transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-60"
                  >
                    {predictLoading ? (
                      <>
                        <Loader2 className="h-4 w-4 animate-spin" />
                        Identifying...
                      </>
                    ) : (
                      <>
                        <Sparkles className="h-4 w-4" />
                        Identify Algorithm
                      </>
                    )}
                  </button>
                </div>
              </div>
            </section>

            {/* Right column: Prediction result card */}
            <section className="lg:col-span-5">
              {result ? (
                <div className="space-y-5 rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
                  <div>
                    <p className="text-xs font-semibold uppercase tracking-wider text-indigo-600">
                      Predicted Algorithm
                    </p>
                    <div className="mt-1 flex items-baseline justify-between gap-2">
                      <h2 className="text-2xl font-bold text-slate-900">{result.algorithm}</h2>
                      <span className="text-sm font-semibold text-slate-700 tabular-nums">
                        {confidencePct.toFixed(1)}%
                      </span>
                    </div>

                    {/* Confidence bar */}
                    <div className="mt-2.5 h-2.5 w-full overflow-hidden rounded-full bg-slate-100">
                      <div
                        className="h-full rounded-full bg-indigo-600 transition-all duration-300"
                        style={{ width: `${Math.min(100, Math.max(2, confidencePct))}%` }}
                      />
                    </div>
                  </div>

                  {/* Time & Space Complexity */}
                  <div className="space-y-3 border-t border-slate-100 pt-4">
                    <div className="flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-slate-500">
                      <Clock className="h-3.5 w-3.5 text-indigo-600" />
                      Time Complexity
                    </div>
                    <div className="grid grid-cols-3 gap-2">
                      <div className="rounded-lg bg-slate-50 p-2.5 text-center ring-1 ring-slate-200/70">
                        <p className="text-[11px] font-medium text-slate-500">Best</p>
                        <p className="mt-0.5 font-mono text-sm font-semibold text-slate-900">
                          {result.time_complexity.best}
                        </p>
                      </div>
                      <div className="rounded-lg bg-slate-50 p-2.5 text-center ring-1 ring-slate-200/70">
                        <p className="text-[11px] font-medium text-slate-500">Average</p>
                        <p className="mt-0.5 font-mono text-sm font-semibold text-slate-900">
                          {result.time_complexity.average}
                        </p>
                      </div>
                      <div className="rounded-lg bg-slate-50 p-2.5 text-center ring-1 ring-slate-200/70">
                        <p className="text-[11px] font-medium text-slate-500">Worst</p>
                        <p className="mt-0.5 font-mono text-sm font-semibold text-slate-900">
                          {result.time_complexity.worst}
                        </p>
                      </div>
                    </div>

                    <div className="flex items-center justify-between rounded-lg bg-slate-50 px-3.5 py-2.5 ring-1 ring-slate-200/70">
                      <span className="inline-flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-slate-500">
                        <HardDrive className="h-3.5 w-3.5 text-indigo-600" />
                        Space Complexity
                      </span>
                      <span className="font-mono text-sm font-semibold text-slate-900">
                        {result.space_complexity}
                      </span>
                    </div>
                  </div>

                  {/* Explanation */}
                  <div className="border-t border-slate-100 pt-4">
                    <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                      How It Works
                    </h3>
                    <p className="mt-1.5 text-sm leading-relaxed text-slate-700">
                      {result.explanation}
                    </p>
                  </div>

                  {/* Top 3 predictions */}
                  <div className="border-t border-slate-100 pt-4">
                    <h3 className="mb-2.5 text-xs font-semibold uppercase tracking-wider text-slate-500">
                      Top 3 Predictions
                    </h3>
                    <div className="space-y-2">
                      {result.top3.map((item, idx) => {
                        const pct = Math.round(item.confidence * 1000) / 10;
                        return (
                          <div key={item.algorithm} className="space-y-1">
                            <div className="flex items-center justify-between text-xs">
                              <span className="font-medium text-slate-800">
                                {idx + 1}. {item.algorithm}
                              </span>
                              <span className="font-mono text-slate-600 tabular-nums">
                                {pct.toFixed(1)}%
                              </span>
                            </div>
                            <div className="h-1.5 w-full overflow-hidden rounded-full bg-slate-100">
                              <div
                                className={`h-full rounded-full ${
                                  idx === 0 ? 'bg-indigo-600' : 'bg-slate-400'
                                }`}
                                style={{ width: `${Math.min(100, Math.max(2, pct))}%` }}
                              />
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  </div>
                </div>
              ) : (
                <div className="flex h-full min-h-[340px] flex-col items-center justify-center rounded-xl border border-dashed border-slate-300 bg-white p-8 text-center">
                  <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-indigo-50 text-indigo-600">
                    <Sparkles className="h-6 w-6" />
                  </div>
                  <h2 className="text-base font-semibold text-slate-900">Ready to Analyze</h2>
                  <p className="mt-1.5 max-w-xs text-sm text-slate-500">
                    Paste your Python or C++ snippet on the left (or pick a quick example) and
                    click <span className="font-semibold text-slate-700">Identify Algorithm</span>.
                  </p>
                  <p className="mt-4 text-xs text-slate-400">
                    Supports Bubble Sort, Selection Sort, Insertion Sort, Merge Sort, Quick Sort,
                    Linear Search, Binary Search, BFS, and DFS.
                  </p>
                </div>
              )}
            </section>
          </div>
        ) : (
          <AccuracySection
            data={accuracyData}
            loading={accuracyLoading}
            error={accuracyError}
            onRetry={handleRetryAccuracy}
          />
        )}
      </main>
    </div>
  );
}

export default App;
