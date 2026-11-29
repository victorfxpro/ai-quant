type PaperAccountSummaryProps = {
  currentCash?: string;
  currentEquity?: string;
  openPositions?: string;
};

export function PaperAccountSummary({ currentCash = "$10,000", currentEquity = "$10,240", openPositions = "2" }: PaperAccountSummaryProps) {
  return (
    <section className="rounded-2xl border border-slate-800 bg-slate-900/60 p-5">
      <h3 className="font-semibold text-white">Paper Account Summary</h3>
      <dl className="mt-4 grid gap-3 text-sm text-slate-300 md:grid-cols-3">
        <div>
          <dt className="text-slate-400">Current Cash</dt>
          <dd className="mt-1 font-medium text-white">{currentCash}</dd>
        </div>
        <div>
          <dt className="text-slate-400">Current Equity</dt>
          <dd className="mt-1 font-medium text-white">{currentEquity}</dd>
        </div>
        <div>
          <dt className="text-slate-400">Open Positions</dt>
          <dd className="mt-1 font-medium text-white">{openPositions}</dd>
        </div>
      </dl>
    </section>
  );
}
