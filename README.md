# 🗺️ Campus Navigation System

> An interactive campus pathfinding web app powered by **Dijkstra's algorithm**, a real-time **SVG campus map**, and a premium dark-mode UI built with Flask.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0%2B-black?style=flat-square&logo=flask)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Features

- **⚡ Shortest Path Routing** — Dijkstra's algorithm computes the optimal walking route between any two campus locations
- **🗺️ Interactive SVG Map** — Visual campus map with color-coded nodes, animated path highlighting, and hover tooltips
- **📋 Step-by-Step Timeline** — Each route is broken down into segments with individual distance and walk-time estimates
- **📊 Live Stats Bar** — Displays total locations, connections, and walking speed
- **🎨 Glassmorphism Dark UI** — Premium dark-mode design with smooth animations and gradient accents
- **🔌 REST API** — Clean JSON endpoints for locations, map data, stats, and routing
- **📱 Responsive Layout** — Works on both desktop and mobile screens

---

## 🏛️ Campus Locations (15 Nodes)

| Location | Category | Icon |
|---|---|---|
| Main Gate | Entry | 🚪 |
| Admin Block | Administrative | 🏛️ |
| Library | Academic | 📚 |
| CSE Dept | Academic | 💻 |
| ECE Dept | Academic | 📡 |
| Mechanical Block | Academic | ⚙️ |
| Civil Block | Academic | 🏗️ |
| Hostel | Housing | 🏠 |
| Canteen | Facilities | 🍽️ |
| Parking | Facilities | 🅿️ |
| MCA Dept | Academic | 🖥️ |
| MBA Dept | Academic | 📊 |
| Sports Complex | Facilities | ⚽ |
| Medical Center | Facilities | 🏥 |
| Auditorium | Facilities | 🎭 |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip

### Installation

```bash
# 1. Clone or download the project
git clone https://github.com/your-username/Campus-Navigation-Using-GPS.git
cd Campus-Navigation-Using-GPS

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Then open your browser and go to: **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
Campus-Navigation-Using-GPS/
├── app.py               # Flask backend — graph, Dijkstra, API routes
├── requirements.txt     # Python dependencies
└── templates/
    └── index.html       # Frontend — SVG map, UI, JavaScript
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Renders the main navigation page |
| `GET` | `/api/locations` | Returns all campus locations with metadata |
| `GET` | `/api/map` | Returns full graph (nodes + edges) for map rendering |
| `GET` | `/api/stats` | Returns campus statistics |
| `POST` | `/find_path` | Finds the shortest path between two locations |

### `POST /find_path`

**Request body:**
```json
{
  "start": "Main Gate",
  "end": "Hostel"
}
```

**Response:**
```json
{
  "path": ["Main Gate", "Admin Block", "Library", "Auditorium", "Canteen", "Hostel"],
  "distance": 930,
  "time": 11.07,
  "segments": [
    { "from": "Main Gate", "to": "Admin Block", "distance": 200, "time": 2.38 },
    ...
  ]
}
```

---

## 🧠 How It Works

1. The campus is modelled as a **weighted undirected graph** where:
   - **Nodes** = campus locations
   - **Edges** = walkable paths with distances in meters

2. When a user selects a start and destination, the app calls **Dijkstra's algorithm** on the server to compute the shortest path.

3. The result is rendered on the **SVG map** with an animated glowing path and a step-by-step timeline in the sidebar.

4. Walk time is estimated using a constant walking speed of **1.4 m/s** (~5 km/h).

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Algorithm | Dijkstra's (via `heapq`) |
| Frontend | Vanilla HTML, CSS, JavaScript |
| Map | SVG (inline, dynamically rendered) |
| Fonts | Google Fonts — Inter |

---

## 📸 Screenshot

> Route from **Main Gate → Hostel** showing the animated path on the SVG campus map.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
