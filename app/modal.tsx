import { Linking, Pressable, StyleSheet, Text, View } from 'react-native';
import { SymbolView } from 'expo-symbols';
import { StatusBar } from 'expo-status-bar';

import Colors from '@/constants/Colors';
import { SHOP } from '@/data/mock';
import { useColorScheme } from '@/components/useColorScheme';

export default function ModalScreen() {
  const scheme = useColorScheme() ?? 'dark';
  const colors = Colors[scheme];
  const phoneDigits = SHOP.phone.replace(/\D/g, '');

  return (
    <View style={[styles.container, { backgroundColor: colors.background }]}>
      <Text style={[styles.title, { color: colors.text }]}>{SHOP.name}</Text>
      <Text style={[styles.subtitle, { color: colors.textSecondary }]}>Entre em contato para duvidas ou horarios especiais.</Text>
      <ContactRow colors={colors} icon={{ ios: 'phone.fill', android: 'call', web: 'call' }} label="Telefone / WhatsApp" value={SHOP.phone} onPress={() => Linking.openURL(`https://wa.me/55${phoneDigits}`)} />
      <ContactRow colors={colors} icon={{ ios: 'mappin.and.ellipse', android: 'place', web: 'place' }} label="Endereco" value={SHOP.address} />
      <ContactRow colors={colors} icon={{ ios: 'clock.fill', android: 'schedule', web: 'schedule' }} label="Funcionamento" value={SHOP.hours} />
      <StatusBar style={scheme === 'dark' ? 'light' : 'dark'} />
    </View>
  );
}

function ContactRow({ colors, icon, label, value, onPress }: { colors: (typeof Colors)['dark']; icon: { ios: string; android: string; web: string }; label: string; value: string; onPress?: () => void }) {
  const content = (
    <View style={[styles.row, { backgroundColor: colors.card, borderColor: colors.border }]}>
      <SymbolView name={icon} size={22} tintColor={colors.accent} />
      <View style={{ flex: 1, marginLeft: 12 }}>
        <Text style={{ color: colors.textSecondary, fontSize: 12 }}>{label}</Text>
        <Text style={{ color: colors.text, fontSize: 16, fontWeight: '600', marginTop: 2 }}>{value}</Text>
      </View>
    </View>
  );
  if (onPress) return <Pressable onPress={onPress}>{content}</Pressable>;
  return content;
}

const styles = StyleSheet.create({
  container: { flex: 1, padding: 24, paddingTop: 32 },
  title: { fontSize: 24, fontWeight: '800', marginBottom: 8 },
  subtitle: { fontSize: 15, lineHeight: 22, marginBottom: 24 },
  row: { flexDirection: 'row', alignItems: 'center', padding: 16, borderRadius: 14, borderWidth: 1, marginBottom: 12 },
});
