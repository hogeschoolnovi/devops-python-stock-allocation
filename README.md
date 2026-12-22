# Opdrachtbeschrijving

<img src="assets/ctrl-alt-bestel.png" alt="Logo van Ctrl Alt Bestel" width="420">

## Inleiding

Bij **Ctrl Alt Bestel** kun je terecht voor toetsenborden, muizen, headsets en andere onmisbare computeraccessoires. Sinds de webshop een succesvolle kortingsactie heeft georganiseerd, stromen de bestellingen binnen. Helaas blijkt het voorraadbeheer iets minder succesvol: het laatste toetsenbord is inmiddels aan vier verschillende klanten verkocht.

De eigenaar, Harry, heeft jou ingeschakeld om orde op zaken te stellen. Bestellingen moeten op volgorde van prioriteit worden verwerkt, klanten mogen geen producten toegewezen krijgen die niet meer op voorraad zijn en het algoritme moet ook blijven presteren wanneer de webshop verder groeit.

Aan jou de taak om een algoritme te ontwerpen, implementeren, testen en optimaliseren. Hopelijk voordat de volgende kortingsactie begint.

Je werkt met Python en een meegeleverde dataset; je hoeft geen API, database of extra libraries te installeren.

## De opdracht

Schrijf een voorraadallocatiealgoritme voor Ctrl Alt Bestel. Het algoritme krijgt een lijst met producten en hun beschikbare voorraad en een lijst met bestellingen. Op basis daarvan bepaalt het welke bestellingen kunnen worden afgehandeld en welke moeten worden afgewezen.

Je levert in `main.py` het volgende op:

1. De functie `allocate_orders(products, orders)`: een werkende versie die bij iedere bestelling het product opzoekt in de productlijst.
2. De functie `allocate_orders_optimized(products, orders)`: een tweede versie die hetzelfde resultaat oplevert, maar producten efficiënter opzoekt.
3. Een korte uitleg in Python-commentaar waarin je je technische keuzes en de tijdscomplexiteit van beide versies onderbouwt.

Beide functies retourneren een dictionary met:

- `allocated`: een lijst met de ID's van afgehandelde bestellingen;
- `rejected`: een lijst met afgewezen bestellingen, inclusief hun ID en de reden van afwijzing;
- `remaining_stock`: een overzicht van de resterende voorraad per product-ID.

Je oplossing is klaar wanneer beide functies aan de bedrijfsregels voldoen en alle meegeleverde tests slagen.

## De casus

De webshop beschikt over de volgende voorraad:

| Product-ID | Product | Aantal op voorraad |
| --- | --- | ---: |
| P100 | Toetsenbord | 8 |
| P200 | Muis | 5 |
| P300 | Webcam | 0 |
| P400 | Headset | 3 |

Een bestelling heeft een uniek ID, een product-ID, een aantal en een prioriteit. Prioriteit 3 is hoog, 2 is normaal en 1 is laag. Om de opdracht afgebakend te houden, bestaat iedere bestelling uit één productsoort.

### Bedrijfsregels

1. Verwerk bestellingen van hoge naar lage prioriteit. Hebben twee bestellingen dezelfde prioriteit? Verwerk dan degene die eerder in de aangeleverde lijst staat als eerste.
2. Is het product onbekend? Wijs de bestelling af met de reden `unknown_product`.
3. Is er voldoende voorraad? Wijs het volledige gevraagde aantal toe en trek dit af van de beschikbare voorraad.
4. Is er onvoldoende voorraad? Wijs de bestelling af met de reden `insufficient_stock`. Er vindt geen gedeeltelijke levering plaats en de voorraad verandert niet.
5. Retourneer de afgehandelde en afgewezen bestellingen in de volgorde waarin ze zijn verwerkt, plus de resterende voorraad van alle producten.
6. Verander de oorspronkelijke product- en bestellijst niet. Als je een van beide functies twee keer met dezelfde gegevens aanroept, moet je hetzelfde resultaat krijgen.

Je mag ervan uitgaan dat product-ID's en order-ID's uniek zijn, voorraad niet negatief is, bestelhoeveelheden positief zijn en prioriteiten altijd 1, 2 of 3 zijn.

