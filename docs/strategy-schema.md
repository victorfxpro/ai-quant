# Strategy JSON Schema Notes

Strategies are versioned JSON documents that define:

- market universe
- provider
- symbols
- timeframe
- entry rule groups
- exit rule groups
- indicators
- risk configuration
- portfolio configuration
- execution configuration
- metadata

All strategies must validate before save, import, backtest, optimization, walk-forward analysis, or paper trading.
