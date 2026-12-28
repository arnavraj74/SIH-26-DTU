// @ts-nocheck
import * as Types from './types';
import * as mock from './mock';

export class ApiClient {
  private baseUrl: string;
  public useMockApi: boolean;

  constructor(baseUrl: string = '/api/v1', useMockApi: boolean = true) {
    this.baseUrl = baseUrl;
    this.useMockApi = useMockApi;
  }

  private async fetch<T>(path: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${this.baseUrl}${path}`, options);
    if (!response.ok) {
      let errorData: Types.ErrorResponse;
      try {
        errorData = await response.json();
      } catch (e) {
        throw new Error(`API Request failed with status ${response.status}`);
      }
      throw new Error(`[${errorData.error_code}] ${errorData.message}`);
    }
    return response.json();
  }

  async getCameras(): Promise<Types.Camera[]> {
    if (this.useMockApi) return mock.mockCameras();
    return this.fetch<Types.Camera[]>('/cameras');
  }

  async createCamera(camera: Partial<Types.Camera>): Promise<Types.Camera> {
    if (this.useMockApi) return { ...mock.mockCameras()[0], ...camera } as Types.Camera;
    return this.fetch<Types.Camera>('/cameras', { method: 'POST', body: JSON.stringify(camera) });
  }

  async getCamera(cameraId: string): Promise<Types.Camera> {
    if (this.useMockApi) return mock.mockCameras().find(c => c.camera_id === cameraId) || mock.mockCameras()[0];
    return this.fetch<Types.Camera>(`/cameras/${cameraId}`);
  }

  async createStream(cameraId: string, stream: Partial<Types.Stream>): Promise<Types.Stream> {
    if (this.useMockApi) return { stream_id: crypto.randomUUID(), camera_id: cameraId, status: 'active', source_type: 'rtsp', created_at: new Date().toISOString(), updated_at: new Date().toISOString(), ...stream } as Types.Stream;
    return this.fetch<Types.Stream>(`/cameras/${cameraId}/streams`, { method: 'POST', body: JSON.stringify(stream) });
  }

  async getStreamHealth(streamId: string): Promise<Types.HealthStatus> {
    if (this.useMockApi) return mock.mockHealth()[0];
    return this.fetch<Types.HealthStatus>(`/streams/${streamId}/health`);
  }

  async getZones(): Promise<Types.Zone[]> {
    if (this.useMockApi) return mock.mockZones();
    return this.fetch<Types.Zone[]>('/zones');
  }

  async createZone(zone: Partial<Types.Zone>): Promise<Types.Zone> {
    if (this.useMockApi) return { ...mock.mockZones()[0], ...zone, zone_id: crypto.randomUUID() } as Types.Zone;
    return this.fetch<Types.Zone>('/zones', { method: 'POST', body: JSON.stringify(zone) });
  }

  async getZone(zoneId: string): Promise<Types.Zone> {
    if (this.useMockApi) return mock.mockZones().find(z => z.zone_id === zoneId) || mock.mockZones()[0];
    return this.fetch<Types.Zone>(`/zones/${zoneId}`);
  }

  async updateZone(zoneId: string, zone: Partial<Types.Zone>): Promise<Types.Zone> {
    if (this.useMockApi) return { ...mock.mockZones()[0], ...zone, zone_id: zoneId } as Types.Zone;
    return this.fetch<Types.Zone>(`/zones/${zoneId}`, { method: 'PATCH', body: JSON.stringify(zone) });
  }

  async getObservations(): Promise<Types.Observation[]> {
    if (this.useMockApi) return mock.mockObservations();
    return this.fetch<Types.Observation[]>('/observations');
  }

  async getEvents(): Promise<Types.Event[]> {
    if (this.useMockApi) return mock.mockEvents();
    return this.fetch<Types.Event[]>('/events');
  }

  async getEvent(eventId: string): Promise<Types.Event> {
    if (this.useMockApi) return mock.mockEvents().find(e => e.event_id === eventId) || mock.mockEvents()[0];
    return this.fetch<Types.Event>(`/events/${eventId}`);
  }

  async getIncidents(): Promise<Types.Incident[]> {
    if (this.useMockApi) return mock.mockIncidents();
    return this.fetch<Types.Incident[]>('/incidents');
  }

  async getIncident(incidentId: string): Promise<Types.Incident> {
    if (this.useMockApi) return mock.mockIncidents().find(i => i.incident_id === incidentId) || mock.mockIncidents()[0];
    return this.fetch<Types.Incident>(`/incidents/${incidentId}`);
  }

  async updateIncident(incidentId: string, incident: Partial<Types.Incident>): Promise<Types.Incident> {
    if (this.useMockApi) return { ...mock.mockIncidents()[0], ...incident, incident_id: incidentId } as Types.Incident;
    return this.fetch<Types.Incident>(`/incidents/${incidentId}`, { method: 'PATCH', body: JSON.stringify(incident) });
  }

  async getAlerts(): Promise<Types.Alert[]> {
    if (this.useMockApi) return mock.mockAlerts();
    return this.fetch<Types.Alert[]>('/alerts');
  }

  async acknowledgeAlert(alertId: string, ack: {acknowledged_by: string, reason: string}): Promise<Types.Alert> {
    if (this.useMockApi) return { ...mock.mockAlerts().find(a => a.alert_id === alertId) || mock.mockAlerts()[0], state: 'acknowledged', acknowledgement: { acknowledged_by: ack.acknowledged_by, reason: ack.reason, acknowledged_at: new Date().toISOString() } };
    return this.fetch<Types.Alert>(`/alerts/${alertId}/acknowledge`, { method: 'POST', body: JSON.stringify(ack) });
  }

  async getNotifications(): Promise<Types.Notification[]> {
    if (this.useMockApi) return mock.mockNotifications();
    return this.fetch<Types.Notification[]>('/notifications');
  }

  async getHealth(): Promise<Types.HealthStatus> {
    if (this.useMockApi) return mock.mockHealth()[0]; // Just return one for general endpoint if needed, or list depending on spec
    return this.fetch<Types.HealthStatus>('/health');
  }
}

export const api = new ApiClient();
