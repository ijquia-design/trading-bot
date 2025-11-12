import React from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Chart } from 'react-chartjs-2';
import { ChartData } from '../services/api';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend
);

interface TradingChartProps {
  data: ChartData | null;
}

const TradingChart: React.FC<TradingChartProps> = ({ data }) => {
  if (!data) {
    return <div>Loading chart data...</div>;
  }

  const chartData = {
    labels: data.timestamps,
    datasets: [
      {
        label: 'Close Price',
        data: data.close,
        borderColor: 'rgba(75, 192, 192, 1)',
        backgroundColor: 'rgba(75, 192, 192, 0.2)',
        tension: 0.1,
      },
      {
        label: 'SMA Short',
        data: data.sma_short,
        borderColor: 'rgba(255, 99, 132, 1)',
        backgroundColor: 'rgba(255, 99, 132, 0.2)',
        tension: 0.1,
      },
      {
        label: 'SMA Long',
        data: data.sma_long,
        borderColor: 'rgba(54, 162, 235, 1)',
        backgroundColor: 'rgba(54, 162, 235, 0.2)',
        tension: 0.1,
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      legend: {
        position: 'top' as const,
      },
      title: {
        display: true,
        text: 'Trading Chart with Indicators',
      },
    },
    scales: {
      x: {
        type: 'category' as const,
      },
    },
  };

  return <Chart type="line" data={chartData} options={options} />;
};

export default TradingChart;