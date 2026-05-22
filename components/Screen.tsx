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