### Verwacht resultaat

Wanneer je de meegeleverde dataset verwerkt, moeten beide functies dit resultaat teruggeven:

```python
{
    "allocated": ["O02", "O03", "O05", "O08"],
    "rejected": [
        {"order_id": "O04", "reason": "unknown_product"},
        {"order_id": "O07", "reason": "insufficient_stock"},
        {"order_id": "O01", "reason": "insufficient_stock"},
        {"order_id": "O06", "reason": "insufficient_stock"},
    ],
    "remaining_stock": {
        "P100": 0,
        "P200": 3,
        "P300": 0,
        "P400": 0,
    },
}
```

## Aan de slag

Open de repository in je bestaande Python-omgeving (bijvoorbeeld GitHub Codespaces als dat je gebruikelijke werkomgeving is). Open de bestanden:

- `data.py`: fictieve producten, voorraden en bestellingen;
- `main.py`: hier vind je de twee functies die je gaat implementeren;
- `test_allocation.py`: hiermee controleer je of je oplossing correct werkt.

In de startcode zijn `allocate_orders()` en `allocate_orders_optimized()` nog niet uitgewerkt. Als je `python main.py` uitvoert voordat je `allocate_orders()` hebt geïmplementeerd, krijg je daarom een `NotImplementedError`. Zodra je eerste versie werkt, kun je dit commando gebruiken om het resultaat te bekijken.

Je werkt uitsluitend in `main.py`; je hoeft de dataset en tests niet te wijzigen.

## Challenge 1 – Ontwerp het algoritme

Voordat je begint met programmeren, bepaal je hoe het algoritme de bestellingen moet verwerken.

1. Bekijk de producten en bestellingen in `data.py`. Welke informatie heeft het algoritme nodig?
2. Loop de eerste twee bestellingen met prioriteit 3 handmatig door. Welke wordt afgehandeld en welke wordt afgewezen? Waarom?
3. Bedenk in welke volgorde het algoritme de bedrijfsregels moet uitvoeren.
4. Schrijf je oplossingsstappen kort op in pseudocode, bijvoorbeeld als commentaar boven `allocate_orders()` in `main.py`.

**Vraag:** Waarom moeten we de voorraad na iedere succesvolle bestelling aanpassen in plaats van pas aan het einde?

## Challenge 2 – Implementeer het algoritme

Implementeer de functie `allocate_orders(products, orders)` in `main.py`. Gebruik voor deze eerste versie een lijst met producten. Zoek bij iedere bestelling het juiste product door deze lijst te doorlopen.

1. Maak een kopie van de producten waarmee je kunt werken zonder de oorspronkelijke voorraad te veranderen.
2. Sorteer de bestellingen op prioriteit volgens de bedrijfsregels.
3. Doorloop de gesorteerde bestellingen en zoek bij elke bestelling het bijbehorende product op in de lijst.
4. Controleer of het product bestaat en of er voldoende voorraad is.
5. Werk de voorraad bij en houd afgehandelde en afgewezen bestellingen bij.
6. Retourneer een dictionary met de sleutels `allocated`, `rejected` en `remaining_stock`.
7. Voer `python main.py` uit. Vergelijk je output met het verwachte resultaat hierboven.

<details>
<summary>Hints</summary>

- Met een list comprehension en `dict.copy()` kun je de product-dictionaries afzonderlijk kopiëren. Alleen de buitenste lijst kopiëren is niet genoeg.
- Met `sorted()` en een `key` kun je de bestellingen sorteren. Python behoudt de oorspronkelijke volgorde van elementen met dezelfde sorteersleutel.
- Gebruik een variabele waarin je het gevonden product bewaart. Wat betekent het wanneer je aan het einde van de zoekactie nog geen product hebt gevonden?
- Gebruik lijsten voor de afgehandelde en afgewezen bestellingen en een dictionary voor het overzicht van de resterende voorraad.

</details>

## Challenge 3 – Test het algoritme

Een algoritme dat goed werkt met één dataset werkt niet automatisch in alle situaties. Controleer daarom ook bijzondere gevallen.

