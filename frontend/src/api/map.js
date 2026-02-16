const API_BASE = "http://127.0.0.1:8000";

export async function fetchFloatPath({ ocean, float_id }) {
  const url = `${API_BASE}/map/float-path?ocean=${ocean}&float_id=${float_id}`;

  const res = await fetch(url);

  if (!res.ok) {
    throw new Error("Failed to fetch map data");
  }

  return res.json();
}
