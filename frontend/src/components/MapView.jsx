import React, { memo, useEffect } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Polyline,
  Popup,
  useMap
} from "react-leaflet";
import "leaflet/dist/leaflet.css";
import "leaflet-defaulticon-compatibility";
import "leaflet-defaulticon-compatibility/dist/leaflet-defaulticon-compatibility.css";

/* ------------------------------------
   Auto-fit trajectory bounds
------------------------------------ */
function FitBounds({ trajectory }) {
  const map = useMap();

  useEffect(() => {
    if (trajectory && trajectory.length > 0) {
      const bounds = trajectory.map(p => [p.lat, p.lon]);
      map.fitBounds(bounds, { padding: [40, 40] });
    }
  }, [trajectory, map]);

  return null;
}

/* ------------------------------------
   Main Map View
------------------------------------ */
const MapView = memo(function MapView({ mapData }) {

  if (!mapData) {
    return <p>No map data available.</p>;
  }

  const { current_position, trajectory, float_id } = mapData;

  if (!current_position) {
    return <p>No position data available.</p>;
  }

  const trajectoryPoints = trajectory
    ? trajectory.map(p => [p.lat, p.lon])
    : [];

  return (
    <MapContainer
      center={[0, 0]}
      zoom={2}
      minZoom={2}
      maxZoom={10}
      scrollWheelZoom={true}
      dragging={true}
      touchZoom={true}
      doubleClickZoom={true}
      zoomControl={true}
      keyboard={true}
      worldCopyJump={false}
      maxBounds={[
        [-90, -180],
        [90, 180]
      ]}
      maxBoundsViscosity={1.0}
      style={{ height: "100%", width: "100%" }}
    >
      <TileLayer
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        attribution="© OpenStreetMap contributors"
        noWrap={true}
        bounds={[
          [-90, -180],
          [90, 180]
        ]}
      />

      <FitBounds trajectory={trajectory} />

      <Marker position={[current_position.lat, current_position.lon]}>
        <Popup>
          <strong>Float ID:</strong> {float_id}
        </Popup>
      </Marker>

      {trajectoryPoints.length > 1 && (
        <Polyline
          positions={trajectoryPoints}
          color="blue"
          weight={3}
        />
      )}
    </MapContainer>
  );
});

export default MapView;
