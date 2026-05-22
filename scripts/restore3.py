import os
ROOT = r"C:\Users\Desenvolvimento\.cursor\projects\C-Users-DESENV-1-AppData-Local-Temp-f2c6ae50-4460-4db9-9826-d8b39dd75a5e\barbearia-app"

def w(rel, content):
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")
    print("wrote", rel)

w("app/(tabs)/_layout.tsx", r"""
import { SymbolView } from 'expo-symbols';
import { Tabs } from 'expo-router';

import Colors from '@/constants/Colors';
import { useColorScheme } from '@/components/useColorScheme';
import { useClientOnlyValue } from '@/components/useClientOnlyValue';

function TabIcon({ name, color }: { name: { ios: string; android: string; web: string }; color: string }) {
  return <SymbolView name={name} tintColor={color} size={24} />;
}

export default function TabLayout() {
  const colorScheme = useColorScheme() ?? 'dark';
  const colors = Colors[colorScheme];

  return (
    <Tabs
      screenOptions={{
        tabBarActiveTintColor: colors.accent,
        tabBarInactiveTintColor: colors.tabIconDefault,
        tabBarStyle: { backgroundColor: colors.card, borderTopColor: colors.border },
        headerStyle: { backgroundColor: colors.background },
        headerTintColor: colors.text,
        headerTitleStyle: { fontWeight: '700' },
        headerShown: useClientOnlyValue(false, true),
      }}>
      <Tabs.Screen name="index" options={{ title: 'Inicio', tabBarIcon: ({ color }) => <TabIcon name={{ ios: 'house.fill', android: 'home', web: 'home' }} color={color} /> }} />
      <Tabs.Screen name="servicos" options={{ title: 'Servicos', tabBarIcon: ({ color }) => <TabIcon name={{ ios: 'list.bullet', android: 'list', web: 'list' }} color={color} /> }} />
      <Tabs.Screen name="agendar" options={{ title: 'Agendar', tabBarIcon: ({ color }) => <TabIcon name={{ ios: 'calendar.badge.plus', android: 'event', web: 'event' }} color={color} /> }} />
      <Tabs.Screen name="agendamentos" options={{ title: 'Horarios', tabBarIcon: ({ color }) => <TabIcon name={{ ios: 'clock.fill', android: 'schedule', web: 'schedule' }} color={color} /> }} />
    </Tabs>
  );
}
""")

w("app/modal.tsx", r"""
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
""")

# patch root layout
layout_path = os.path.join(ROOT, "app", "_layout.tsx")
with open(layout_path, "r", encoding="utf-8", errors="ignore") as f:
    layout = f.read()
if "AppointmentsProvider" not in layout:
    layout = layout.replace(
        "import { useColorScheme } from '@/components/useColorScheme';",
        "import { useColorScheme } from '@/components/useColorScheme';\nimport { AppointmentsProvider } from '@/context/AppointmentsContext';",
    )
    layout = layout.replace(
        "  return (\n    <ThemeProvider value={colorScheme === 'dark' ? DarkTheme : DefaultTheme}>\n      <Stack>\n        <Stack.Screen name=\"(tabs)\" options={{ headerShown: false }} />\n        <Stack.Screen name=\"modal\" options={{ presentation: 'modal' }} />\n      </Stack>\n    </ThemeProvider>\n  );",
        "  return (\n    <AppointmentsProvider>\n      <ThemeProvider value={colorScheme === 'dark' ? DarkTheme : DefaultTheme}>\n        <Stack>\n          <Stack.Screen name=\"(tabs)\" options={{ headerShown: false }} />\n          <Stack.Screen name=\"modal\" options={{ presentation: 'modal', title: 'Contato' }} />\n        </Stack>\n      </ThemeProvider>\n    </AppointmentsProvider>\n  );",
    )
    with open(layout_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(layout)
    print("patched app/_layout.tsx")