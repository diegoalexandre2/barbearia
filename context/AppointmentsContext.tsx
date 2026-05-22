import React, { createContext, useContext, useMemo, useState } from 'react';

import type { Barber, Service } from '@/data/mock';

export type Appointment = {
  id: string;
  service: Service;
  barber: Barber;
  date: string;
  time: string;
  clientName: string;
  createdAt: string;
};

type BookingDraft = {
  service?: Service;
  barber?: Barber;
  date?: Date;
  time?: string;
  clientName?: string;
};

type AppointmentsContextValue = {
  appointments: Appointment[];
  draft: BookingDraft;
  setDraft: (patch: Partial<BookingDraft>) => void;
  clearDraft: () => void;
  confirmBooking: (override?: Partial<BookingDraft>) => Appointment | null;
  cancelAppointment: (id: string) => void;
};

const AppointmentsContext = createContext<AppointmentsContextValue | null>(null);

export function AppointmentsProvider({ children }: { children: React.ReactNode }) {
  const [appointments, setAppointments] = useState<Appointment[]>([]);
  const [draft, setDraftState] = useState<BookingDraft>({});

  const value = useMemo<AppointmentsContextValue>(
    () => ({
      appointments,
      draft,
      setDraft: (patch) => setDraftState((prev) => ({ ...prev, ...patch })),
      clearDraft: () => setDraftState({}),
      confirmBooking: (override) => {
        const { service, barber, date, time, clientName } = { ...draft, ...override };
        if (!service || !barber || !date || !time || !clientName?.trim()) return null;
        const appointment: Appointment = {
          id: `${Date.now()}`,
          service,
          barber,
          date: date.toISOString(),
          time,
          clientName: clientName.trim(),
          createdAt: new Date().toISOString(),
        };
        setAppointments((prev) => [appointment, ...prev]);
        setDraftState({});
        return appointment;
      },
      cancelAppointment: (id) =>
        setAppointments((prev) => prev.filter((a) => a.id !== id)),
    }),
    [appointments, draft],
  );

  return (
    <AppointmentsContext.Provider value={value}>{children}</AppointmentsContext.Provider>
  );
}

export function useAppointments() {
  const ctx = useContext(AppointmentsContext);
  if (!ctx) throw new Error('useAppointments must be used within AppointmentsProvider');
  return ctx;
}
