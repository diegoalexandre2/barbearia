import { Pressable, StyleSheet, type PressableProps } from 'react-native';

import Colors from '@/constants/Colors';
import { useColorScheme } from '@/components/useColorScheme';

type CardProps = PressableProps & {
  selected?: boolean;
};

export function Card({ selected, children, ...rest }: CardProps) {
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
