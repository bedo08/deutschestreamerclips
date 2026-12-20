"""Sperrliste fuer heikle Woerter (Boss, 2026-12-20).

Anlass: Am 20.12. ging ein Clip mit dem Titel "Weil KZ steht fuer
KOMMANDOCENTRALE?!" oeffentlich online. NS-Witze und Beleidigungen koennen
einem kleinen Kanal eine Verwarnung oder Sperre einbringen. Deshalb wird
jeder Clip vor dem Upload geprueft: Twitch-Titel, alles Gesprochene
(Untertitel werden eingebrannt) und der fertige YouTube-Titel. Ein Treffer
heisst: Clip wird nicht hochgeladen, sondern in posted.json als "blocked"
vermerkt, damit er nicht jeden Tag wieder ausgewaehlt wird.

Lieber einen harmlosen Clip zu viel aussortieren als einen heiklen zeigen.
"""

import re

# Wortanfang reicht ("Nazis", "Hitlers", "vergast", "Negerkuss")
PREFIX = ["nazi", "hitler", "holocaust", "auschwitz", "gaskammer", "hakenkreuz",
          "vergas", "endlösung", "endloesung", "judensau", "neger", "nigg",
          "kanak", "zigeuner"]
# nur als ganzes Wort ("kz" nicht in "Kurzweil", "jude" nicht in "Judo")
WHOLE = ["kz", "jude", "juden", "sieg heil", "heil hitler", "drittes reich",
         "anne frank"]

_RX = re.compile(
    r"\b(?:" + "|".join(re.escape(w) for w in PREFIX) + r")"
    r"|\b(?:" + "|".join(re.escape(w).replace(r"\ ", r"\s+") for w in WHOLE) + r")\b",
    re.IGNORECASE)


def hit(*texts):
    """Erstes gesperrtes Wort in den Texten (klein geschrieben), sonst None."""
    for t in texts:
        m = _RX.search(t or "")
        if m:
            return m.group(0).lower()
    return None


if __name__ == "__main__":
    tests = {"Weil KZ steht für KOMMANDOCENTRALE": "kz", "Die Nazis kommen": "nazi",
             "heil   hitler": "heil   hitler", "Kurzweil und Judo": None,
             "Motorrad kaputt": None, "das ist so ein Negerkuss": "neger"}
    for t, want in tests.items():
        got = hit(t)
        print("ok " if got == want else "FEHLER", repr(t), "->", got)
