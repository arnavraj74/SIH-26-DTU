// @ts-nocheck
import { mockAlerts, mockNotifications } from './mock';

export interface SurveillanceEvent {
  type: string;
  payload: unknown;
  timestamp: string;
}

export interface EventSource {
  subscribe(handler: (event: SurveillanceEvent) => void): () => void;
  connect(): void;
  disconnect(): void;
}

class MockEventSourceImpl implements EventSource {
  private handlers: ((event: SurveillanceEvent) => void)[] = [];
  private intervalId: ReturnType<typeof setInterval> | null = null;

  subscribe(handler: (event: SurveillanceEvent) => void): () => void {
    this.handlers.push(handler);
    return () => {
      this.handlers = this.handlers.filter(h => h !== handler);
    };
  }

  connect(): void {
    if (this.intervalId) return;
    this.intervalId = setInterval(() => {
      const isAlert = Math.random() > 0.5;
      const event: SurveillanceEvent = {
        type: isAlert ? 'alert.created' : 'notification.sent',
        payload: isAlert ? mockAlerts()[0] : mockNotifications()[0],
        timestamp: new Date().toISOString()
      };
      this.handlers.forEach(h => h(event));
    }, 8000 + Math.random() * 7000); // 8-15 seconds
  }

  disconnect(): void {
    if (this.intervalId) {
      clearInterval(this.intervalId);
      this.intervalId = null;
    }
  }
}

export function createEventSource(mode: 'mock' | 'websocket' | 'sse'): EventSource {
  if (mode === 'mock') {
    return new MockEventSourceImpl();
  }
  
  // Future implementation for websocket/sse
  throw new Error(`EventSource mode '${mode}' not implemented yet.`);
}
