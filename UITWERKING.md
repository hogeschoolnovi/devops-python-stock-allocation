# Uitwerkingen – Voorraadallocatie

De twee volledig uitgewerkte algoritmes staan in [main.py](main.py). Dit is één mogelijke oplossing; andere implementaties zijn ook goed als ze aan de bedrijfsregels en tests voldoen.

## Challenge 1 – Ontwerp

De eerste twee bestellingen met prioriteit 3 zijn O02 en O04. O02 wordt afgehandeld en verlaagt de voorraad van P100 van 8 naar 4. O04 wordt afgewezen omdat P999 niet bekend is.

Pseudocode:

```text
Kopieer de voorraad
Maak een lege lijst voor afgehandelde en afgewezen bestellingen
Sorteer de bestellingen op aflopende prioriteit

VOOR iedere bestelling:
    Zoek het product
    ALS het product onbekend is:
        Wijs de bestelling af
    ANDERS ALS de voorraad te klein is:
        Wijs de bestelling af
    ANDERS:
        Verminder de voorraad
        Voeg de bestelling toe aan de afgehandelde bestellingen

Retourneer beide lijsten en de resterende voorraad
```

De voorraad wordt direct verlaagd. Daardoor kan een volgende bestelling alleen nog gebruikmaken van de voorraad die daadwerkelijk resteert.

## Challenge 2 en 3 – Implementeren en testen

De eerste implementatie kopieert de producten en zoekt bij iedere order in die lijst. Na het sorteren op prioriteit wordt per order in de lijst gezocht. De stabiele sortering met `sorted()` bewaart de invoervolgorde bij gelijke prioriteit.

De tests controleren de bedrijfsregels, waaronder onvoldoende voorraad, onbekende producten, gelijke prioriteit, lege invoer en herhaalbaarheid. Door de product-dictionaries te kopiëren en `sorted()` te gebruiken blijven de oorspronkelijke producten en bestellingen intact.

Voer alle tests uit:

```shell
python -m unittest -v
```

## Challenge 4 – Optimaliseren

De geoptimaliseerde versie bouwt één dictionary waarin elk product-ID verwijst naar de voorraad van dat product. Daarna hoeft het algoritme bij elke bestelling alleen de sleutel op te zoeken.

Noem het aantal producten `p` en het aantal bestellingen `b`.

| Onderdeel | List | Dictionary |
| --- | --- | --- |
| Voorraad voorbereiden | O(p) | gemiddeld O(p) |
| Eén product opzoeken | worst case O(p) | gemiddeld O(1) |
| Alle orders verwerken na sortering | worst case O(b × p + b) | gemiddeld O(b) |
| Bestellingen sorteren | worst case O(b log b) | worst case O(b log b) |

Bij 10.000 producten en 100.000 bestellingen kan de lijstversie in het slechtste geval ongeveer één miljard product-ID's controleren. De dictionary maakt eerst één index en zoekt daarna per order gemiddeld in constante tijd.

Het volledige algoritme heeft, uitgaande van constante kosten voor een vergelijking:

- List: O(p + b log b + b × p + b) in het slechtste geval.
- Dictionary: O(p + b log b + b) als bovengrens bij normaal hashgedrag (met worst-case sorteertijd).

De sortering blijft dus ook bij de geoptimaliseerde versie werk kosten. Beide versies maken een voorraadkopie, een gesorteerde bestellijst en resultaten; hun aanvullende ruimtegebruik is O(p + b), inclusief die resultaten. De geheugenkosten in bytes kunnen verschillen. Een dictionary-lookup is gemiddeld O(1), niet gegarandeerd O(1) in alle gevallen.

## Challenge 5 – Technische verantwoording

- De voorraad wordt na iedere succesvolle order aangepast. Afgewezen orders wijzigen de voorraad niet.
- Lists zijn geschikt voor het bijhouden van de geordende bestellingen en resultaten. Een dictionary is geschikt om voorraad per uniek product-ID op te zoeken.
- Het zoeken in een list is in het slechtste geval O(p). Zoeken op een dictionary-sleutel is gemiddeld O(1).
- Het voorbereiden van een dictionary kost tijd en geheugen. Bij slechts één zoekactie levert dit mogelijk geen voordeel op; bij veel bestellingen is het gunstiger om de index te hergebruiken.
