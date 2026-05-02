import React from 'react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';

interface TrendData {
  timestamp: string;
  value: number;
  prediction?: number;
}

export const TrendChart = ({ data }: { data: TrendData[] }) => {
  return (
    <div style={{ width: '100%', height: 300 }}>
      <ResponsiveContainer>
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="timestamp" />
          <YAxis />
          <Tooltip />
          <Line type="monotone" dataKey="value" stroke="#3b82f6" name="Actual" />
          <Line type="monotone" dataKey="prediction" stroke="#10b981" strokeDasharray="5 5" name="TimesFM Forecast" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
};
