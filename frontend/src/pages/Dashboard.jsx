import { useEffect, useState } from "react";
import MapView from "../components/MapView";
import GraphView from "../components/GraphView";
import { fetchScientificProfile } from "../api/scientific";
import { fetchFloatPath } from "../api/map";
import { REGIONS } from "../utils/regions";

function Dashboard() {
  const [region, setRegion] = useState("indian");

  const [graphData, setGraphData] = useState(null);
  const [mapData, setMapData] = useState(null);

  const [loadingGraph, setLoadingGraph] = useState(false);
  const [loadingMap, setLoadingMap] = useState(false);

  const [error, setError] = useState(null);

  // fixed for now – will be dynamic in later days
  const floatId = "1901443";

  useEffect(() => {
    async function loadDashboard() {
      try {
        setError(null);
        setLoadingGraph(true);
        setLoadingMap(true);

        const [graph, map] = await Promise.all([
          fetchScientificProfile({
            ocean: region,
            float_id: floatId,
            variable: "temperature",
            min_depth: 0,
            max_depth: 200
          }),
          fetchFloatPath({
            ocean: region,
            float_id: floatId
          })
        ]);

        setGraphData(graph);
        setMapData(map);

      } catch (err) {
        setError("Failed to load dashboard data");
        setGraphData(null);
        setMapData(null);
      } finally {
        setLoadingGraph(false);
        setLoadingMap(false);
      }
    }

    loadDashboard();
  }, [region]);

  return (
    <div
      style={{
        height: "100vh",
        display: "grid",
        gridTemplateRows: "auto 1fr",
      }}
    >
      {/* ================= HEADER ================= */}
      <header
        style={{
          padding: "10px 20px",
          borderBottom: "1px solid #ddd",
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          flexWrap: "wrap",
          gap: "10px",
        }}
      >
        <h2 style={{ margin: 0 }}>FloatChat Dashboard</h2>

        <select
          value={region}
          onChange={(e) => setRegion(e.target.value)}
        >
          {Object.entries(REGIONS).map(([key, r]) => (
            <option key={key} value={key}>
              {r.label}
            </option>
          ))}
        </select>
      </header>

      {/* ================= MAIN CONTENT ================= */}
      <div
        style={{
          display: "grid",
          gridTemplateColumns: "1fr 1fr",
          height: "100%",
        }}
      >
        {/* -------- MAP PANEL -------- */}
        <div
          style={{
            borderRight: "1px solid #ddd",
            position: "relative",
          }}
        >
          {loadingMap && <p style={{ padding: 10 }}>Loading map…</p>}
          {!loadingMap && mapData && <MapView mapData={mapData} />}
          {!loadingMap && !mapData && (
            <p style={{ padding: 10 }}>No map data available.</p>
          )}
        </div>

        {/* -------- GRAPH PANEL -------- */}
        <div style={{ padding: 10 }}>
          {loadingGraph && <p>Loading graph…</p>}
          {!loadingGraph && graphData && <GraphView graph={graphData} />}
          {!loadingGraph && !graphData && (
            <p>No graph data available.</p>
          )}
        </div>
      </div>

      {/* ================= ERROR ================= */}
      {error && (
        <p style={{ color: "red", padding: 10 }}>{error}</p>
      )}
    </div>
  );
}

export default Dashboard;
