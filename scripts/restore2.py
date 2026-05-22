import os
ROOT = r"C:\Users\Desenvolvimento\.cursor\projects\C-Users-DESENV-1-AppData-Local-Temp-f2c6ae50-4460-4db9-9826-d8b39dd75a5e\barbearia-app"

def w(rel, content):
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")
    print("wrote", rel)

w("data/mock.ts", r"""
export type Service = {
  id: string;
  name: string;
  description: string;
  price: number;
  durationMinutes: number;
  icon: string;
};

export type Barber = {
  id: string;
  name: string;
  specialty: string;
};

export const SHOP = {
  name: 'Barbearia Estilo',
  tagline: 'Corte, barba e atendimento premium',
  address: 'Rua das Flores, 120 - Centro',
  phone: '(11) 99999-0000',
  hours: 'Seg-Sab: 9h as 20h',
  rating: 4.9,
  reviews: 128,
};

export const SERVICES: Service[] = [
  { id: '1', name: 'Corte masculino', description: 'Corte na tesoura ou maquina, finalizacao com pomada.', price: 45, durationMinutes: 40, icon: 'scissors' },
  { id: '2', name: 'Barba completa', description: 'Toalha quente, navalha e hidratacao.', price: 35, durationMinutes: 30, icon: 'mustache' },
  { id: '3', name: 'Corte + barba', description: 'Combo completo com desconto.', price: 70, durationMinutes: 60, icon: 'star' },
  { id: '4', name: 'Sobrancelha', description: 'Design e alinhamento.', price: 20, durationMinutes: 15, icon: 'eye' },
  { id: '5', name: 'Pigmentacao', description: 'Cobertura de falhas no cabelo ou barba.', price: 55, durationMinutes: 45, icon: 'paintbrush' },
];

export const BARBERS: Barber[] = [
  { id: '1', name: 'Carlos Silva', specialty: 'Degrade e navalha' },
  { id: '2', name: 'Rafael Mendes', specialty: 'Cortes classicos' },
  { id: '3', name: 'Joao Pedro', specialty: 'Barba e skincare' },
];

export const TIME_SLOTS = [
  '09:00', '09:30', '10:00', '10:30', '11:00', '11:30',
  '14:00', '14:30', '15:00', '15:30', '16:00', '16:30',
  '17:00', '17:30', '18:00', '18:30', '19:00',
];

export function formatPrice(value: number) {
  return value.toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
}

export function getNextDays(count = 14): Date[] {
  const days: Date[] = [];
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  for (let i = 0; i < count; i++) {
    const d = new Date(today);
    d.setDate(today.getDate() + i);
    if (d.getDay() !== 0) days.push(d);
  }
  return days;
}

export function formatDateLabel(date: Date): string {
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  const target = new Date(date);
  target.setHours(0, 0, 0, 0);
  const diff = (target.getTime() - today.getTime()) / (1000 * 60 * 60 * 24);
  const weekday = date.toLocaleDateString('pt-BR', { weekday: 'short' });
  const dayMonth = date.toLocaleDateString('pt-BR', { day: '2-digit', month: 'short' });
  if (diff === 0) return `Hoje - ${dayMonth}`;
  if (diff === 1) return `Amanha - ${dayMonth}`;
  return `${weekday} - ${dayMonth}`;
}
""")

w("context/AppointmentsContext.tsx", r"""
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
""")

w("components/Screen.tsx", r"""
import { ScrollView, StyleSheet, View, type ViewProps } from 'react-native';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

import Colors from '@/constants/Colors';
import { useColorScheme } from '@/components/useColorScheme';

type ScreenProps = ViewProps & {
  scroll?: boolean;
  padded?: boolean;
};

export function Screen({ scroll, padded = true, style, children, ...rest }: ScreenProps) {
  const insets = useSafeAreaInsets();
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];

  const content = (
    <View
      style={[
        styles.inner,
        padded && styles.padded,
        { paddingBottom: Math.max(insets.bottom, 16) + 80 },
        style,
      ]}
      {...rest}>
      {children}
    </View>
  );

  return (
    <View style={[styles.root, { backgroundColor: colors.background }]}>
      {scroll ? (
        <ScrollView
          showsVerticalScrollIndicator={false}
          contentContainerStyle={{ paddingTop: insets.top > 0 ? 8 : 16 }}>
          {content}
        </ScrollView>
      ) : (
        <View style={{ flex: 1, paddingTop: insets.top > 0 ? 8 : 16 }}>{content}</View>
      )}
    </View>
  );
}

const styles = StyleSheet.create({
  root: { flex: 1 },
  inner: { flexGrow: 1 },
  padded: { paddingHorizontal: 20 },
});
""")

w("components/Card.tsx", r"""
import { Pressable, StyleSheet, type PressableProps } from 'react-native';

import Colors from '@/constants/Colors';
import { useColorScheme } from '@/components/useColorScheme';

type CardProps = PressableProps & {
  selected?: boolean;
};

export function Card({ selected, style, children, ...rest }: CardProps) {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];

  return (
    <Pressable
      style={({ pressed }) => [
        styles.card,
        {
          backgroundColor: colors.card,
          borderColor: selected ? colors.accent : colors.border,
          borderWidth: selected ? 2 : 1,
          opacity: pressed && rest.onPress ? 0.92 : 1,
        },
        style,
      ]}
      {...rest}>
      {children}
    </Pressable>
  );
}

const styles = StyleSheet.create({
  card: {
    borderRadius: 14,
    padding: 16,
    marginBottom: 12,
  },
});
""")