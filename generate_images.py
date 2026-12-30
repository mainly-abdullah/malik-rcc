import os

os.makedirs("images/uploads", exist_ok=True)

svg_hero = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#14181d"/>
      <stop offset="100%" stop-color="#0a0c0e"/>
    </linearGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="1"/>
    </pattern>
    <pattern id="rebar" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 0 20 L 20 0 M -5 5 L 5 -5 M 15 25 L 25 15" fill="none" stroke="#d97706" stroke-width="0.8" opacity="0.3"/>
    </pattern>
  </defs>

  <!-- Background -->
  <rect width="800" height="600" fill="url(#bg)"/>
  <rect width="800" height="600" fill="url(#grid)"/>

  <!-- Concrete Structure Silhouette / Isometric Frame -->
  <g transform="translate(100, 80)">
    <!-- Main Tower Frame -->
    <rect x="180" y="40" width="240" height="400" fill="#1c2229" stroke="#fbbf24" stroke-width="2"/>
    <rect x="190" y="50" width="220" height="380" fill="url(#rebar)"/>
    
    <!-- Floor Slabs -->
    <line x1="180" y1="90" x2="420" y2="90" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="140" x2="420" y2="140" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="190" x2="420" y2="190" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="240" x2="420" y2="240" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="290" x2="420" y2="290" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="340" x2="420" y2="340" stroke="#fbbf24" stroke-width="3"/>
    <line x1="180" y1="390" x2="420" y2="390" stroke="#fbbf24" stroke-width="3"/>

    <!-- Vertical RCC Columns -->
    <rect x="205" y="40" width="18" height="400" fill="#334155" stroke="#94a3b8" stroke-width="1"/>
    <rect x="291" y="40" width="18" height="400" fill="#334155" stroke="#94a3b8" stroke-width="1"/>
    <rect x="377" y="40" width="18" height="400" fill="#334155" stroke="#94a3b8" stroke-width="1"/>

    <!-- Foundation Pad -->
    <rect x="120" y="440" width="360" height="35" fill="#475569" stroke="#f59e0b" stroke-width="2"/>
    <text x="300" y="462" font-family="Courier, monospace" font-size="12" fill="#fbbf24" text-anchor="middle" letter-spacing="2">SEISMIC RAFT FOUNDATION · 5000 PSI</text>

    <!-- Technical Dimension Lines -->
    <line x1="150" y1="40" x2="150" y2="440" stroke="#64748b" stroke-dasharray="4 4"/>
    <line x1="140" y1="40" x2="160" y2="40" stroke="#64748b"/>
    <line x1="140" y1="440" x2="160" y2="440" stroke="#64748b"/>
    <text x="130" y="240" font-family="Courier, monospace" font-size="11" fill="#94a3b8" text-anchor="middle" transform="rotate(-90 130 240)">12 STORIES (42.5M)</text>
  </g>

  <!-- Technical Overlay Stamps -->
  <rect x="35" y="35" width="240" height="65" fill="#0f172a" stroke="#d97706" stroke-width="1.5" rx="2"/>
  <text x="50" y="58" font-family="Courier, monospace" font-size="11" fill="#f59e0b" font-weight="bold" letter-spacing="1">PROJECT SPECIFICATION</text>
  <text x="50" y="76" font-family="Courier, monospace" font-size="13" fill="#f8fafc" font-weight="bold">LOG-001 / HAYATABAD</text>
  <text x="50" y="90" font-family="Courier, monospace" font-size="10" fill="#94a3b8">RCC FRAMEWORK · PESHAWAR</text>

  <g transform="translate(540, 490)">
    <rect x="0" y="0" width="225" height="75" fill="#0f172a" stroke="#334155" stroke-width="1.5"/>
    <text x="15" y="25" font-family="Courier, monospace" font-size="10" fill="#10b981" font-weight="bold" letter-spacing="1">● VERIFIED COMPLETED</text>
    <text x="15" y="45" font-family="Courier, monospace" font-size="12" fill="#f8fafc" font-weight="bold">MALIK RCC CORE NO. 84</text>
    <text x="15" y="62" font-family="Courier, monospace" font-size="10" fill="#94a3b8">PBC 2021 COMPLIANT</text>
  </g>
</svg>"""

svg_towers = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <defs>
    <linearGradient id="bg1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#181c20"/>
      <stop offset="100%" stop-color="#0d1013"/>
    </linearGradient>
    <pattern id="grid1" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M 30 0 L 0 0 0 30" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="800" height="600" fill="url(#bg1)"/>
  <rect width="800" height="600" fill="url(#grid1)"/>
  
  <!-- Architectural Elevation -->
  <g transform="translate(180, 50)">
    <rect x="60" y="40" width="320" height="460" fill="#1e293b" stroke="#f59e0b" stroke-width="2"/>
    <!-- Windows Grid -->
    <g fill="#0f172a" stroke="#475569" stroke-width="1.5">
      <rect x="90" y="70" width="50" height="60"/><rect x="165" y="70" width="50" height="60"/><rect x="240" y="70" width="50" height="60"/><rect x="315" y="70" width="50" height="60"/>
      <rect x="90" y="150" width="50" height="60"/><rect x="165" y="150" width="50" height="60"/><rect x="240" y="150" width="50" height="60"/><rect x="315" y="150" width="50" height="60"/>
      <rect x="90" y="230" width="50" height="60"/><rect x="165" y="230" width="50" height="60"/><rect x="240" y="230" width="50" height="60"/><rect x="315" y="230" width="50" height="60"/>
      <rect x="90" y="310" width="50" height="60"/><rect x="165" y="310" width="50" height="60"/><rect x="240" y="310" width="50" height="60"/><rect x="315" y="310" width="50" height="60"/>
      <rect x="90" y="390" width="50" height="60"/><rect x="165" y="390" width="50" height="60"/><rect x="240" y="390" width="50" height="60"/><rect x="315" y="390" width="50" height="60"/>
    </g>
    <!-- Shear Core Highlight -->
    <rect x="200" y="40" width="40" height="460" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="6 4"/>
  </g>

  <!-- Tag Box -->
  <rect x="40" y="40" width="220" height="50" fill="#090d12" stroke="#d97706" stroke-width="1"/>
  <text x="55" y="62" font-family="Courier, monospace" font-size="12" fill="#fbbf24" font-weight="bold">KHYBER TOWERS</text>
  <text x="55" y="78" font-family="Courier, monospace" font-size="10" fill="#94a3b8">HAYATABAD PHASE 5</text>
</svg>"""

