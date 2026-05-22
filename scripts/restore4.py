import os
ROOT = r"C:\Users\Desenvolvimento\.cursor\projects\C-Users-DESENV-1-AppData-Local-Temp-f2c6ae50-4460-4db9-9826-d8b39dd75a5e\barbearia-app"

def w(rel, content):
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")
    print("wrote", rel)

w("app/(tabs)/index.tsx", r"""
import { Link, router } from 'expo-router';
import { SymbolView } from 'expo-symbols';
import { Pressable, StyleSheet, Text, View } from 'react-native';

import { Screen } from '@/components/Screen';
import Colors from '@/constants/Colors';
import { SHOP, SERVICES, formatPrice } from '@/data/mock';
import { useColorScheme } from '@/components/useColorScheme';

export default function HomeScreen() {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];
  const featured = SERVICES.slice(0, 3);

  return (
    <Screen scroll>
      <View style={[styles.hero, { backgroundColor: colors.card, borderColor: colors.border }]}>
        <Text style={[styles.badge, { color: colors.accent }]}>* {SHOP.rating} - {SHOP.reviews} avaliacoes</Text>
        <Text style={[styles.shopName, { color: colors.text }]}>{SHOP.name}</Text>
        <Text style={[styles.tagline, { color: colors.textSecondary }]}>{SHOP.tagline}</Text>
        <View style={styles.heroMeta}>
          <MetaRow icon="mappin" label={SHOP.address} colors={colors} />
          <MetaRow icon="clock" label={SHOP.hours} colors={colors} />
        </View>
        <Pressable style={[styles.cta, { backgroundColor: colors.accent }]} onPress={() => router.push('/(tabs)/agendar')}>
          <Text style={styles.ctaText}>Agendar horario</Text>
          <SymbolView name={{ ios: 'arrow.right', android: 'arrow_forward', web: 'arrow_forward' }} size={18} tintColor="#121212" />
        </Pressable>
      </View>

      <Text style={[styles.sectionTitle, { color: colors.text }]}>Servicos em destaque</Text>
      {featured.map((s) => (
        <View key={s.id} style={[styles.serviceRow, { backgroundColor: colors.card, borderColor: colors.border }]}>
          <View style={{ flex: 1 }}>
            <Text style={[styles.serviceName, { color: colors.text }]}>{s.name}</Text>
            <Text style={[styles.serviceMeta, { color: colors.textSecondary }]}>{s.durationMinutes} min - {formatPrice(s.price)}</Text>
          </View>
        </View>
      ))}

      <Link href="/(tabs)/servicos" asChild>
        <Pressable style={styles.linkBtn}>
          <Text style={[styles.linkText, { color: colors.accent }]}>Ver todos os servicos</Text>
        </Pressable>
      </Link>

      <Link href="/modal" asChild>
        <Pressable style={[styles.contactCard, { backgroundColor: colors.accentMuted, borderColor: colors.border }]}>
          <SymbolView name={{ ios: 'phone.fill', android: 'call', web: 'call' }} size={22} tintColor={colors.accent} />
          <View style={{ flex: 1, marginLeft: 12 }}>
            <Text style={[styles.contactTitle, { color: colors.text }]}>Fale conosco</Text>
            <Text style={{ color: colors.textSecondary }}>{SHOP.phone}</Text>
          </View>
        </Pressable>
      </Link>
    </Screen>
  );
}

function MetaRow({ icon, label, colors }: { icon: string; label: string; colors: (typeof Colors)['dark'] }) {
  return (
    <View style={styles.metaRow}>
      <SymbolView name={{ ios: icon, android: icon, web: icon }} size={16} tintColor={colors.textSecondary} />
      <Text style={[styles.metaText, { color: colors.textSecondary }]}>{label}</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  hero: { borderRadius: 18, borderWidth: 1, padding: 20, marginBottom: 28 },
  badge: { fontSize: 13, fontWeight: '600', marginBottom: 8 },
  shopName: { fontSize: 28, fontWeight: '800', letterSpacing: -0.5 },
  tagline: { fontSize: 15, marginTop: 6, marginBottom: 16 },
  heroMeta: { gap: 8, marginBottom: 20 },
  metaRow: { flexDirection: 'row', alignItems: 'center', gap: 8 },
  metaText: { fontSize: 14, flex: 1 },
  cta: { flexDirection: 'row', alignItems: 'center', justifyContent: 'center', gap: 8, paddingVertical: 14, borderRadius: 12 },
  ctaText: { color: '#121212', fontSize: 16, fontWeight: '700' },
  sectionTitle: { fontSize: 18, fontWeight: '700', marginBottom: 12 },
  serviceRow: { flexDirection: 'row', alignItems: 'center', padding: 14, borderRadius: 12, borderWidth: 1, marginBottom: 8 },
  serviceName: { fontSize: 16, fontWeight: '600' },
  serviceMeta: { fontSize: 13, marginTop: 2 },
  linkBtn: { alignItems: 'center', paddingVertical: 12, marginBottom: 24 },
  linkText: { fontSize: 15, fontWeight: '600' },
  contactCard: { flexDirection: 'row', alignItems: 'center', padding: 16, borderRadius: 14, borderWidth: 1 },
  contactTitle: { fontSize: 16, fontWeight: '600' },
});
""")