1. Bekijk de tests in `test_allocation.py`.
2. Voer de tests voor je eerste implementatie uit:

   ```shell
   python -m unittest -v test_allocation.TestAllocation
   ```

3. Lees bij een falende test welke situatie wordt getest en welk resultaat wordt verwacht.
4. Verbeter je algoritme totdat alle tests slagen. Verander de tests zelf niet.

**Controlepunt:** Je ziet `OK` in de terminal. Je oplossing handelt onder andere onbekende producten, gelijke prioriteiten, onvoldoende voorraad, een exact passende hoeveelheid en lege datasets correct af.

**Vraag:** Waarom is het belangrijk om ook te testen of de oorspronkelijke gegevens ongewijzigd blijven?

## Challenge 4 – Optimaliseer het algoritme

In de eerste versie zoek je bij iedere bestelling opnieuw door de productlijst. Stel dat de webshop 10.000 producten en 100.000 bestellingen heeft. Hoeveel zoekwerk is er dan in het slechtste geval nodig?

1. Bekijk je eerste implementatie. Schat de tijdscomplexiteit van het opzoeken van één product in met Big O. Noem het aantal producten `p` en het aantal bestellingen `b`.
2. Bedenk welke andere Python-datastructuur geschikter is om een product op basis van zijn ID op te zoeken.
3. Implementeer `allocate_orders_optimized(products, orders)`. Je mag je eerste implementatie als uitgangspunt kopiëren en alleen de onderdelen aanpassen die nodig zijn voor de optimalisatie. Behoud je oorspronkelijke functie om beide te kunnen vergelijken.
4. Voer alle tests uit:

   ```shell
   python -m unittest -v
   ```

5. Vergelijk het zoekwerk in beide oplossingen. Denk ook aan de tijd die nodig is om de nieuwe datastructuur aan te maken.

**Controlepunt:** Alle tests slagen voor beide functies. Ze leveren dezelfde resultaten op en voldoen aan dezelfde bedrijfsregels.

<details>
<summary>Hint</summary>

Kun je de product-ID's vooraf gebruiken als sleutels in een datastructuur, zodat je bij een bestelling niet meer de hele lijst hoeft te doorzoeken?

</details>

## Challenge 5 – Verantwoord je oplossing

Noteer onderaan `main.py` als commentaar kort je antwoorden.

1. Hoe zorgt je algoritme ervoor dat voorraad niet twee keer wordt toegewezen?
2. Welke datastructuur gebruik je in je geoptimaliseerde versie en waarom?
3. Wat is de tijdscomplexiteit van één zoekactie in beide versies?
4. Welk extra werk moet je verrichten voordat je sneller kunt zoeken? Wanneer is dat de moeite waard?

## Eerder klaar?

- Schat de tijdscomplexiteit van het volledige algoritme in, inclusief het sorteren van de bestellingen en het voorbereiden van de voorraad.
- Voeg zelf een grotere fictieve dataset toe en vergelijk de uitvoeringstijden met de ingebouwde module `timeit`. Zorg dat beide functies dezelfde invoer krijgen. Meet de volledige functie, zodat ook het voorbereiden van de datastructuur wordt meegerekend.

## Troubleshooting

| Probleem | Controle |
| --- | --- |
| `NotImplementedError` | Implementeer `allocate_orders()` of `allocate_orders_optimized()` (afhankelijk van welke je uitvoert of test) en verwijder de tijdelijke `raise`. |
| `ModuleNotFoundError` | Controleer of je de terminal hebt geopend in de map met `main.py`, `data.py` en de tests. |
| De verwachte en werkelijke resultaten verschillen | Controleer de prioriteitsvolgorde, de afwijzingsreden en de resterende voorraad na iedere bestelling. |
| Dezelfde functie geeft bij een tweede aanroep andere resultaten | Controleer of je de oorspronkelijke lijst of de dictionaries daarin aanpast. |

## Uitwerkingen

Bekijk de volledige implementatie in [main.py](main.py) en de uitleg per challenge in [UITWERKING.md](UITWERKING.md).
