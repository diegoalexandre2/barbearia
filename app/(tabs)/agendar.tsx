import { useState } from 'react';
import { Alert, Pressable, StyleSheet, Text, TextInput, View } from 'react-native';
import { router } from 'expo-router';

import { Card } from '@/components/Card';
import { Screen } from '@/components/Screen';
import Colors from '@/constants/Colors';
import { useAppointments } from '@/context/AppointmentsContext';
import { BARBERS, SERVICES, TIME_SLOTS, formatDateLabel, formatPrice, getNextDays } from '@/data/mock';
import { useColorScheme } from '@/components/useColorScheme';

const DAYS = getNextDays(14);

export default function AgendarScreen() {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];
  const { draft, setDraft, confirmBooking } = useAppointments();
  const [name, setName] = useState(draft.clientName ?? '');
  const canConfirm = draft.service && draft.barber && draft.date && draft.time && name.trim().length >= 2;

  function handleConfirm() {
    const result = confirmBooking({ clientName: name });
    if (!result) {
      Alert.alert('Campos incompletos', 'Preencha servico, profissional, data, horario e seu nome.');
      return;
    }
    Alert.alert(
      'Agendamento confirmado!',
      `${result.service.name}\n${formatDateLabel(new Date(result.date))} as ${result.time}\nCom ${result.barber.name}`,
      [{ text: 'Ver meus horarios', onPress: () => router.push('/(tabs)/agendamentos') }],
    );
  }

  return (
    <Screen scroll>
      <Text style={[styles.title, { color: colors.text }]}>Agendar</Text>
      <Text style={[styles.subtitle, { color: colors.textSecondary }]}>Monte seu atendimento passo a passo.</Text>

      <Text style={[styles.section, { color: colors.text }]}>1. Servico</Text>
      {SERVICES.map((s) => (
        <Card key={s.id} selected={draft.service?.id === s.id} onPress={() => setDraft({ service: s })}>
          <Text style={[styles.itemTitle, { color: colors.text }]}>{s.name}</Text>
          <Text style={{ color: colors.textSecondary }}>{formatPrice(s.price)} - {s.durationMinutes} min</Text>
        </Card>
      ))}

      <Text style={[styles.section, { color: colors.text }]}>2. Profissional</Text>
      {BARBERS.map((b) => (
        <Card key={b.id} selected={draft.barber?.id === b.id} onPress={() => setDraft({ barber: b })}>
          <Text style={[styles.itemTitle, { color: colors.text }]}>{b.name}</Text>
          <Text style={{ color: colors.textSecondary }}>{b.specialty}</Text>
        </Card>
      ))}

      <Text style={[styles.section, { color: colors.text }]}>3. Data</Text>
      <View style={styles.chipRow}>
        {DAYS.map((day) => {
          const selected = draft.date?.toDateString() === day.toDateString();
          return (
            <Pressable key={day.toISOString()} onPress={() => setDraft({ date: day })} style={[styles.chip, { backgroundColor: selected ? colors.accent : colors.card, borderColor: selected ? colors.accent : colors.border }]}>
              <Text style={{ color: selected ? '#121212' : colors.text, fontSize: 13, fontWeight: '600' }}>{formatDateLabel(day)}</Text>
            </Pressable>
          );
        })}
      </View>

      <Text style={[styles.section, { color: colors.text }]}>4. Horario</Text>
      <View style={styles.chipRow}>
        {TIME_SLOTS.map((slot) => {
          const selected = draft.time === slot;
          return (
            <Pressable key={slot} onPress={() => setDraft({ time: slot })} style={[styles.timeChip, { backgroundColor: selected ? colors.accent : colors.card, borderColor: selected ? colors.accent : colors.border }]}>
              <Text style={{ color: selected ? '#121212' : colors.text, fontWeight: '600' }}>{slot}</Text>
            </Pressable>
          );
        })}
      </View>

      <Text style={[styles.section, { color: colors.text }]}>5. Seu nome</Text>
      <TextInput value={name} onChangeText={setName} placeholder="Como podemos te chamar?" placeholderTextColor={colors.textSecondary} style={[styles.input, { color: colors.text, backgroundColor: colors.card, borderColor: colors.border }]} onBlur={() => setDraft({ clientName: name })} />

      <Pressable disabled={!canConfirm} onPress={handleConfirm} style={[styles.confirm, { backgroundColor: canConfirm ? colors.accent : colors.border, opacity: canConfirm ? 1 : 0.6 }]}>
        <Text style={styles.confirmText}>Confirmar agendamento</Text>
      </Pressable>
    </Screen>
  );
}

const styles = StyleSheet.create({
  title: { fontSize: 26, fontWeight: '800', marginBottom: 6 },
  subtitle: { fontSize: 15, marginBottom: 20, lineHeight: 22 },
  section: { fontSize: 16, fontWeight: '700', marginTop: 8, marginBottom: 10 },
  itemTitle: { fontSize: 16, fontWeight: '600', marginBottom: 4 },
  chipRow: { flexDirection: 'row', flexWrap: 'wrap', gap: 8, marginBottom: 16 },
  chip: { paddingHorizontal: 12, paddingVertical: 10, borderRadius: 10, borderWidth: 1 },
  timeChip: { paddingHorizontal: 14, paddingVertical: 10, borderRadius: 10, borderWidth: 1, minWidth: 72, alignItems: 'center' },
  input: { borderWidth: 1, borderRadius: 12, paddingHorizontal: 14, paddingVertical: 14, fontSize: 16, marginBottom: 20 },
  confirm: { borderRadius: 12, paddingVertical: 16, alignItems: 'center', marginTop: 8 },
  confirmText: { color: '#121212', fontSize: 16, fontWeight: '700' },
});
