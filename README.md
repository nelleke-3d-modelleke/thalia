# Sociëteit en concertzaal Thalia, Bergen op Zoom – FreeCAD-model (staat 1962)

<a href="https://nelleke-3d-modelleke.github.io/thalia/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/thalia/)**

![thalia](renders/foto1962.png)


Feestgebouw aan de Parade (nu Thaliaplein), gebouwd in 1883 naar ontwerp van C.P. van Genk, gesloopt in 1963. Alleen de buitenkant.

- `model/Thalia.FCStd` – mm; x langs de voorgevel, y het gebouw in, z = 0 straat (ca. NAP + 8,5 m).
- `scripts/`: `bouw.sh` (bouwt het model, ca. 45 s, FreeCAD moet draaien), `inkleuren.py` (in de FreeCAD-console), `renders.sh`, `haal_buurt.py` (buurpanden voor de renders; heeft internet nodig).
- `referentie/`: RCE-foto 20033388 (G. Dukker, 1962, CC BY-SA 4.0), prentbriefkaart 1900 (Carthalia, alleen voor eigen gebruik).

## Hoe gemeten
Breedten en dieptes komen van de plattegrond uit het bouwdossier van 1882 (West-Brabants Archief, NL-0748-00069273, schaal 1:100): voorgevel 41,6 m, torens samen 14,8 m, vleugels 8,75 m diep en 2,75 m achter het torenvlak, zaal met gangen 19,4 m breed, totale diepte 39 m.

Op de kaart ligt het gebouw met de twee schuine tuinmuren langs de rooilijnen van de Koevoetstraat en de straat aan de noordkant. Muren en straten passen tot op 0,2 m op elkaar.

Hoogten en ornament komen uit de RCE-foto van 1962. De camera is op die maten teruggerekend (`scripts/fotocamera.json`); gemiddeld wijkt de gevel ruim één beeldpunt van de 3317 af. De foto's geven hoogten die 5% groter zijn dan je uit de breedten zou verwachten. Dat is overgenomen (onzekerheid ca. 3%), waardoor de rondbogen in het model iets hoger zijn dan een zuivere halve cirkel.

Zijkanten en dak komen uit de beeldbank van het [West-Brabants Archief](https://westbrabantsarchief.nl/collectie/beeldbank/) (collectie boz-0478): STHA054 (ca. 1885), RPRA002 (1901, gezien vanaf de kerktoren), een prentbriefkaart uit 1902, STHA036 (1910), STHA046 (1917), STHA030 en STHA051 (sloop, 1963). Archiefbeelden en bouwtekening zijn alleen gebruikt om van te meten en staan niet in deze map. Waar bronnen verschillen, telt de toestand van 1962.

`bouw_thalia.py` tekent nog in de maten van voor de plattegrond en rekent aan het eind alles om (`SCH`, `KZT`).

## Muziekkiosk
`scripts/kiosk.py`, eigen hoofdgroep `7 Muziekkiosk`: in FreeCAD met de spatiebalk aan en uit te zetten, op de pagina met de knop Kiosk, in de renders weg te laten met `--geen-kiosk`.

- Toestand 1962, naar de foto van de Rijksdienst in het West-Brabants Archief (STHA060).
- Details uit foto's in hetzelfde archief: lijstwerk, spitsen, hoekstijlen en lier uit RINR012 (1940, recht van voren), krullen, kolommen en de over elkaar liggende ruitplaten van het dak uit ST06887-25D (1976), baluster en leuning uit ST07875-16 (1977).
- Bij een kaart in het archief staat dat de kiosk in 1883 is gebouwd en in 1963 gesloopt voor een nieuwe. Op een foto van 1976 staan zijn kolommen en lier nog op het plein, onder een eenvoudiger dakrand, en in 1983 staan de kolommen er nog. Het ijzerwerk is dus zeker tot 1983 gebleven. De kiosk die er nu staat is volgens de BAG uit 2007 en staat zo'n 6 m verderop.
- Plek, draaiing en maat uit STHA060 en STHA054 (ca. 1885, kiosk en Thalia samen in beeld): plek ca. 2 m, maten ca. 7% onzeker. De kaart van 1915 en de Peperbus op de achtergrond van STHA060 passen daarbij.
- Rond 1900 had de kiosk een balustrade en een ruitpatroon tot boven in de koepel. In 1962 waren dat een buisleuning en een gladde kap.
- Aangenomen: de trap aan de kerkkant en alle kleuren.

## Zeker
- Voorgevel (foto 1962): torens, medaillons, balkons, grote boog met loggia, entree, vleugels met lunetvensters, lieren en lauwertakken, luifels, bordessen, terras en lantaarn.
- Plattegrond (1882): zaal met gangen, rond toneel, twee kleedkamers met schuine gevel, achteringang met deur, toiletten, wasplaats, kelderingang en schuine tuinmuren.
- Dak en zijmuur (1901): het zaaldak loopt door over de gangen, hoge bakstenen zijmuur met smalle ramen in paren, rechte topgevel achter, vijf kappen op de nok.

## Aangenomen
- Alle hoogten aan de achterkant: toneel, kleedkamers, toiletten en tuinmuren, en de vorm van het toneeldak. Een foto van de achterkant is niet gevonden.
- Dat de achterkant volgens de tekening is gebouwd en tot 1963 zo bleef.
- Precieze plaats en vorm van de zijramen, en de ramen in de topgevel. Rechterzijgevel gelijk aan de linker.
- Bakstenen aanbouw rechts: voorkant en hoogte van de foto; breedte, diepte en overige kanten aangenomen. De ijzeren overkapping rechts daarvan is weggelaten.
- Of de lage ventilatiekappen op het dakvlak er in 1962 nog waren. De vulling van de ronde omlijsting in het bovenraam.
- Kleuren: alle foto's zijn zwart-wit.
- Wie op de medaillons staan is onbekend: algemene borstbeelden. Het ornament rond de fronton-top zit op de foto grotendeels achter bladeren en is aangevuld.
- Weggelaten: vlaggenmasten, terrashekken en pinakels van rond 1900.
- Bomen, hagen, gevallen blad en gazons staan alleen in de renders. De Peperbus op de achtergrond is een vereenvoudigde versie van [ons eigen model](https://github.com/nelleke-3d-modelleke/peperbus).

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's PDOK (CC BY 4.0) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/thalia/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
