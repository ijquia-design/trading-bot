import React, { useState, useEffect } from 'react';
import { Card, CardContent, Typography, TextField, Button, Grid, Box } from '@mui/material';
import { Config } from '../services/api';
import { apiService } from '../services/api';

interface ConfigPanelProps {
  config: Config | null;
  onConfigUpdate: () => void;
}

const ConfigPanel: React.FC<ConfigPanelProps> = ({ config, onConfigUpdate }) => {
  const [formData, setFormData] = useState<Config>({
    trading_symbol: 'BTC/USDT',
    timeframe: '1m',
    sma_short_period: 10,
    sma_long_period: 30,
  });

  useEffect(() => {
    if (config) {
      setFormData(config);
    }
  }, [config]);

  const handleChange = (field: keyof Config) => (
    event: React.ChangeEvent<HTMLInputElement>
  ) => {
    setFormData({ ...formData, [field]: event.target.value });
  };

  const handleSubmit = async () => {
    // TODO: Implement config update via API
    alert('Config update not implemented yet. This would send data to backend.');
    onConfigUpdate();
  };

  return (
    <Card>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Trading Configuration
        </Typography>
        <Box component="form" noValidate autoComplete="off">
          <Box display="flex" flexDirection="column" gap={2}>
            <Box display="flex" gap={2}>
              <TextField
                fullWidth
                label="Trading Symbol"
                value={formData.trading_symbol}
                onChange={handleChange('trading_symbol')}
              />
              <TextField
                fullWidth
                label="Timeframe"
                value={formData.timeframe}
                onChange={handleChange('timeframe')}
              />
            </Box>
            <Box display="flex" gap={2}>
              <TextField
                fullWidth
                type="number"
                label="SMA Short Period"
                value={formData.sma_short_period}
                onChange={handleChange('sma_short_period')}
              />
              <TextField
                fullWidth
                type="number"
                label="SMA Long Period"
                value={formData.sma_long_period}
                onChange={handleChange('sma_long_period')}
              />
            </Box>
            <Button variant="contained" color="primary" onClick={handleSubmit}>
              Update Configuration
            </Button>
          </Box>
        </Box>
      </CardContent>
    </Card>
  );
};

export default ConfigPanel;