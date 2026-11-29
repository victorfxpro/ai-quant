const links = [
  { href: "/", label: "Dashboard" },
  { href: "/markets", label: "Markets" },
  { href: "/settings/providers", label: "Providers" },
  { href: "/strategies", label: "Strategies" },
  { href: "/strategies/new", label: "New Strategy" },
  { href: "/ai-builder", label: "AI Builder" },
  { href: "/backtests", label: "Backtests" },
  { href: "/backtests/new", label: "Run Backtest" },
  { href: "/optimization", label: "Optimization" },
  { href: "/walk-forward", label: "Walk-Forward" },
  { href: "/paper-trading", label: "Paper Trading" },
  { href: "/portfolio", label: "Portfolio" },
  { href: "/orders", label: "Orders" },
  { href: "/positions", label: "Positions" },
  { href: "/logs", label: "Logs" },
];

export function SidebarNav() {
  return (
    <aside className="w-64 border-r border-slate-800 p-6">
      <div className="mb-6 text-lg font-semibold">AI Quant MVP</div>
      <nav className="space-y-3">
        {links.map((link) => (
          <a key={link.href} href={link.href} className="block rounded px-3 py-2 text-slate-300 hover:bg-slate-900 hover:text-white">
            {link.label}
          </a>
        ))}
      </nav>
    </aside>
  );
}
