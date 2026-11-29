import { ProviderSettingsForm } from "../../../components/markets/ProviderSettingsForm";
import { getProviders } from "../../../lib/api/client";

export default async function ProviderSettingsPage() {
  let providerData = null;
  try {
    providerData = await getProviders();
  } catch {
    providerData = null;
  }

  return (
    <div className="space-y-4">
      <div>
        <p className="text-sm uppercase tracking-[0.2em] text-cyan-400">Provider configuration</p>
        <h1 className="text-3xl font-bold">Manage local market data providers</h1>
      </div>
      <ProviderSettingsForm
        providers={providerData?.configurations}
        health={providerData?.health}
      />
    </div>
  );
}
