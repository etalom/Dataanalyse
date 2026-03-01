# CSV laden
import pandas as pd
import numpy as np
df = pd.read_csv('btw17_kerg.csv')

# Mit Optionen
df = pd.read_csv('btw17_kerg.csv',
                  sep=';',           # Trennzeichen
                  encoding='utf-8',  # Zeichenkodierung
                  index_col=0,       # Erste Spalte als Index
                  header=0,          # Erste Zeile als Header
                  nrows=100)         # Nur erste 100 Zeilen laden

# CSV speichern
df.to_csv('neue_datei.csv', index=False)
