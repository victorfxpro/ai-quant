type MarketTypeBadgeProps = {
  marketType: string;
};

export function MarketTypeBadge({ marketType }: MarketTypeBadgeProps) {
  return (
    <span className="inline-flex rounded-full bg-violet-500/15 px-3 py-1 text-xs font-medium uppercase tracking-wide text-violet-300">
      {marketType}
    </span>
  );
}
