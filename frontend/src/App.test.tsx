import { describe, it, expect } from 'vitest';
import { render, screen } from '@testing-library/react';
import React from 'react';
import { MemoryRouter } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { App } from './App';
import { CCTVPlayer } from './components/CCTVPlayer';

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: false,
    },
  },
});

const renderWithProviders = (ui: React.ReactElement) => {
  return render(
    <QueryClientProvider client={queryClient}>
      <MemoryRouter initialEntries={['/']}>
        {ui}
      </MemoryRouter>
    </QueryClientProvider>
  );
};

describe('Frontend Integration Tests', () => {
  it('renders application shell and Console navigation', async () => {
    renderWithProviders(<App />);
    expect(await screen.findByText(/BORDER INTELLIGENCE CONSOLE/i)).toBeTruthy();
  });

  it('renders VIDEO FEED NOT FOUND when no stream exists in player', () => {
    renderWithProviders(<CCTVPlayer cameraId="123" cameraName="Test Cam" streamStatus={null} />);
    expect(screen.getByText(/Video Feed Not Found/i)).toBeTruthy();
  });

  it('renders navigation links for alerts, incidents, events, zones, health', async () => {
    renderWithProviders(<App />);
    const alertsLinks = await screen.findAllByText(/Alerts/i);
    expect(alertsLinks.length).toBeGreaterThan(0);
    expect(screen.getAllByText(/Incidents/i).length).toBeGreaterThan(0);
    expect(screen.getAllByText(/Events/i).length).toBeGreaterThan(0);
    expect(screen.getAllByText(/Zones/i).length).toBeGreaterThan(0);
    expect(screen.getAllByText(/Health/i).length).toBeGreaterThan(0);
  });
});
