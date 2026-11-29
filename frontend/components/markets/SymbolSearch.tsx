type SymbolSearchProps = {
  query?: string;
};

export function SymbolSearch({ query = "AAPL" }: SymbolSearchProps) {
  return (
    <label className="block space-y-2">
      <span className="text-sm font-medium text-slate-200">Symbol Search</span>
      <input
        type="search"
        defaultValue={query}
        placeholder="Search symbol"
        className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white outline-none ring-0"
      />
    </label>
  );
}
