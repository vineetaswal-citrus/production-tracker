// src/Dashboard.js

import React, { useEffect, useState } from "react";
import axios from "axios";

function Dashboard() {
  const [projects, setProjects] = useState([]);
  const [shots, setShots] = useState([]);
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  const API = "http://127.0.0.1:8000/api";

  const loadData = async () => {
    try {
      setLoading(true);

      // JWT token
      const token = localStorage.getItem("token");

      const headers = {
        Authorization: `Bearer ${token}`,
      };

      // Protected API calls
      const projectRes = await axios.get(`${API}/projects/`, { headers });
      const shotRes = await axios.get(`${API}/shots/`, { headers });

      setProjects(projectRes.data);
      setShots(shotRes.data);

    } catch (error) {
      console.error("API Error:", error);
    } finally {
      setLoading(false);
    }
  };

  // First load + auto refresh every 5 sec
  useEffect(() => {
    loadData();

    const timer = setInterval(loadData, 5000);
    return () => clearInterval(timer);
  }, []);

  // WebSocket live updates
  useEffect(() => {
    const socket = new WebSocket("ws://127.0.0.1:8000/ws/tracker/");

    socket.onmessage = function (event) {
      loadData();
    };

    socket.onerror = function (error) {
      console.log("WebSocket Error:", error);
    };

    socket.onclose = function () {
      console.log("WebSocket Closed");
    };

    return () => socket.close();
  }, []);

  const filteredShots = shots.filter((shot) =>
    shot.shot_code.toLowerCase().includes(search.toLowerCase())
  );

  const statusColor = (status) => {
    switch (status) {
      case "approved":
        return "#16a34a";
      case "review":
        return "#f59e0b";
      case "wip":
        return "#2563eb";
      case "rejected":
        return "#dc2626";
      default:
        return "#6b7280";
    }
  };

  return (
    <div style={styles.page}>
      {/* Sidebar */}
      <div style={styles.sidebar}>
        <h2 style={{ marginBottom: "30px" }}>🎬 Tracker</h2>

        <div style={styles.menu}>Dashboard</div>
        <div style={styles.menu}>Projects</div>
        <div style={styles.menu}>Shots</div>
        <div style={styles.menu}>Reviews</div>
        <div style={styles.menu}>Reports</div>
      </div>

      {/* Main Content */}
      <div style={styles.main}>
        <h1 style={{ marginBottom: "20px" }}>Production Dashboard</h1>

        {/* Cards */}
        <div style={styles.cardWrap}>
          <div style={styles.card}>
            <h3>Total Projects</h3>
            <p style={styles.big}>{projects.length}</p>
          </div>

          <div style={styles.card}>
            <h3>Total Shots</h3>
            <p style={styles.big}>{shots.length}</p>
          </div>

          <div style={styles.card}>
            <h3>Approved</h3>
            <p style={styles.big}>
              {shots.filter((s) => s.status === "approved").length}
            </p>
          </div>

          <div style={styles.card}>
            <h3>In Review</h3>
            <p style={styles.big}>
              {shots.filter((s) => s.status === "review").length}
            </p>
          </div>
        </div>

        {/* Search */}
        <input
          type="text"
          placeholder="Search Shot Code..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={styles.search}
        />

        {/* Table */}
        {loading ? (
          <p>Loading...</p>
        ) : (
          <div style={styles.tableBox}>
            <table style={styles.table}>
              <thead>
                <tr>
                  <th>ID</th>
                  <th>Shot</th>
                  <th>Project</th>
                  <th>Status</th>
                  <th>Artist</th>
                </tr>
              </thead>

              <tbody>
                {filteredShots.map((shot) => (
                  <tr key={shot.id}>
                    <td>{shot.id}</td>
                    <td>{shot.shot_code}</td>
                    <td>{shot.project_name}</td>
                    <td>
                      <span
                        style={{
                          background: statusColor(shot.status),
                          color: "white",
                          padding: "4px 10px",
                          borderRadius: "20px",
                          fontSize: "12px",
                        }}
                      >
                        {shot.status}
                      </span>
                    </td>
                    <td>{shot.artist_name}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

const styles = {
  page: {
    display: "flex",
    minHeight: "100vh",
    fontFamily: "Arial, sans-serif",
    background: "#f3f4f6",
  },

  sidebar: {
    width: "220px",
    background: "#111827",
    color: "white",
    padding: "20px",
  },

  menu: {
    padding: "12px",
    marginBottom: "10px",
    background: "#1f2937",
    borderRadius: "8px",
    cursor: "pointer",
  },

  main: {
    flex: 1,
    padding: "30px",
  },

  cardWrap: {
    display: "grid",
    gridTemplateColumns: "repeat(4, 1fr)",
    gap: "15px",
    marginBottom: "20px",
  },

  card: {
    background: "white",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.08)",
  },

  big: {
    fontSize: "28px",
    fontWeight: "bold",
    marginTop: "10px",
  },

  search: {
    width: "300px",
    padding: "10px",
    borderRadius: "8px",
    border: "1px solid #ccc",
    marginBottom: "20px",
  },

  tableBox: {
    background: "white",
    padding: "20px",
    borderRadius: "12px",
    boxShadow: "0 2px 8px rgba(0,0,0,0.08)",
    overflowX: "auto",
  },

  table: {
    width: "100%",
    borderCollapse: "collapse",
  },
};

export default Dashboard;