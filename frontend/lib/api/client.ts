const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

export type ProviderConfiguration = {
  provider_name: string;
  enabled: boolean;
  priority: number;
  market_types_supported?: string[];
  timeframes_supported?: string[];
  credential_reference?: string | null;
  base_url_override?: string | null;
  rate_limit_notes?: string | null;
};

export type ProviderHealth = {
  provider: string;
  enabled: boolean;
  healthy: boolean;
  reason?: string | null;
};

export type ProvidersResponse = {
  configurations: ProviderConfiguration[];
  health: ProviderHealth[];
};

export type MarketSymbol = {
  symbol: string;
  display_name: string;
  provider: string;
  market_type: string;
  exchange: string;
  currency: string;
  timezone: string;
  tradable: boolean;
  supports_intraday: boolean;
  supports_shorting?: boolean | null;
};

export type MarketPreviewResponse = {
  source: string;
  payload: Array<Record<string, unknown>>;
};

export type StrategyRecord = {
  id: number;
  name: string;
  description?: string;
  schema_version: string;
  status: string;
  current_version_id?: number | null;
  strategy: Record<string, unknown>;
  validation_status?: string;
  validation_errors?: Array<{ msg?: string }> | string[] | null;
  assumptions?: Record<string, unknown> | string[] | null;
};

export type StrategyValidationResponse = {
  valid: boolean;
  strategy?: Record<string, unknown>;
  errors: Array<{ msg?: string }>;
};

export type AIGenerationResponse = {
  strategy?: Record<string, unknown>;
  validation?: StrategyValidationResponse;
  warnings: string[];
  assumptions: string[];
};

export type AIExplanationResponse = {
  explanation: string;
  warnings: string[];
  assumptions: string[];
};

export type AIImprovementResponse = {
  improvements: string[];
  warnings: string[];
  assumptions: string[];
};

export type AIVariantsResponse = {
  variants: Record<string, unknown>[];
  warnings: string[];
  assumptions: string[];
  validation?: StrategyValidationResponse[];
};

export type BacktestListItem = {
  id: number;
  status: string;
  provider_name: string;
  summary_metrics: Record<string, unknown>;
};

export type BacktestRunResponse = {
  backtest_id: number;
  status: string;
  summary_metrics: Record<string, unknown>;
  orders: Array<Record<string, unknown>>;
  trades: Array<Record<string, unknown>>;
  signals: Array<Record<string, unknown>>;
  equity_curve: number[];
  drawdown_curve: number[];
  monthly_returns: Record<string, unknown>;
  benchmark_comparison: Record<string, unknown>;
};

export type BacktestDetailResponse = {
  id: number;
  status: string;
  provider_name: string;
  summary_metrics: Record<string, unknown>;
  assumptions: Record<string, unknown>;
  warnings: Array<unknown>;
  reports: {
    equity_curve: unknown[];
    drawdown_curve: unknown[];
    monthly_returns: Record<string, unknown>;
    benchmark_comparison: Record<string, unknown>;
  };
};

export type OptimizationRunResponse = {
  optimization_run_id: number;
  status: string;
  results: Array<Record<string, unknown>>;
  parameter_space: Array<Record<string, unknown>>;
};

export type OptimizationListItem = {
  id: number;
  status: string;
  ranking_metric: string;
  search_type: string;
};

export type OptimizationDetailResponse = {
  id: number;
  status: string;
  ranking_metric: string;
  search_type: string;
  parameter_space: Array<Record<string, unknown>>;
  results: Array<Record<string, unknown>>;
};

export type WalkForwardRunResponse = {
  walk_forward_run_id: number;
  ranking_metric: string;
  segment_results: Array<Record<string, unknown>>;
  warnings: string[];
};

export type WalkForwardListItem = {
  id: number;
  ranking_metric: string;
  warnings: string[];
};

export type WalkForwardDetailResponse = {
  id: number;
  ranking_metric: string;
  segment_results: Array<Record<string, unknown>>;
  warnings: string[];
};

export type PaperAccountRecord = {
  id: number;
  name: string;
  base_currency: string;
  starting_cash: number;
  current_cash: number;
  current_equity: number;
  status: string;
};

export type PaperBotRecord = {
  id: number;
  paper_account_id: number;
  strategy_version_id: number;
  provider_name: string;
  status: string;
  evaluation_schedule?: string | null;
};

