// @ts-nocheck
import React from 'react';
import { useAlertStore, Alert } from '../stores/alertStore';

interface AlertStripProps {
  onAlertClick: (alert: Alert) => void;
}

export const AlertStrip: React.FC<AlertStripProps> = ({ onAlertClick }) => {
  const { alerts } = useAlertStore();
  
  const recentHighPriority = alerts
    .filter(a => a.priority === 'critical' || a.priority === 'high')
    .sort((a, b) => new Date(b.created_at).getTime() - new Date(a.created_at).getTime())
    .slice(0, 5);

  const getPriorityColors = (priority: string) => {
    switch(priority) {
      case 'critical': return 'bg-red-500/20 text-red-400 border-red-500/50';
      case 'high': return 'bg-amber-500/20 text-amber-400 border-amber-500/50';
      case 'medium': return 'bg-blue-500/20 text-blue-400 border-blue-500/50';
      default: return 'bg-slate-500/20 text-slate-400 border-slate-500/50';
    }
  };

  return (
    <div className="w-full h-12 bg-slate-950 border-t border-slate-800 flex items-center px-4 gap-4 overflow-x-auto">
      {recentHighPriority.length === 0 ? (
        <div className="flex items-center gap-2 text-slate-500 text-xs font-bold tracking-widest uppercase opacity-70">
          <span className="w-2 h-2 rounded-full bg-emerald-500/50 shadow-[0_0_8px_rgba(16,185,129,0.5)]"></span>
          NORMAL OPERATIONS
        </div>
      ) : (
        <div className="flex items-center gap-3 w-full animate-in fade-in slide-in-from-bottom-2">
          <span className="text-[10px] text-slate-500 font-bold uppercase tracking-widest shrink-0">Recent Alerts</span>
          {recentHighPriority.map(alert => (
            <button
              key={alert.alert_id}
              onClick={() => onAlertClick(alert)}
              className={`flex items-center gap-3 px-3 py-1.5 rounded border text-xs font-mono shrink-0 transition-all hover:brightness-125 ${getPriorityColors(alert.priority)}`}
            >
              <span className="font-bold uppercase tracking-wider">{alert.priority}</span>
              <span className="w-px h-3 bg-current opacity-30"></span>
              <span className="truncate max-w-[200px]">{alert.message}</span>
              {alert.subject?.entity_id && (
                <>
                  <span className="w-px h-3 bg-current opacity-30"></span>
                  <span className="opacity-75">{alert.subject?.entity_id}</span>
                </>
              )}
              <span className="opacity-50 ml-1">
                {new Date(alert.created_at).toLocaleTimeString([], { hour12: false, hour: '2-digit', minute: '2-digit', second: '2-digit' })}
              </span>
            </button>
          ))}
        </div>
      )}
    </div>
  );
};
