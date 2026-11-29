type WalkForwardResultsViewProps = {
  rows?: Array<Record<string, unknown>>;
};

const defaultRows = [
  { segment: 1, in_sample_metrics: { total_return: 8.4 }, out_of_sample_metrics: { total_return: 5.1 } },
  { segment: 2, in_sample_metrics: { total_return: 6.8 }, out_of_sample_metrics: { total_return: 4.2 } },
];

export function WalkForwardResultsView({ rows = defaultRows }: WalkForwardResultsViewProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Walk-Forward Results</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Segment</th>
            <th className="pb-2">In-Sample</th>
            <th className="pb-2">Out-of-Sample</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row, index) => (
            <tr key={`${row.segment ?? index}`} className="border-t border-slate-800">
              <td className="py-2">{String(row.segment ?? index + 1)}</td>
              <td className="py-2">{String((row.in_sample_metrics as { total_return?: number } | undefined)?.total_return ?? "n/a")}</td>
              <td className="py-2">{String((row.out_of_sample_metrics as { total_return?: number } | undefined)?.total_return ?? "n/a")}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
