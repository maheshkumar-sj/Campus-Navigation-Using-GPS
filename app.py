import heapq
from typing import Dict, List, Tuple, Optional
from flask import Flask, render_template, request, jsonify

# -------- CONSTANTS --------
WALKING_SPEED_MS = 1.4   # meters per second
SECONDS_PER_MINUTE = 60

# -------- CAMPUS LOCATION METADATA --------
# Each location has: coordinates (x,y) for SVG map, category, emoji icon, description
LOCATION_META: Dict[str, dict] = {
    "Main Gate":         {"x": 80,  "y": 480, "category": "Entry",          "icon": "🚪", "desc": "Main entrance to the campus"},
    "Admin Block":       {"x": 240, "y": 480, "category": "Administrative",  "icon": "🏛️", "desc": "Administrative offices & principal"},
    "Library":           {"x": 400, "y": 370, "category": "Academic",        "icon": "📚", "desc": "Central library with e-resources"},
    "CSE Dept":          {"x": 560, "y": 260, "category": "Academic",        "icon": "💻", "desc": "Computer Science & Engineering"},
    "ECE Dept":          {"x": 720, "y": 260, "category": "Academic",        "icon": "📡", "desc": "Electronics & Communication Engg"},
    "Mechanical Block":  {"x": 880, "y": 370, "category": "Academic",        "icon": "⚙️", "desc": "Mechanical Engineering Department"},
    "Civil Block":       {"x": 880, "y": 520, "category": "Academic",        "icon": "🏗️", "desc": "Civil Engineering Department"},
    "Hostel":            {"x": 720, "y": 640, "category": "Housing",         "icon": "🏠", "desc": "Student residential hostel"},
    "Canteen":           {"x": 560, "y": 640, "category": "Facilities",      "icon": "🍽️", "desc": "Campus food court & canteen"},
    "Parking":           {"x": 80,  "y": 320, "category": "Facilities",      "icon": "🅿️", "desc": "Vehicle parking area"},
    "MCA Dept":          {"x": 400, "y": 520, "category": "Academic",        "icon": "🖥️", "desc": "Master of Computer Applications"},
    "MBA Dept":          {"x": 240, "y": 350, "category": "Academic",        "icon": "📊", "desc": "Master of Business Administration"},
    "Sports Complex":    {"x": 720, "y": 480, "category": "Facilities",      "icon": "⚽", "desc": "Indoor & outdoor sports facilities"},
    "Medical Center":    {"x": 400, "y": 180, "category": "Facilities",      "icon": "🏥", "desc": "Campus health & medical center"},
    "Auditorium":        {"x": 560, "y": 450, "category": "Facilities",      "icon": "🎭", "desc": "Main auditorium for events"},
}

# -------- CAMPUS MAP GRAPH --------
campus: Dict[str, Dict[str, int]] = {
    "Main Gate":        {"Admin Block": 200, "Parking": 100},
    "Admin Block":      {"Main Gate": 200, "Library": 150, "MBA Dept": 250},
    "Library":          {"Admin Block": 150, "CSE Dept": 100, "MCA Dept": 180, "Medical Center": 200, "Auditorium": 170},
    "CSE Dept":         {"Library": 100, "ECE Dept": 120, "Medical Center": 180, "Auditorium": 130},
    "ECE Dept":         {"CSE Dept": 120, "Mechanical Block": 200, "Sports Complex": 220},
    "Mechanical Block": {"ECE Dept": 200, "Civil Block": 180},
    "Civil Block":      {"Mechanical Block": 180, "Hostel": 300, "Sports Complex": 200},
    "Hostel":           {"Civil Block": 300, "Canteen": 150, "Sports Complex": 180},
    "Canteen":          {"Hostel": 150, "Auditorium": 160, "MCA Dept": 140},
    "Parking":          {"Main Gate": 100, "MBA Dept": 200},
    "MCA Dept":         {"Library": 180, "MBA Dept": 120, "Canteen": 140, "Auditorium": 110},
    "MBA Dept":         {"Admin Block": 250, "MCA Dept": 120, "Parking": 200},
    "Sports Complex":   {"ECE Dept": 220, "Civil Block": 200, "Hostel": 180, "Auditorium": 150},
    "Medical Center":   {"Library": 200, "CSE Dept": 180},
    "Auditorium":       {"Library": 170, "CSE Dept": 130, "MCA Dept": 110, "Canteen": 160, "Sports Complex": 150},
}

