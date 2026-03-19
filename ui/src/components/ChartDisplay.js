import React from "react";
import {
  BarChart, Bar,
  LineChart, Line,
  PieChart, Pie,
  XAxis, YAxis, Tooltip, Legend, ResponsiveContainer
} from "recharts";

const COLORS = ["#0088FE", "#00C49F", "#FFBB28", "#FF8042"];

const ChartDisplay = ({ chartType, data }) => {
  if (!data || data.length === 0) return <div>No data available</div>;

  // Automatically determine keys
  const keys = Object.keys(data[0]);
  const xKey = keys[0]; // first key as X-axis / name
  const yKey = keys[1] || keys[0]; // second key as Y-axis / value

  switch (chartType) {
    case "bar_chart":
      return (
        <ResponsiveContainer width="100%" height={400}>
          <BarChart data={data}>
            <XAxis dataKey={xKey} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey={yKey} fill="#1976d2" />
          </BarChart>
        </ResponsiveContainer>
      );

    case "line_chart":
      return (
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={data}>
            <XAxis dataKey={xKey} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line type="monotone" dataKey={yKey} stroke="#1976d2" />
          </LineChart>
        </ResponsiveContainer>
      );

    case "pie_chart":
      return (
        <ResponsiveContainer width="100%" height={400}>
          <PieChart>
            <Pie
              data={data}
              dataKey={yKey}
              nameKey={xKey}
              outerRadius={150}
              label
            >
              {data.map((entry, index) => (
                <g key={index}>
                  <path fill={COLORS[index % COLORS.length]} d="" />
                </g>
              ))}
            </Pie>
            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      );

    case "card":
      return (
        <div style={{
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          height: "200px",
          width: "100%",
          backgroundColor: "#f5f5f5",
          borderRadius: "8px",
          fontSize: "2rem",
          fontWeight: "bold",
          color: "#1976d2"
        }}>
          {data[0] && Object.values(data[0])[1] || Object.values(data[0])[0]}
        </div>
      );

    default:
      return <div>Chart type not supported yet.</div>;
  }
};

export default ChartDisplay;