svg_plaza = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <defs>
    <linearGradient id="bg2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#13171c"/>
      <stop offset="100%" stop-color="#0a0c0e"/>
    </linearGradient>
    <pattern id="grid2" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="800" height="600" fill="url(#bg2)"/>
  <rect width="800" height="600" fill="url(#grid2)"/>

  <!-- Commercial Frame Isometric Blueprint -->
  <g transform="translate(100, 100)">
    <!-- Main Plaza Frame -->
    <rect x="100" y="80" width="440" height="260" fill="#1e293b" stroke="#3b82f6" stroke-width="2"/>
    <!-- Basement Levels -->
    <rect x="100" y="340" width="440" height="120" fill="#0f172a" stroke="#ef4444" stroke-width="2"/>
    
    <!-- Floor Beams -->
    <line x1="100" y1="140" x2="540" y2="140" stroke="#64748b" stroke-width="2"/>
    <line x1="100" y1="200" x2="540" y2="200" stroke="#64748b" stroke-width="2"/>
    <line x1="100" y1="260" x2="540" y2="260" stroke="#64748b" stroke-width="2"/>
    <line x1="100" y1="400" x2="540" y2="400" stroke="#ef4444" stroke-width="1.5" stroke-dasharray="4 4"/>

    <!-- Concrete Heavy Columns -->
    <rect x="160" y="80" width="24" height="380" fill="#334155" stroke="#94a3b8"/>
    <rect x="260" y="80" width="24" height="380" fill="#334155" stroke="#94a3b8"/>
    <rect x="360" y="80" width="24" height="380" fill="#334155" stroke="#94a3b8"/>
    <rect x="460" y="80" width="24" height="380" fill="#334155" stroke="#94a3b8"/>
  </g>

  <!-- Tag Box -->
  <rect x="40" y="40" width="250" height="50" fill="#090d12" stroke="#3b82f6" stroke-width="1"/>
  <text x="55" y="62" font-family="Courier, monospace" font-size="12" fill="#60a5fa" font-weight="bold">PESHAWAR COMMERCIAL</text>
  <text x="55" y="78" font-family="Courier, monospace" font-size="10" fill="#94a3b8">UNIVERSITY ROAD SITE</text>
</svg>"""

svg_flyover = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">
  <defs>
    <linearGradient id="bg3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#17191c"/>
      <stop offset="100%" stop-color="#0a0b0d"/>
    </linearGradient>
    <pattern id="grid3" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="800" height="600" fill="url(#bg3)"/>
  <rect width="800" height="600" fill="url(#grid3)"/>

  <!-- Bridge Pier & Pre-stressed Girder -->
  <g transform="translate(80, 120)">
    <!-- Bridge Deck -->
    <polygon points="40,100 600,100 580,140 60,140" fill="#334155" stroke="#10b981" stroke-width="2"/>
    <line x1="40" y1="100" x2="600" y2="100" stroke="#f59e0b" stroke-width="4"/>
    
    <!-- Heavy RCC Piers -->
    <polygon points="160,140 220,140 200,400 180,400" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>
    <polygon points="420,140 480,140 460,400 440,400" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>

    <!-- Pier Foundations -->
    <rect x="150" y="400" width="80" height="30" fill="#475569" stroke="#10b981" stroke-width="1.5"/>
    <rect x="410" y="400" width="80" height="30" fill="#475569" stroke="#10b981" stroke-width="1.5"/>
    
    <!-- Pre-stress Cable Lines -->
    <path d="M 60,120 Q 320,135 580,120" fill="none" stroke="#f59e0b" stroke-width="2" stroke-dasharray="6 3"/>
  </g>

  <!-- Tag Box -->
  <rect x="40" y="40" width="260" height="50" fill="#090d12" stroke="#10b981" stroke-width="1"/>
  <text x="55" y="62" font-family="Courier, monospace" font-size="12" fill="#34d399" font-weight="bold">NORTHERN BYPASS FLYOVER</text>
  <text x="55" y="78" font-family="Courier, monospace" font-size="10" fill="#94a3b8">RING ROAD · INFRASTRUCTURE</text>
</svg>"""

with open("images/uploads/hero-featured.jpg", "w", encoding="utf-8") as f:
    f.write(svg_hero)

with open("images/uploads/khyber-towers.jpg", "w", encoding="utf-8") as f:
    f.write(svg_towers)

with open("images/uploads/commercial-plaza.jpg", "w", encoding="utf-8") as f:
    f.write(svg_plaza)

with open("images/uploads/bypass-flyover.jpg", "w", encoding="utf-8") as f:
    f.write(svg_flyover)

print("Images generated successfully.")
