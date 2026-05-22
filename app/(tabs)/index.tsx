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
