import axios from 'axios';

const API_BASE_URL = 'http://localhost:5000/api';

export interface Metrics {
  total_trades: number;
  winning_trades: number;
  losing_trades: number;
  total_profit: number;
  win_rate: number;
}

export interface ChartData {
  timestamps: string[];
  open: number[];
  high: number[];
  low: number[];
  close: number[];
  volume: number[];
  sma_short: number[];
  sma_long: number[];
}

export interface Config {
  trading_symbol: string;
  timeframe: string;
  sma_short_period: number;
  sma_long_period: number;
}

export interface Status {
  is_running: boolean;
  message: string;
}

export interface Trade {
  id: number;
  timestamp: string;
  symbol: string;
  side: string;
  price: number;
  quantity: number;
  strategy: string;
  profit_loss: number;
  status: string;
}

export interface Analytics {
  total_trades: number;
  winning_trades: number;
  losing_trades: number;
  win_rate: number;
  total_profit: number;
  avg_profit_per_trade: number;
}

export interface MetricsHistory {
  timestamp: string;
  total_trades: number;
  winning_trades: number;
  losing_trades: number;
  total_profit: number;
  win_rate: number;
  current_position: string | null;
  current_price: number | null;
}

class ApiService {
  async getMetrics(): Promise<Metrics> {
    const response = await axios.get(`${API_BASE_URL}/metrics`);
    return response.data;
  }

  async getChartData(): Promise<ChartData> {
    const response = await axios.get(`${API_BASE_URL}/chart`);
    return response.data;
  }

  async getConfig(): Promise<Config> {
    const response = await axios.get(`${API_BASE_URL}/config`);
    return response.data;
  }

  async getStatus(): Promise<Status> {
    const response = await axios.get(`${API_BASE_URL}/status`);
    return response.data;
  }

  async getTrades(limit: number = 50, symbol?: string): Promise<Trade[]> {
    const params = new URLSearchParams();
    params.append('limit', limit.toString());
    if (symbol) params.append('symbol', symbol);
    const response = await axios.get(`${API_BASE_URL}/trades?${params}`);
    return response.data;
  }

  async getMarketData(symbol: string = 'BTC/USDT', timeframe: string = '1m', limit: number = 1000): Promise<ChartData> {
    const params = new URLSearchParams();
    params.append('symbol', symbol);
    params.append('timeframe', timeframe);
    params.append('limit', limit.toString());
    const response = await axios.get(`${API_BASE_URL}/market-data?${params}`);
    return response.data;
  }

  async getAnalytics(days: number = 30): Promise<Analytics> {
    const response = await axios.get(`${API_BASE_URL}/analytics?days=${days}`);
    return response.data;
  }

  async getMetricsHistory(days: number = 7): Promise<MetricsHistory[]> {
    const response = await axios.get(`${API_BASE_URL}/metrics-history?days=${days}`);
    return response.data;
  }
}

export const apiService = new ApiService();