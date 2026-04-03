function InsightCard({ insight, loading, onRefresh }) {
  return (
    <div className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-4 flex items-center justify-between gap-3">
        <h2 className="text-xl font-semibold text-slate-900">AI Insight</h2>
        <button
          onClick={onRefresh}
          disabled={loading}
          className="rounded-xl bg-slate-900 px-4 py-2 text-sm font-medium text-white transition hover:bg-slate-800 disabled:opacity-60"
        >
          {loading ? "Generating..." : "Generate Insight"}
        </button>
      </div>

      <div className="rounded-xl bg-slate-50 p-4">
        {loading ? (
          <p className="text-slate-500">Generating AI insight...</p>
        ) : (
          <p className="whitespace-pre-line text-sm leading-7 text-slate-700">
            {insight || "No insight generated yet."}
          </p>
        )}
      </div>
    </div>
  );
}

export default InsightCard;