---
version: 1.0.0
name: ElectreeFi-Cockpit-Design-System
description: "High-performance developer cockpit design system inspired by Linear, Raycast, and Voltagent from VoltAgent/awesome-design-md. Built around a deep void-black canvas (#07080a to #090a0d), a disciplined surface ladder, 1px frosted hairlines, Inter UI typography with tight tracking, JetBrains Mono for code/telemetry, and high-voltage accents (Linear Indigo #5e6ad2 and Voltagent Emerald #10b981) reserved for active states, key CTAs, and live execution streaming."

colors:
  # Canvas & Surfaces
  canvas: "#07080a"
  canvas-subtle: "#0a0c10"
  surface-card: "#0f1117"
  surface-elevated: "#141720"
  surface-hover: "#1a1e2a"
  surface-active: "#212636"
  surface-glass: "rgba(15, 17, 23, 0.85)"
  
  # Hairlines & Borders
  hairline: "rgba(255, 255, 255, 0.07)"
  hairline-subtle: "rgba(255, 255, 255, 0.10)"
  hairline-strong: "rgba(255, 255, 255, 0.16)"
  hairline-accent: "rgba(99, 102, 241, 0.40)"

  # Text & Ink (Contrast Ladder)
  ink-primary: "#f4f4f6"
  ink-secondary: "#94a3b8"
  ink-muted: "#64748b"
  ink-dim: "#475569"

  # Brand & Primary CTAs (Linear Signature)
  primary: "#5e6ad2"
  primary-hover: "#717de8"
  primary-glow: "rgba(94, 106, 210, 0.35)"
  primary-surface: "rgba(94, 106, 210, 0.12)"

  # Electric Tech Accent (Voltagent / Raycast)
  accent-cyan: "#38bdf8"
  accent-emerald: "#10b981"
  accent-amber: "#f59e0b"
  accent-rose: "#f43f5e"
  accent-purple: "#a855f7"

  # Terminal & Console
  terminal-canvas: "#050608"
  terminal-border: "rgba(255, 255, 255, 0.08)"
  terminal-text: "#e2e8f0"
  terminal-dim: "#64748b"
  terminal-pass: "#10b981"
  terminal-fail: "#f43f5e"
  terminal-info: "#38bdf8"
  terminal-warn: "#fbbf24"

typography:
  font-sans: "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
  font-mono: "'JetBrains Mono', 'Fira Code', 'SF Mono', Consolas, monospace"
  tracking-headline: "-0.025em"
  tracking-title: "-0.015em"
  tracking-label: "0.01em"

radii:
  sm: "6px"
  md: "8px"
  lg: "10px"
  xl: "14px"
  pill: "9999px"

shadows:
  card: "inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 2px 12px rgba(0, 0, 0, 0.45)"
  card-hover: "inset 0 1px 0 rgba(255, 255, 255, 0.08), 0 8px 24px rgba(0, 0, 0, 0.60)"
  cta-glow: "0 0 20px rgba(94, 106, 210, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.25)"
  glass: "backdrop-filter: blur(16px)"
---
