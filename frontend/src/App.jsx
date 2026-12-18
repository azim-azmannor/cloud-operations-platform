import { useEffect, useState } from "react";
import "./App.css";

const API_URL = import.meta.env.VITE_API_BASE_URL;

function App() {
  const [status, setStatus] = useState("checking");
  const [service, setService] = useState(null);
  const [lastChecked, setLastChecked] = useState(null);

  useEffect(() => {
    let active = true;
    let timer;
    let controller;

    async function checkHealth() {
      controller = new AbortController();

      const timeout = setTimeout(() => {
        controller.abort();
      }, 5000);

      try {
        const response = await fetch(
          `${API_URL}/api/v1/health`,
          { signal: controller.signal }
        );

        if (!response.ok) {
          throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();

        if (data.status !== "healthy") {
          throw new Error("Unhealthy service");
        }

        if (active) {
          setStatus("operational");
          setService(data);
        }
      } catch {
        if (active) {
          setStatus("unavailable");
          setService(null);
        }
      } finally {
        clearTimeout(timeout);

        if (active) {
          setLastChecked(new Date());
          timer = setTimeout(checkHealth, 10000);
        }
      }
    }

    checkHealth();

    return () => {
      active = false;
      clearTimeout(timer);
      controller?.abort();
    };
  }, []);

  return (
    <main className="dashboard">
      <p className="label">CLOUD OPERATIONS</p>

      <h1>System Overview</h1>

      <section className="status-card">
        <h2>Backend API</h2>

        <div className={`status ${status}`}>
          <span className="status-dot"></span>

          {status === "checking" && "Checking..."}
          {status === "operational" && "Operational"}
          {status === "unavailable" && "Unavailable"}
        </div>

        <p>Service: {service?.service ?? "N/A"}</p>
        <p>Version: {service?.version ?? "N/A"}</p>

        <p>
          Last checked:{" "}
          {lastChecked
            ? lastChecked.toLocaleTimeString()
            : "Pending"}
        </p>
      </section>
    </main>
  );
}

export default App;