import yaml
import os

def create_yaml(filename, paths_dict):
    with open(f"contracts/openapi/{filename}.yaml", "w") as f:
        yaml.dump({"paths": paths_dict}, f, sort_keys=False)

def get_ref(entity):
    return {"$ref": f"../schemas/{entity}.json"}

def error_responses():
    return {
        "400": {"description": "Malformed payload", "content": {"application/json": {"schema": get_ref("error_response")}}},
        "401": {"description": "Unauthenticated", "content": {"application/json": {"schema": get_ref("error_response")}}},
        "403": {"description": "Unauthorized", "content": {"application/json": {"schema": get_ref("error_response")}}},
        "404": {"description": "Resource not found", "content": {"application/json": {"schema": get_ref("error_response")}}},
        "500": {"description": "Unexpected internal error", "content": {"application/json": {"schema": get_ref("error_response")}}}
    }

# cameras.yaml
create_yaml("cameras", {
    "/api/v1/cameras": {
        "get": {
            "summary": "List cameras",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("camera")}}}}, **error_responses()}
        },
        "post": {
            "summary": "Create camera",
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("camera")}}},
            "responses": {"201": {"description": "Created", "content": {"application/json": {"schema": get_ref("camera")}}}, **error_responses()}
        }
    },
    "/api/v1/cameras/{camera_id}": {
        "get": {
            "summary": "Get camera",
            "parameters": [{"name": "camera_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("camera")}}}, **error_responses()}
        }
    },
    "/api/v1/cameras/{camera_id}/streams": {
        "post": {
            "summary": "Create stream",
            "parameters": [{"name": "camera_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("stream")}}},
            "responses": {"201": {"description": "Created", "content": {"application/json": {"schema": get_ref("stream")}}}, **error_responses()}
        }
    }
})

# streams.yaml
create_yaml("streams", {
    "/api/v1/streams/{stream_id}/health": {
        "get": {
            "summary": "Get stream health",
            "parameters": [{"name": "stream_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("health_status")}}}, **error_responses()}
        }
    }
})

# zones.yaml
create_yaml("zones", {
    "/api/v1/zones": {
        "get": {
            "summary": "List zones",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("zone")}}}}, **error_responses()}
        },
        "post": {
            "summary": "Create zone",
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("zone")}}},
            "responses": {"201": {"description": "Created", "content": {"application/json": {"schema": get_ref("zone")}}}, **error_responses()}
        }
    },
    "/api/v1/zones/{zone_id}": {
        "get": {
            "summary": "Get zone",
            "parameters": [{"name": "zone_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("zone")}}}, **error_responses()}
        },
        "patch": {
            "summary": "Update zone",
            "parameters": [{"name": "zone_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("zone")}}},
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("zone")}}}, **error_responses()}
        }
    }
})

# observations.yaml
create_yaml("observations", {
    "/api/v1/observations": {
        "get": {
            "summary": "List observations",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("observation")}}}}, **error_responses()}
        }
    }
})

# events.yaml
create_yaml("events", {
    "/api/v1/events": {
        "get": {
            "summary": "List events",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("event")}}}}, **error_responses()}
        }
    },
    "/api/v1/events/{event_id}": {
        "get": {
            "summary": "Get event",
            "parameters": [{"name": "event_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("event")}}}, **error_responses()}
        }
    }
})

# incidents.yaml
create_yaml("incidents", {
    "/api/v1/incidents": {
        "get": {
            "summary": "List incidents",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("incident")}}}}, **error_responses()}
        }
    },
    "/api/v1/incidents/{incident_id}": {
        "get": {
            "summary": "Get incident",
            "parameters": [{"name": "incident_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("incident")}}}, **error_responses()}
        },
        "patch": {
            "summary": "Update incident",
            "parameters": [{"name": "incident_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("incident")}}},
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("incident")}}}, **error_responses()}
        }
    }
})

# alerts.yaml
create_yaml("alerts", {
    "/api/v1/alerts": {
        "get": {
            "summary": "List alerts",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("alert")}}}}, **error_responses()}
        }
    },
    "/api/v1/alerts/{alert_id}/acknowledgements": {
        "post": {
            "summary": "Acknowledge alert",
            "parameters": [{"name": "alert_id", "in": "path", "required": True, "schema": {"type": "string"}}],
            "requestBody": {"required": True, "content": {"application/json": {"schema": get_ref("alert")}}},
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("alert")}}}, **error_responses()}
        }
    }
})

# notifications.yaml
create_yaml("notifications", {
    "/api/v1/notifications": {
        "get": {
            "summary": "List notifications",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": {"type": "array", "items": get_ref("notification")}}}}, **error_responses()}
        }
    }
})

# services.yaml
create_yaml("services", {
    "/api/v1/health": {
        "get": {
            "summary": "Get service health",
            "responses": {"200": {"description": "OK", "content": {"application/json": {"schema": get_ref("health_status")}}}, **error_responses()}
        }
    }
})

# Create sih-platform-v1.yaml
root = {
    "openapi": "3.1.0",
    "info": {
        "title": "SIH Platform API",
        "version": "1.0.0"
    },
    "paths": {
        "/api/v1/cameras": {"$ref": "./cameras.yaml#/paths/~1api~1v1~1cameras"},
        "/api/v1/cameras/{camera_id}": {"$ref": "./cameras.yaml#/paths/~1api~1v1~1cameras~1{camera_id}"},
        "/api/v1/cameras/{camera_id}/streams": {"$ref": "./cameras.yaml#/paths/~1api~1v1~1cameras~1{camera_id}~1streams"},
        "/api/v1/streams/{stream_id}/health": {"$ref": "./streams.yaml#/paths/~1api~1v1~1streams~1{stream_id}~1health"},
        "/api/v1/zones": {"$ref": "./zones.yaml#/paths/~1api~1v1~1zones"},
        "/api/v1/zones/{zone_id}": {"$ref": "./zones.yaml#/paths/~1api~1v1~1zones~1{zone_id}"},
        "/api/v1/observations": {"$ref": "./observations.yaml#/paths/~1api~1v1~1observations"},
        "/api/v1/events": {"$ref": "./events.yaml#/paths/~1api~1v1~1events"},
        "/api/v1/events/{event_id}": {"$ref": "./events.yaml#/paths/~1api~1v1~1events~1{event_id}"},
        "/api/v1/incidents": {"$ref": "./incidents.yaml#/paths/~1api~1v1~1incidents"},
        "/api/v1/incidents/{incident_id}": {"$ref": "./incidents.yaml#/paths/~1api~1v1~1incidents~1{incident_id}"},
        "/api/v1/alerts": {"$ref": "./alerts.yaml#/paths/~1api~1v1~1alerts"},
        "/api/v1/alerts/{alert_id}/acknowledgements": {"$ref": "./alerts.yaml#/paths/~1api~1v1~1alerts~1{alert_id}~1acknowledgements"},
        "/api/v1/notifications": {"$ref": "./notifications.yaml#/paths/~1api~1v1~1notifications"},
        "/api/v1/health": {"$ref": "./services.yaml#/paths/~1api~1v1~1health"}
    }
}
with open("contracts/openapi/sih-platform-v1.yaml", "w") as f:
    yaml.dump(root, f, sort_keys=False)
