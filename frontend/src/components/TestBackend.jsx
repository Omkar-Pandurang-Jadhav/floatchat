import { useEffect, useState } from "react";

function TestBackend() {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/scientific/profile?ocean=indian&float_id=1901443&variable=temperature")
      .then(res => res.json())
      .then(setData)
      .catch(err => setError(err.toString()));
  }, []);

  if (error) return <p>{error}</p>;
  if (!data) return <p>Loading...</p>;

  return <pre>{JSON.stringify(data, null, 2)}</pre>;
}

export default TestBackend;
