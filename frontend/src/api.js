// Single source of truth for the backend URL.
// In production the host injects REACT_APP_API_URL at build time; with no env var
// set we fall back to the machine serving the page on port 5000, which keeps the
// existing "npm start + python app.py" local/LAN workflow working unchanged.
export const API_BASE =
  process.env.REACT_APP_API_URL || `http://${window.location.hostname}:5000`;
