# Sociëteit en concertzaal Thalia, Bergen op Zoom – FreeCAD-model (staat 1962)

<a href="https://nelleke-3d-modelleke.github.io/thalia/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/thalia/)**

![thalia](renders/foto1962.png)


Feestgebouw aan de Parade (nu Thaliaplein), gebouwd in 1883 naar ontwerp van C.P. van Genk, gesloopt in de jaren zestig. Alleen de buitenkant.

- `model/Thalia.FCStd` – mm; x langs de voorgevel, y het gebouw in, z = 0 straat (ca. NAP + 8,5 m).
- `scripts/`: `bouw.sh` (bouwt het model, ca. 20 s, FreeCAD moet draaien), `inkleuren.py` (in de FreeCAD-console), `renders.sh`, `haal_buurt.py` (buurpanden voor de renders; heeft internet nodig).
- `referentie/`: RCE-foto 20033388 (G. Dukker, 1962, CC BY-SA 4.0), prentbriefkaart 1900 (Carthalia, alleen voor eigen gebruik).

## Hoe gemeten
Er zijn geen bouwtekeningen gevonden. De camera van de RCE-foto is samen met de gevelmaten opgelost uit ruim veertig punten links en rechts in de gevel (`scripts/fotocamera.json`); de schaal komt uit de topografische kaart van 1915 (voorbouw ca. 36 m, zaal tot ca. 26 m diep). Binnen het gevelvlak klopt het model op enkele centimeters met de foto, maar de absolute schaal is niet nauwkeuriger dan ca. 5%. Dieptes (terugsprong van de vleugels 1,55 m, loggia 1,45 m) komen uit één foto en zijn op ca. 0,3 m nauwkeurig.

## Zeker (foto 1962)
Hele voorgevel: torens met medaillons, balkons en plaquettes, grote boog met loggia, gestreept metselwerk, ijzeren kolommen met glazen entree, vleugels met lunetvensters, lieren, lauwertakken, consoles, segmentfrontons, luifels met geschulpte rand, bordessen, terras en lantaarn. Drie speklagen in de loggia, het balkon tussen de pijlers, medaillons met bladwaaiers op de torens (op de zijkant alleen een kale ring), zijmuur van de zaal gelijk met de toren.

## Aangenomen
- Zijgevels, achtergevel en zaal (vensters, lisenen, achterdeur): geen foto's gevonden.
- Kleuren: beide foto's zijn zwart-wit. Crème pleisterwerk, rode baksteen, donkerbruin hout, grijze leien.
- Wie op de medaillons staan is onbekend: algemene borstbeelden. Het ornament rond de fronton-top zit op de foto grotendeels achter bladeren; de ranken over de boog zijn daar aangevuld.
- De zaal wordt pas achter de vleugels breder (kaart); de plaats van die overgang is niet te zien.
- Plaats op de kaart: +-10 m. Plaats en aantal schoorstenen op de zaal. De rechtervleugel had er in 1962 een, de linker niet.
- Weggelaten: bakstenen aanbouw rechts van de voorgevel (maar half op de foto) en vlaggenmasten van 1900.
- Bomen, hagen, gevallen blad en gazons staan alleen in de renders.

## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's PDOK (CC BY 4.0) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/thalia/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
