import os
ROOT = r"C:\Users\Desenvolvimento\.cursor\projects\C-Users-DESENV-1-AppData-Local-Temp-f2c6ae50-4460-4db9-9826-d8b39dd75a5e\barbearia-app"

def w(rel, content):
    full = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(content.strip() + "\n")
    print("wrote", rel)

w("constants/Colors.ts", """
const gold = '#C9A227';
const goldLight = '#E8C547';

export default {
  light: {
    text: '#1A1A1A',
    textSecondary: '#5C5C5C',
    background: '#F5F3EF',
    card: '#FFFFFF',
    border: '#E0DDD6',
    tint: gold,
    tabIconDefault: '#9A9A9A',
    tabIconSelected: gold,
    accent: gold,
    accentMuted: '#F0E6C8',
    success: '#2D6A4F',
    danger: '#9B2226',
  },
  dark: {
    text: '#F5F3EF',
    textSecondary: '#A8A8A8',
    background: '#121212',
    card: '#1E1E1E',
    border: '#2E2E2E',
    tint: goldLight,
    tabIconDefault: '#6B6B6B',
    tabIconSelected: goldLight,
    accent: goldLight,
    accentMuted: '#3D3520',
    success: '#52B788',
    danger: '#E5383B',
  },
};
""")