w("app/(tabs)/servicos.tsx", r"""
import { router } from 'expo-router';
import { Pressable, StyleSheet, Text, View } from 'react-native';

import { Screen } from '@/components/Screen';
import Colors from '@/constants/Colors';
import { SERVICES, formatPrice } from '@/data/mock';
import { useAppointments } from '@/context/AppointmentsContext';
import { useColorScheme } from '@/components/useColorScheme';

export default function ServicosScreen() {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];
  const { setDraft } = useAppointments();

  return (
    <Screen scroll>
      <Text style={[styles.title, { color: colors.text }]}>Servicos</Text>
      <Text style={[styles.subtitle, { color: colors.textSecondary }]}>Escolha o servico e agende em poucos toques.</Text>
      {SERVICES.map((service) => (
        <View key={service.id} style={[styles.card, { backgroundColor: colors.card, borderColor: colors.border }]}>
          <View style={styles.cardHeader}>
            <Text style={[styles.name, { color: colors.text }]}>{service.name}</Text>
            <Text style={[styles.price, { color: colors.accent }]}>{formatPrice(service.price)}</Text>
          </View>
          <Text style={[styles.desc, { color: colors.textSecondary }]}>{service.description}</Text>
          <Text style={[styles.duration, { color: colors.textSecondary }]}>Duracao: {service.durationMinutes} min</Text>
          <Pressable style={[styles.btn, { borderColor: colors.accent }]} onPress={() => { setDraft({ service }); router.push('/(tabs)/agendar'); }}>
            <Text style={[styles.btnText, { color: colors.accent }]}>Agendar este servico</Text>
          </Pressable>
        </View>
      ))}
    </Screen>
  );
}

const styles = StyleSheet.create({
  title: { fontSize: 26, fontWeight: '800', marginBottom: 6 },
  subtitle: { fontSize: 15, marginBottom: 20, lineHeight: 22 },
  card: { borderRadius: 14, borderWidth: 1, padding: 16, marginBottom: 14 },
  cardHeader: { flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-start', gap: 12 },
  name: { fontSize: 17, fontWeight: '700', flex: 1 },
  price: { fontSize: 17, fontWeight: '700' },
  desc: { fontSize: 14, lineHeight: 20, marginTop: 8 },
  duration: { fontSize: 13, marginTop: 6, marginBottom: 12 },
  btn: { borderWidth: 1.5, borderRadius: 10, paddingVertical: 10, alignItems: 'center' },
  btnText: { fontSize: 14, fontWeight: '600' },
});
""")

w("app/(tabs)/agendar.tsx", r"""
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
""")

w("app/(tabs)/agendamentos.tsx", r"""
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
""")