# -------- DIJKSTRA ALGORITHM --------
def dijkstra(
    graph: Dict[str, Dict[str, int]],
    start: str,
    end: str
) -> Tuple[Optional[List[str]], float]:
    """
    Find shortest path between two locations using Dijkstra's algorithm.
    Returns (path, total_distance) or (None, inf) if no path exists.
    """
    pq: List[Tuple[float, str, List[str]]] = [(0, start, [])]
    visited: set = set()

    while pq:
        dist, current, path = heapq.heappop(pq)
        if current in visited:
            continue
        path = path + [current]
        visited.add(current)
        if current == end:
            return path, dist
        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                heapq.heappush(pq, (dist + weight, neighbor, path))

    return None, float('inf')


def build_segment_details(path: List[str]) -> List[dict]:
    """Build per-segment distance and time details for a path."""
    segments = []
    for i in range(len(path) - 1):
        src, dst = path[i], path[i + 1]
        dist = campus[src][dst]
        t = round((dist / WALKING_SPEED_MS) / SECONDS_PER_MINUTE, 2)
        segments.append({"from": src, "to": dst, "distance": dist, "time": t})
    return segments


# -------- FLASK APP --------
app = Flask(__name__)


@app.route('/')
def home() -> str:
    """Render the main navigation page."""
    return render_template('index.html')


@app.route('/api/locations')
def api_locations():
    """Return all campus locations with metadata."""
    locations = []
    for name, meta in LOCATION_META.items():
        locations.append({
            "name": name,
            "x": meta["x"],
            "y": meta["y"],
            "category": meta["category"],
            "icon": meta["icon"],
            "desc": meta["desc"],
        })
    return jsonify(locations)


@app.route('/api/map')
def api_map():
    """Return the full campus graph (nodes + edges) for map rendering."""
    edges = []
    seen = set()
    for src, neighbors in campus.items():
        for dst, dist in neighbors.items():
            key = tuple(sorted([src, dst]))
            if key not in seen:
                seen.add(key)
                edges.append({"from": src, "to": dst, "distance": dist})
    return jsonify({
        "nodes": list(LOCATION_META.keys()),
        "edges": edges,
        "meta": LOCATION_META,
    })


@app.route('/api/stats')
def api_stats():
    """Return campus graph statistics."""
    edge_count = sum(len(v) for v in campus.values()) // 2
    categories = {}
    for meta in LOCATION_META.values():
        cat = meta["category"]
        categories[cat] = categories.get(cat, 0) + 1
    return jsonify({
        "total_locations": len(campus),
        "total_edges": edge_count,
        "categories": categories,
        "walking_speed_ms": WALKING_SPEED_MS,
    })


@app.route('/find_path', methods=['POST'])
def find_path():
    """
    Find shortest path between two campus locations.
    Returns JSON with path, distance, time, and per-segment details.
    """
    try:
        data = request.json
        if not data or 'start' not in data or 'end' not in data:
            return jsonify({"error": "Missing start or end location"}), 400

        start = data['start'].strip()
        end = data['end'].strip()

        if start not in campus:
            return jsonify({"error": f"'{start}' is not a valid location"}), 400
        if end not in campus:
            return jsonify({"error": f"'{end}' is not a valid location"}), 400
        if start == end:
            return jsonify({"error": "Start and end locations cannot be the same"}), 400

        path, distance = dijkstra(campus, start, end)

        if path is None:
            return jsonify({"error": "No route found between these locations"}), 404

        time_min = round((distance / WALKING_SPEED_MS) / SECONDS_PER_MINUTE, 2)
        segments = build_segment_details(path)

        return jsonify({
            "path": path,
            "distance": int(distance),
            "time": time_min,
            "segments": segments,
        })

    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500


# -------- RUN APP --------
if __name__ == "__main__":
    app.run(debug=True)