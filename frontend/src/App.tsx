// @ts-nocheck
import React, { useEffect } from 'react';
import { Routes, Route, Link, useLocation } from 'react-router-dom';
import { Bell } from 'lucide-react';
import { ThemeToggle } from './components/ThemeToggle';

import { CommandConsole } from './pages/CommandConsole';
import { AlertsPage } from './pages/AlertsPage';
import { IncidentsPage } from './pages/IncidentsPage';
import { EventsPage } from './pages/EventsPage';
import { NotificationsPage } from './pages/NotificationsPage';
import { ZonesPage } from './pages/ZonesPage';
import { HealthPage } from './pages/HealthPage';

function NavLink({ to, children }: { to: string, children: React.ReactNode }) {
  const location = useLocation();
  const isActive = location.pathname === to || (to !== '/' && location.pathname.startsWith(to));
  
  return (
    <Link 
      to={to} 
      className={`px-3 py-2 rounded-md text-sm font-medium transition-colors ${
        isActive 
          ? 'bg-slate-200 text-slate-900 dark:bg-slate-800 dark:text-white' 
          : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900 dark:text-slate-300 dark:hover:bg-slate-800 dark:hover:text-white'
      }`}
    >
      {children}
    </Link>
  );
}

export function App() {
  useEffect(() => {
    console.log('App initialized.');
  }, []);

  return (
    <div className="min-h-screen bg-slate-50 dark:bg-slate-950 flex flex-col font-sans transition-colors duration-200">
      <header className="sticky top-0 z-30 border-b border-slate-200 dark:border-slate-800 bg-white/80 dark:bg-slate-950/80 backdrop-blur">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center">
              <Link to="/" className="flex-shrink-0">
                <span className="font-mono font-bold text-lg tracking-tight text-slate-900 dark:text-white">
                  BORDER INTELLIGENCE CONSOLE
                </span>
              </Link>
              <nav className="hidden md:block ml-10">
                <div className="flex items-baseline space-x-2">
                  <NavLink to="/">Console</NavLink>
                  <NavLink to="/alerts">Alerts</NavLink>
                  <NavLink to="/incidents">Incidents</NavLink>
                  <NavLink to="/events">Events</NavLink>
                  <NavLink to="/zones">Zones</NavLink>
                  <NavLink to="/health">Health</NavLink>
                </div>
              </nav>
            </div>
            
            <div className="flex items-center gap-4">
              <div className="flex items-center gap-2">
                <div className="w-2 h-2 rounded-full bg-green-500 shadow-[0_0_8px_rgba(34,197,94,0.6)]" title="All Systems Healthy"></div>
                <span className="text-xs text-slate-500 hidden sm:inline-block">System Nominal</span>
              </div>
              <Link to="/notifications" className="p-2 text-slate-500 hover:text-slate-700 dark:text-slate-400 dark:hover:text-slate-200 relative">
                <Bell size={20} />
                <span className="absolute top-1.5 right-1.5 w-2 h-2 rounded-full bg-red-500"></span>
              </Link>
              <ThemeToggle />
            </div>
          </div>
        </div>
      </header>

      <main className="flex-1 max-w-7xl w-full mx-auto sm:px-6 lg:px-8">
        <Routes>
          <Route path="/" element={<CommandConsole />} />
          <Route path="/alerts" element={<AlertsPage />} />
          <Route path="/incidents" element={<IncidentsPage />} />
          <Route path="/events" element={<EventsPage />} />
          <Route path="/notifications" element={<NotificationsPage />} />
          <Route path="/zones" element={<ZonesPage />} />
          <Route path="/health" element={<HealthPage />} />
        </Routes>
      </main>
    </div>
  );
}