export type PaperOrderRecord = Record<string, unknown>;
export type PaperPositionRecord = Record<string, unknown>;
export type BotLogRecord = Record<string, unknown>;

export type PortfolioStateResponse = {
  accounts: number;
  open_positions: number;
  total_cash: number;
  total_equity: number;
  allocation_by_asset: Record<string, number>;
  allocation_by_market: Record<string, number>;
};

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    cache: "no-store",
  });

  if (!response.ok) {
    const message = await response.text();
    throw new Error(message || `Request failed with status ${response.status}`);
  }

  return (await response.json()) as T;
}

export const apiClient = {
  get: <T>(path: string) => request<T>(path),
  post: <T>(path: string, body: unknown) => request<T>(path, { method: "POST", body: JSON.stringify(body) }),
};

export async function getProviders(): Promise<ProvidersResponse> {
  return apiClient.get<ProvidersResponse>("/providers");
}

export async function saveProviderConfiguration(payload: ProviderConfiguration): Promise<ProviderConfiguration> {
  return apiClient.post<ProviderConfiguration>("/providers", payload);
}

export async function searchSymbols(query: string, options?: { provider?: string; marketType?: string }): Promise<MarketSymbol[]> {
  const params = new URLSearchParams({ query });
  if (options?.provider) {
    params.set("provider", options.provider);
  }
  if (options?.marketType) {
    params.set("market_type", options.marketType);
  }
  return apiClient.get<MarketSymbol[]>(`/markets/search?${params.toString()}`);
}

export async function previewMarketData(
  symbol: string,
  timeframe: string,
  options?: { provider?: string; marketType?: string },
): Promise<MarketPreviewResponse> {
  const params = new URLSearchParams({ symbol, timeframe });
  if (options?.provider) {
    params.set("provider", options.provider);
  }
  if (options?.marketType) {
    params.set("market_type", options.marketType);
  }
  return apiClient.get<MarketPreviewResponse>(`/market-data/preview?${params.toString()}`);
}

export async function listStrategies(): Promise<StrategyRecord[]> {
  return apiClient.get<StrategyRecord[]>("/strategies");
}

export async function getStrategy(strategyId: number | string): Promise<StrategyRecord> {
  return apiClient.get<StrategyRecord>(`/strategies/${strategyId}`);
}

export async function createStrategy(payload: Record<string, unknown>): Promise<StrategyRecord> {
  return apiClient.post<StrategyRecord>("/strategies", payload);
}

export async function updateStrategy(strategyId: number | string, payload: Record<string, unknown>): Promise<StrategyRecord> {
  return request<StrategyRecord>(`/strategies/${strategyId}`, {
    method: "PUT",
    body: JSON.stringify(payload),
    headers: { "Content-Type": "application/json" },
  });
}

export async function deleteStrategy(strategyId: number | string): Promise<void> {
  await request(`/strategies/${strategyId}`, { method: "DELETE" });
}

export async function duplicateStrategy(strategyId: number | string): Promise<StrategyRecord> {
  return apiClient.post<StrategyRecord>(`/strategies/${strategyId}/duplicate`, {});
}

export async function exportStrategy(strategyId: number | string): Promise<Record<string, unknown>> {
  return apiClient.get<Record<string, unknown>>(`/strategies/${strategyId}/export`);
}

export async function importStrategy(payload: Record<string, unknown>): Promise<StrategyRecord> {
  return apiClient.post<StrategyRecord>("/strategies/import", payload);
}

export async function validateStrategy(payload: Record<string, unknown>): Promise<StrategyValidationResponse> {
  return apiClient.post<StrategyValidationResponse>("/strategies/validate", payload);
}

export async function generateStrategy(prompt: string, template: Record<string, unknown>): Promise<AIGenerationResponse> {
  return apiClient.post<AIGenerationResponse>("/ai/generate-strategy", { prompt, template });
}

export async function explainStrategy(strategy: Record<string, unknown>, prompt = "explain strategy"): Promise<AIExplanationResponse> {
  return apiClient.post<AIExplanationResponse>("/ai/explain-strategy", { prompt, strategy });
}

export async function improveStrategy(
  strategy: Record<string, unknown>,
  backtestSummary: Record<string, unknown> | null = null,
  prompt = "improve strategy",
): Promise<AIImprovementResponse> {
  return apiClient.post<AIImprovementResponse>("/ai/improve-strategy", {
    prompt,
    strategy,
    backtest_summary: backtestSummary,
  });
}

