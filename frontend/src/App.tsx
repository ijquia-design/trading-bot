import React, { useState, useEffect } from 'react';
import { Container, Typography, Grid, Box, ThemeProvider, createTheme } from '@mui/material';
import MetricsCard from './components/MetricsCard';
import TradingChart from './components/TradingChart';
import BotStatus from './components/BotStatus';
import ConfigPanel from './components/ConfigPanel';
import TradeHistory from './components/TradeHistory';
import { apiService, Metrics, ChartData, Status, Config } from './services/api';
import { TrendingUp, TrendingDown, AccountBalance, ShowChart } from '@mui/icons-material';

const theme = createTheme();

function App() {
  const [metrics, setMetrics] = useState<Metrics | null>(null);
  const [chartData, setChartData] = useState<ChartData | null>(null);
  const [status, setStatus] = useState<Status | null>(null);
  const [config, setConfig] = useState<Config | null>(null);
  const [refreshTrigger, setRefreshTrigger] = useState(0);

  const fetchData = async () => {
    try {
      const [metricsData, chartDataRes, statusData, configData] = await Promise.all([
        apiService.getMetrics(),
        apiService.getChartData(),
        apiService.getStatus(),
        apiService.getConfig(),
      ]);
      setMetrics(metricsData);
      setChartData(chartDataRes);
      setStatus(statusData);
      setConfig(configData);
    } catch (error) {
      console.error('Error fetching data:', error);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(() => {
      fetchData();
      setRefreshTrigger(prev => prev + 1); // Trigger refresh for components that need it
    }, 5000); // Update every 5 seconds
    return () => clearInterval(interval);
  }, []);

  return (
    <ThemeProvider theme={theme}>
      <Container maxWidth="xl" sx={{ py: 4 }}>
        <Typography variant="h3" component="h1" gutterBottom align="center">
          Trading Bot Dashboard
        </Typography>

        {/* Status */}
        <Box sx={{ mb: 4 }}>
          <BotStatus status={status} />
        </Box>

        {/* Metrics Cards */}
        <Box display="flex" flexWrap="wrap" gap={3} sx={{ mb: 4 }}>
          <MetricsCard
            title="Total Trades"
            value={metrics?.total_trades || 0}
            icon={<ShowChart />}
            color="#2196f3"
          />
          <MetricsCard
            title="Total Profit"
            value={`$${metrics?.total_profit.toFixed(2) || '0.00'}`}
            icon={<AccountBalance />}
            color="#4caf50"
          />
          <MetricsCard
            title="Win Rate"
            value={`${metrics?.win_rate.toFixed(1) || '0.0'}%`}
            icon={<TrendingUp />}
            color="#ff9800"
          />
          <MetricsCard
            title="Winning Trades"
            value={metrics?.winning_trades || 0}
            icon={<TrendingUp />}
            color="#4caf50"
          />
        </Box>

        {/* Chart */}
        <Box sx={{ mb: 4 }}>
          <TradingChart data={chartData} />
        </Box>

        {/* Trade History */}
        <Box sx={{ mb: 4 }}>
          <TradeHistory refreshTrigger={refreshTrigger} />
        </Box>

        {/* Configuration */}
        <ConfigPanel config={config} onConfigUpdate={fetchData} />
      </Container>
    </ThemeProvider>
  );
}

export default App;
