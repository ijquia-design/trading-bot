import React from 'react';
import { Card, CardContent, Typography, Box, Chip } from '@mui/material';
import { PlayArrow, Stop } from '@mui/icons-material';
import { Status } from '../services/api';

interface BotStatusProps {
  status: Status | null;
}

const BotStatus: React.FC<BotStatusProps> = ({ status }) => {
  if (!status) {
    return <div>Loading status...</div>;
  }

  return (
    <Card>
      <CardContent>
        <Box display="flex" alignItems="center" justifyContent="space-between">
          <Typography variant="h6">Bot Status</Typography>
          <Chip
            icon={status.is_running ? <PlayArrow /> : <Stop />}
            label={status.is_running ? 'Running' : 'Stopped'}
            color={status.is_running ? 'success' : 'error'}
            variant="outlined"
          />
        </Box>
        <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
          {status.message}
        </Typography>
      </CardContent>
    </Card>
  );
};

export default BotStatus;