const BASE_URL = "http://127.0.0.1:8000";

export async function fetchScientificProfile(params) {
  const query = new URLSearchParams(params).toString();
  const res = await fetch(`${BASE_URL}/scientific/profile?${query}`);

  if (!res.ok) {
    throw new Error("Failed to fetch scientific data");
  }

  return res.json();
}
