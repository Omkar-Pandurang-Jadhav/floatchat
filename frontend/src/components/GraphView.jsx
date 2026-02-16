import React, { memo } from "react";
import {
  LineChart, Line,
  ScatterChart, Scatter,
  XAxis, YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer
} from "recharts";

const GraphView = memo(function GraphView({ graph }) {

  // -----------------------------
  // Safety checks
  // -----------------------------
  if (!graph) {
    return <p>No graph data available.</p>;
  }

  if (graph.message) {
    return <p style={{ color: "orange" }}>{graph.message}</p>;
  }

  if (!graph.series || graph.series.length === 0) {
    return <p>No data points to display.</p>;
  }

  // -----------------------------
  // PROFILE (Depth graphs)
  // -----------------------------
  if (graph.graph_type === "profile") {
    return (
      <div style={{ width: "100%", height: "100%" }}>
        <ResponsiveContainer width="100%" height={350}>
          <ScatterChart>
            <CartesianGrid />
            <XAxis
              type="number"
              dataKey="x"
              name={graph.x_label}
              label={{ value: graph.x_label, position: "bottom" }}
            />
            <YAxis
              type="number"
              dataKey="y"
              reversed={graph.invert_y}
              label={{ value: graph.y_label, angle: -90, position: "insideLeft" }}
            />
            <Tooltip />
            {graph.series.map((serie, idx) => {
              const data = serie.x.map((xVal, i) => ({
                x: xVal,
                y: serie.y[i]
              }));

              return (
                <Scatter
                  key={idx}
                  data={data}
                  name={serie.name}
                  fill="#8884d8"
                />
              );
            })}
          </ScatterChart>
        </ResponsiveContainer>
      </div>
    );
  }

  // -----------------------------
  // TIME SERIES
  // -----------------------------
  if (graph.graph_type === "time_series") {
    const data = graph.series[0].x.map((xVal, i) => ({
      x: xVal,
      y: graph.series[0].y[i]
    }));

    return (
      <div style={{ width: "100%", height: "100%" }}>
        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={data}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="x" />
            <YAxis />
            <Tooltip />
            <Line
              type="monotone"
              dataKey="y"
              stroke="#82ca9d"
              dot={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    );
  }

  return <p>Unsupported graph type</p>;
});

export default GraphView;
