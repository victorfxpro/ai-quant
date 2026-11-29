type TrainTestSegmentChartProps = {
  segments?: Array<Record<string, unknown>>;
};

const defaultSegments = [
  { segment: 1, train_window: { start: 0, end: 20 }, test_window: { start: 20, end: 30 } },
  { segment: 2, train_window: { start: 10, end: 30 }, test_window: { start: 30, end: 40 } },
];

export function TrainTestSegmentChart({ segments = defaultSegments }: TrainTestSegmentChartProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Train/Test Segments</h3>
      <div className="mt-4 space-y-3 text-sm text-slate-300">
        {segments.map((segment, index) => (
          <div key={`${segment.segment ?? index}`} className="rounded-xl border border-slate-800 px-4 py-3">
            <div className="font-medium text-slate-100">Segment {String(segment.segment ?? index + 1)}</div>
            <div className="mt-1 text-slate-400">
              Train: {String((segment.train_window as { start?: number; end?: number } | undefined)?.start ?? "?")} - {String((segment.train_window as { start?: number; end?: number } | undefined)?.end ?? "?")}
            </div>
            <div className="text-slate-400">
              Test: {String((segment.test_window as { start?: number; end?: number } | undefined)?.start ?? "?")} - {String((segment.test_window as { start?: number; end?: number } | undefined)?.end ?? "?")}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
