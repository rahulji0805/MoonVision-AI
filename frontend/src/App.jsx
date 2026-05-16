import { useEffect, useState } from "react";
import { io } from "socket.io-client";
import axios from "axios";

const SERVER = "http://localhost:8000";
const socket = io(SERVER);

export default function App() {
  const [frame, setFrame] = useState(null);
  const [persons, setPersons] = useState(0);
  const [intrusion, setIntrusion] = useState(false);
  const [alarmActive, setAlarmActive] = useState(false);
  const [timeInZone, setTimeInZone] = useState(0);
  const [alarmDelay, setAlarmDelay] = useState(5);
  const [monitoring, setMonitoring] = useState(false);
  const [logs, setLogs] = useState([]);

  // fetch logs from backend
  const fetchLogs = async () => {
    const res = await axios.get(`${SERVER}/alerts`);
    setLogs(res.data);
  };

  useEffect(() => {
    const loadData = async () => {
      await fetchLogs();
    };
    loadData();

    socket.on("frame", (data) => {
      setFrame(data.image);
      setPersons(data.persons);
      setIntrusion(data.intrusion);
      setAlarmActive(data.alarm_active);
      setTimeInZone(data.time_in_zone);
      setAlarmDelay(data.alarm_delay);

      // refresh logs on intrusion
      if (data.intrusion) fetchLogs();
    });

    return () => socket.off("frame");
  }, []);

  const startMonitoring = async () => {
    await axios.post(`${SERVER}/monitoring/start`);
    setMonitoring(true);
  };

  const stopMonitoring = async () => {
    await axios.post(`${SERVER}/monitoring/stop`);
    setMonitoring(false);
    setFrame(null);
  };

  const remaining = Math.max(0, alarmDelay - timeInZone);

  return (
    <div style={styles.container}>

      {/* header */}
      <div style={styles.header}>
        <span style={styles.logo}>🌙 MoonVision AI</span>
        <span style={{ ...styles.statusBadge, background: monitoring ? "#16a34a" : "#6b7280" }}>
          {monitoring ? "● LIVE" : "○ IDLE"}
        </span>
      </div>

      <div style={styles.body}>

        {/* left: video feed */}
        <div style={styles.feedSection}>
          <div style={{ ...styles.feedBox, borderColor: alarmActive ? "#ef4444" : intrusion ? "#f97316" : "#334155" }}>
            {frame ? (
              <img src={`data:image/jpeg;base64,${frame}`} style={styles.feed} alt="feed" />
            ) : (
              <div style={styles.noFeed}>
                {monitoring ? "Connecting to camera..." : "Press Start to begin monitoring"}
              </div>
            )}

            {/* alarm overlay */}
            {alarmActive && (
              <div style={styles.alarmBanner}>🚨 ALARM ACTIVE</div>
            )}

            {/* countdown */}
            {intrusion && !alarmActive && (
              <div style={styles.countdown}>Alarm in {remaining.toFixed(1)}s</div>
            )}
          </div>

          {/* controls */}
          <div style={styles.controls}>
            <button
              style={{ ...styles.btn, background: monitoring ? "#6b7280" : "#2563eb" }}
              onClick={startMonitoring}
              disabled={monitoring}
            >
              ▶ Start
            </button>
            <button
              style={{ ...styles.btn, background: monitoring ? "#dc2626" : "#6b7280" }}
              onClick={stopMonitoring}
              disabled={!monitoring}
            >
              ■ Stop
            </button>
          </div>

          {/* stats row */}
          <div style={styles.statsRow}>
            <StatCard label="Persons Detected" value={persons} color="#3b82f6" />
            <StatCard label="Zone Status" value={intrusion ? "BREACH" : "CLEAR"} color={intrusion ? "#ef4444" : "#16a34a"} />
            <StatCard label="Total Alerts" value={logs.length} color="#f59e0b" />
          </div>
        </div>

        {/* right: alert log */}
        <div style={styles.logSection}>
          <div style={styles.logHeader}>
            <span>📋 Alert Log</span>
            <button style={styles.refreshBtn} onClick={fetchLogs}>↻ Refresh</button>
          </div>
          <div style={styles.logList}>
            {logs.length === 0 ? (
              <div style={styles.noLogs}>No alerts yet.</div>
            ) : (
              logs.map((log) => (
                <div key={log.id} style={styles.logItem}>
                  <div style={styles.logTime}>{log.timestamp}</div>
                  <div style={styles.logDetail}>👤 {log.persons} person(s) detected</div>
                </div>
              ))
            )}
          </div>
        </div>

      </div>
    </div>
  );
}