export async function generateVariants(strategy: Record<string, unknown>, prompt = "generate variants"): Promise<AIVariantsResponse> {
  return apiClient.post<AIVariantsResponse>("/ai/generate-variants", { prompt, strategy });
}

export async function listBacktests(): Promise<BacktestListItem[]> {
  return apiClient.get<BacktestListItem[]>("/backtests");
}

export async function runBacktest(payload: Record<string, unknown>): Promise<BacktestRunResponse> {
  return apiClient.post<BacktestRunResponse>("/backtests/run", payload);
}

export async function getBacktest(backtestId: number | string): Promise<BacktestDetailResponse> {
  return apiClient.get<BacktestDetailResponse>(`/backtests/${backtestId}`);
}

export async function runOptimization(payload: Record<string, unknown>): Promise<OptimizationRunResponse> {
  return apiClient.post<OptimizationRunResponse>("/optimization/run", payload);
}

export async function listOptimizations(): Promise<OptimizationListItem[]> {
  return apiClient.get<OptimizationListItem[]>("/optimization");
}

export async function getOptimization(optimizationRunId: number | string): Promise<OptimizationDetailResponse> {
  return apiClient.get<OptimizationDetailResponse>(`/optimization/${optimizationRunId}`);
}

export async function runWalkForward(payload: Record<string, unknown>): Promise<WalkForwardRunResponse> {
  return apiClient.post<WalkForwardRunResponse>("/walk-forward/run", payload);
}

export async function listWalkForwardRuns(): Promise<WalkForwardListItem[]> {
  return apiClient.get<WalkForwardListItem[]>("/walk-forward");
}

export async function getWalkForward(walkForwardRunId: number | string): Promise<WalkForwardDetailResponse> {
  return apiClient.get<WalkForwardDetailResponse>(`/walk-forward/${walkForwardRunId}`);
}

export async function listPaperAccounts(): Promise<PaperAccountRecord[]> {
  return apiClient.get<PaperAccountRecord[]>("/paper-accounts");
}

export async function createPaperAccount(payload: Record<string, unknown>): Promise<PaperAccountRecord> {
  return apiClient.post<PaperAccountRecord>("/paper-accounts", payload);
}

export async function listPaperBots(): Promise<PaperBotRecord[]> {
  return apiClient.get<PaperBotRecord[]>("/paper-bots");
}

export async function createPaperBot(payload: Record<string, unknown>): Promise<PaperBotRecord> {
  return apiClient.post<PaperBotRecord>("/paper-bots", payload);
}

export async function getPaperBot(botId: number | string): Promise<PaperBotRecord> {
  return apiClient.get<PaperBotRecord>(`/paper-bots/${botId}`);
}

export async function startPaperBot(botId: number | string): Promise<PaperBotRecord> {
  return apiClient.post<PaperBotRecord>(`/paper-bots/${botId}/start`, {});
}

export async function pausePaperBot(botId: number | string): Promise<PaperBotRecord> {
  return apiClient.post<PaperBotRecord>(`/paper-bots/${botId}/pause`, {});
}

export async function resumePaperBot(botId: number | string): Promise<PaperBotRecord> {
  return apiClient.post<PaperBotRecord>(`/paper-bots/${botId}/resume`, {});
}

export async function stopPaperBot(botId: number | string): Promise<PaperBotRecord> {
  return apiClient.post<PaperBotRecord>(`/paper-bots/${botId}/stop`, {});
}

export async function listPaperOrders(): Promise<PaperOrderRecord[]> {
  return apiClient.get<PaperOrderRecord[]>("/paper-orders");
}

export async function listPaperPositions(): Promise<PaperPositionRecord[]> {
  return apiClient.get<PaperPositionRecord[]>("/paper-positions");
}

export async function closePaperPosition(positionId: number | string, closePrice: number): Promise<PaperPositionRecord> {
  return apiClient.post<PaperPositionRecord>(`/paper-positions/${positionId}/close`, { close_price: closePrice });
}

export async function getPortfolioState(): Promise<PortfolioStateResponse> {
  return apiClient.get<PortfolioStateResponse>("/portfolio");
}

export async function listBotLogs(): Promise<BotLogRecord[]> {
  return apiClient.get<BotLogRecord[]>("/bot-logs");
}
