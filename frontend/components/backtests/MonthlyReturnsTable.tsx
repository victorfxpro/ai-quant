const rows = [
  { month: "2026-01", return: "+2.4%" },
  { month: "2026-02", return: "+1.8%" },
];

export function MonthlyReturnsTable() {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Monthly Returns</h3>
      <table className="mt-4 w-full text-left text-sm text-slate-300">
        <thead>
          <tr className="text-slate-400">
            <th className="pb-2">Month</th>
            <th className="pb-2">Return</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.month} className="border-t border-slate-800">
              <td className="py-2">{row.month}</td>
              <td className="py-2">{row.return}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
