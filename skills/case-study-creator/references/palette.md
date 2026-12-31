# Palette Reference

Four colour themes. Pick one based on client industry. All values are hex codes for ReportLab `HexColor()`.

---

## Theme 1: Golden/Warm (Default)

Best for: sports, wellness, coaching, youth, hospitality, lifestyle

```python
BACKGROUND  = HexColor("#FFF8EC")   # warm cream
PRIMARY     = HexColor("#C17F24")   # gold
ACCENT_1    = HexColor("#E8762B")   # orange
ACCENT_2    = HexColor("#F2A65A")   # peach
ACCENT_3    = HexColor("#C45E1A")   # rust
DARK        = HexColor("#2C2416")   # charcoal (text)
DARK_2      = HexColor("#8B5E0A")   # deep gold
CARD_BG     = HexColor("#FDF4E3")   # ivory
DIVIDER     = HexColor("#EDE0C8")   # light tan
MUTED       = HexColor("#A89880")   # warm gray
WHITE       = HexColor("#FFFFFF")
```

Cover layout: split dark-left / cream-right, golden stat cards on right panel.

---

## Theme 2: Midnight/Burgundy

Best for: corporate, legal, finance, construction, real estate

```python
BACKGROUND  = HexColor("#F5F0E8")   # pearl
PRIMARY     = HexColor("#800020")   # burgundy
ACCENT_1    = HexColor("#5C1A2E")   # dark burgundy
ACCENT_2    = HexColor("#F5F0E8")   # pearl (as accent)
ACCENT_3    = HexColor("#800020")   # burgundy repeat
DARK        = HexColor("#0D0D0D")   # noir (text)
DARK_2      = HexColor("#1A1A2E")   # midnight
CARD_BG     = HexColor("#F5F0E8")   # pearl
DIVIDER     = HexColor("#E8E4DC")   # light gray
MUTED       = HexColor("#888888")   # mid gray
WHITE       = HexColor("#FFFFFF")
```

Cover layout: full midnight background, burgundy top bar, pearl footer.

---

## Theme 3: Navy/Teal

Best for: tech, SaaS, digital agencies, AI companies

```python
BACKGROUND  = HexColor("#F0F4FF")   # pale blue
PRIMARY     = HexColor("#1E3A8A")   # deep navy
ACCENT_1    = HexColor("#0891B2")   # teal
ACCENT_2    = HexColor("#67E8F9")   # light cyan
ACCENT_3    = HexColor("#0E7490")   # dark teal
DARK        = HexColor("#0F172A")   # slate (text)
DARK_2      = HexColor("#1E3A8A")   # navy repeat
CARD_BG     = HexColor("#EFF6FF")   # light blue
DIVIDER     = HexColor("#BFDBFE")   # pale blue
MUTED       = HexColor("#94A3B8")   # slate gray
WHITE       = HexColor("#FFFFFF")
```

Cover layout: dark navy left panel, pale blue right, teal accent strip.

---

## Theme 4: Forest/Sage

Best for: health, sustainability, education, non-profit, agriculture

```python
BACKGROUND  = HexColor("#F2F7F2")   # pale green
PRIMARY     = HexColor("#2D6A4F")   # forest green
ACCENT_1    = HexColor("#52B788")   # sage
ACCENT_2    = HexColor("#95D5B2")   # light sage
ACCENT_3    = HexColor("#1B4332")   # dark forest
DARK        = HexColor("#1A2E1A")   # dark green text
DARK_2      = HexColor("#2D6A4F")   # forest
CARD_BG     = HexColor("#EAF4EA")   # lightest green
DIVIDER     = HexColor("#D8EDDD")   # pale sage
MUTED       = HexColor("#8FAE97")   # muted sage
WHITE       = HexColor("#FFFFFF")
```

Cover layout: forest left panel, pale green right, sage accent elements.

---

## Applying a Theme

In `build_pdf.py`, replace the palette block at the top with your chosen theme's values. Variable names (`BACKGROUND`, `PRIMARY`, etc.) are consistent across all themes — just swap the hex values.

The 4 stat card colours on the cover always follow this order:
```python
stat_card_colors = [PRIMARY, ACCENT_1, ACCENT_2, ACCENT_3]
```

The 5 pillar card colours always follow:
```python
pillar_colors = [PRIMARY, ACCENT_3, ACCENT_1, DARK_2, ACCENT_2]
```
