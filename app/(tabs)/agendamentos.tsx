import { Alert, Pressable, StyleSheet, Text, View } from 'react-native';
import { router } from 'expo-router';

import { Screen } from '@/components/Screen';
import Colors from '@/constants/Colors';
import { useAppointments } from '@/context/AppointmentsContext';
import { formatDateLabel, formatPrice } from '@/data/mock';
import { useColorScheme } from '@/components/useColorScheme';

export default function AgendamentosScreen() {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];
  const { appointments, cancelAppointment } = useAppointments();

  if (appointments.length === 0) {
    return (
      <Screen>
        <Text style={[styles.title, { color: colors.text }]}>Meus horarios</Text>
        <View style={[styles.empty, { backgroundColor: colors.card, borderColor: colors.border }]}>
          <Text style={[styles.emptyTitle, { color: colors.text }]}>Nenhum agendamento</Text>
          <Text style={[styles.emptyText, { color: colors.textSecondary }]}>Quando voce agendar, seus horarios aparecerao aqui.</Text>
          <Pressable style={[styles.emptyBtn, { backgroundColor: colors.accent }]} onPress={() => router.push('/(tabs)/agendar')}>
            <Text style={styles.emptyBtnText}>Fazer agendamento</Text>
          </Pressable>
        </View>
      </Screen>
    );
  }

  return (
    <Screen scroll>
      <Text style={[styles.title, { color: colors.text }]}>Meus horarios</Text>
      <Text style={[styles.subtitle, { color: colors.textSecondary }]}>{appointments.length} agendamento{appointments.length > 1 ? 's' : ''}</Text>
      {appointments.map((a) => (
        <View key={a.id} style={[styles.card, { backgroundColor: colors.card, borderColor: colors.border }]}>
          <Text style={[styles.service, { color: colors.text }]}>{a.service.name}</Text>
          <Text style={{ color: colors.accent, fontWeight: '700', marginBottom: 8 }}>{formatPrice(a.service.price)}</Text>
          <InfoLine colors={colors} label="Data" value={formatDateLabel(new Date(a.date))} />
          <InfoLine colors={colors} label="Horario" value={a.time} />
          <InfoLine colors={colors} label="Profissional" value={a.barber.name} />
          <InfoLine colors={colors} label="Cliente" value={a.clientName} />
          <Pressable onPress={() => Alert.alert('Cancelar agendamento?', 'Esta acao nao pode ser desfeita.', [{ text: 'Nao', style: 'cancel' }, { text: 'Sim, cancelar', style: 'destructive', onPress: () => cancelAppointment(a.id) }])} style={[styles.cancelBtn, { borderColor: colors.danger }]}>
            <Text style={{ color: colors.danger, fontWeight: '600' }}>Cancelar</Text>
          </Pressable>
        </View>
      ))}
    </Screen>
  );
}

function InfoLine({ label, value, colors }: { label: string; value: string; colors: (typeof Colors)['dark'] }) {
  return (
    <View style={styles.infoRow}>
      <Text style={{ color: colors.textSecondary, width: 100 }}>{label}</Text>
      <Text style={{ color: colors.text, flex: 1, fontWeight: '500' }}>{value}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  title: { fontSize: 26, fontWeight: '800', marginBottom: 6 },
  subtitle: { fontSize: 15, marginBottom: 20 },
  empty: { flex: 1, marginTop: 24, borderRadius: 16, borderWidth: 1, padding: 24, alignItems: 'center', justifyContent: 'center' },
  emptyTitle: { fontSize: 18, fontWeight: '700', marginBottom: 8 },
  emptyText: { fontSize: 15, textAlign: 'center', lineHeight: 22, marginBottom: 20 },
  emptyBtn: { paddingHorizontal: 24, paddingVertical: 12, borderRadius: 10 },
  emptyBtnText: { color: '#121212', fontWeight: '700', fontSize: 15 },
  card: { borderRadius: 14, borderWidth: 1, padding: 16, marginBottom: 14 },
  service: { fontSize: 18, fontWeight: '700', marginBottom: 4 },
  infoRow: { flexDirection: 'row', marginBottom: 6 },
  cancelBtn: { marginTop: 14, borderWidth: 1.5, borderRadius: 10, paddingVertical: 10, alignItems: 'center' },
});
