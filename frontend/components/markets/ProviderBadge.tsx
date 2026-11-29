type ProviderBadgeProps = {
  provider: string;
};

export function ProviderBadge({ provider }: ProviderBadgeProps) {
  return (
    <span className="inline-flex rounded-full bg-cyan-500/15 px-3 py-1 text-xs font-medium text-cyan-300">
      {provider}
    </span>
  );
}
