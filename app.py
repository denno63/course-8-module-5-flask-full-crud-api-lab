from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]


# Create a new event from JSON input
@app.route("/events", methods=["POST"])
def create_event():
    payload = request.get_json()
    if not payload or "title" not in payload:
        return jsonify({"error": "Request must include a title field."}), 400

    new_id = max((event.id for event in events), default=0) + 1
    new_event = Event(new_id, payload["title"])
    events.append(new_event)
    return jsonify(new_event.to_dict()), 201


# Update the title of an existing event
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    payload = request.get_json()
    if not payload or "title" not in payload:
        return jsonify({"error": "Request must include a title field."}), 400

    for event in events:
        if event.id == event_id:
            event.title = payload["title"]
            return jsonify(event.to_dict()), 200

    return jsonify({"error": "Event not found."}), 404


# Remove an event from the list
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):
    for index, event in enumerate(events):
        if event.id == event_id:
            events.pop(index)
            return "", 204

    return jsonify({"error": "Event not found."}), 404

if __name__ == "__main__":
    app.run(debug=True)