function StatCard({ label, value, color }) {
  return (
    <div style={styles.statCard}>
      <div style={{ ...styles.statValue, color }}>{value}</div>
      <div style={styles.statLabel}>{label}</div>
    </div>
  );
}

const styles = {
  container: { minHeight: "100vh", background: "#0f172a", color: "#f1f5f9", fontFamily: "Inter, sans-serif", display: "flex", flexDirection: "column" },
  header: { display: "flex", alignItems: "center", justifyContent: "space-between", padding: "16px 28px", background: "#1e293b", borderBottom: "1px solid #334155" },
  logo: { fontSize: 22, fontWeight: 700, letterSpacing: 1 },
  statusBadge: { padding: "4px 14px", borderRadius: 20, fontSize: 13, fontWeight: 600, color: "#fff" },
  body: { display: "flex", flex: 1, gap: 20, padding: 24 },
  feedSection: { flex: 2, display: "flex", flexDirection: "column", gap: 16 },
  feedBox: { position: "relative", background: "#1e293b", borderRadius: 12, border: "2px solid", overflow: "hidden", minHeight: 360, display: "flex", alignItems: "center", justifyContent: "center" },
  feed: { width: "100%", display: "block" },
  noFeed: { color: "#64748b", fontSize: 16 },
  alarmBanner: { position: "absolute", top: 0, left: 0, right: 0, background: "#dc2626", color: "#fff", textAlign: "center", padding: "10px", fontWeight: 700, fontSize: 18, letterSpacing: 2 },
  countdown: { position: "absolute", top: 10, right: 12, background: "#f97316", color: "#fff", padding: "4px 12px", borderRadius: 8, fontWeight: 700, fontSize: 14 },
  controls: { display: "flex", gap: 12 },
  btn: { flex: 1, padding: "12px 0", borderRadius: 8, border: "none", color: "#fff", fontSize: 15, fontWeight: 600, cursor: "pointer" },
  statsRow: { display: "flex", gap: 12 },
  statCard: { flex: 1, background: "#1e293b", borderRadius: 10, padding: "14px 16px", textAlign: "center" },
  statValue: { fontSize: 26, fontWeight: 700 },
  statLabel: { fontSize: 12, color: "#94a3b8", marginTop: 4 },
  logSection: { flex: 1, background: "#1e293b", borderRadius: 12, display: "flex", flexDirection: "column", overflow: "hidden" },
  logHeader: { display: "flex", justifyContent: "space-between", alignItems: "center", padding: "14px 16px", borderBottom: "1px solid #334155", fontWeight: 600, fontSize: 15 },
  refreshBtn: { background: "#334155", border: "none", color: "#94a3b8", padding: "4px 10px", borderRadius: 6, cursor: "pointer", fontSize: 13 },
  logList: { flex: 1, overflowY: "auto", padding: 12, display: "flex", flexDirection: "column", gap: 8 },
  logItem: { background: "#0f172a", borderRadius: 8, padding: "10px 14px", borderLeft: "3px solid #ef4444" },
  logTime: { fontSize: 12, color: "#94a3b8", marginBottom: 4 },
  logDetail: { fontSize: 14, fontWeight: 500 },
  noLogs: { color: "#475569", textAlign: "center", marginTop: 40 },
};