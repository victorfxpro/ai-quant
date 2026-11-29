type OptimizationResultsTableProps = {
  results?: Array<Record<string, unknown>>;
};

const defaultResults = [
  { rank: 1, total_return: "+12.4%", parameter_set: { length: 20 } },
  { rank: 2, total_return: "+10.8%", parameter_set: { length: 10 } },
];

export function OptimizationResultsTable({ results = defaultResults }: OptimizationResultsTableProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Optimization Results</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Rank</th>
            <th className="pb-2">Score</th>
            <th className="pb-2">Parameters</th>
          </tr>
        </thead>
        <tbody>
          {results.map((result, index) => (
            <tr key={`${result.rank ?? index}`} className="border-t border-slate-800">
              <td className="py-2">#{String(result.rank ?? index + 1)}</td>
              <td className="py-2">{String(result.total_return ?? result.in_sample_metrics?.total_return ?? "n/a")}</td>
              <td className="py-2">{JSON.stringify(result.parameter_set ?? {})}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
