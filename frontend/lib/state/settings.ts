export type SettingsState = {
  apiBaseUrl: string;
  environmentLabel: string;
};

export const defaultSettingsState: SettingsState = {
  apiBaseUrl: process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000",
  environmentLabel: process.env.NODE_ENV ?? "development",
};
