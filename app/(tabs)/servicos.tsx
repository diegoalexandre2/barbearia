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
