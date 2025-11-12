import React from 'react';
import { Card, CardContent, Typography, Box } from '@mui/material';
import { TrendingUp, TrendingDown, AccountBalance, ShowChart } from '@mui/icons-material';

interface MetricsCardProps {
  title: string;
  value: string | number;
  icon: React.ReactNode;
  color: string;
}

const MetricsCard: React.FC<MetricsCardProps> = ({ title, value, icon, color }) => {
  return (
    <Card sx={{ minWidth: 200, backgroundColor: color, color: 'white' }}>
      <CardContent>
        <Box display="flex" alignItems="center" justifyContent="space-between">
          <Box>
            <Typography variant="h6" component="div">
              {title}
            </Typography>
            <Typography variant="h4" component="div" fontWeight="bold">
              {value}
            </Typography>
          </Box>
          <Box fontSize="3rem">
            {icon}
          </Box>
        </Box>
      </CardContent>
    </Card>
  );
};

export default MetricsCard;