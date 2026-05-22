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
