Brazil planted 48 million hectares of soy in 2025. That is almost the size of Spain, and four times as much as in 1990. This dataset has the area planted, area harvested, tonnes produced and yield of soy for Brazil and each of its states, from the yearly farm survey by IBGE, the national statistics office. Harvests go back to 1974 and planted area to 1988.

Updated annually, after IBGE's release in September (see Upkeep).

## What stands out

- **One state now plants more soy than the whole country did in 1990.** Mato Grosso had 1.6 million hectares then and has nearly 13 million now, more than a quarter of Brazil's total.
- **Soy moved from the south to the centre-west and north.** Southern Brazil had more than half of the soy area in 1990 and has 28% now. The centre-west has 47%, and the north and northeast went from under 4% to 17%. Pará, an Amazon state, planted none in 1990 and 1.3 million hectares in 2025.
- **The harvest grew eightfold,** from 20 million tonnes in 1990 to 165 million in 2025, a record. The 2026 harvest looks bigger still: in November 2026 Brazil's statistics office put it at about 175 million. The area went up four times and the yield doubled, to 3.5 tonnes a hectare.
- **The far south is a gamble.** Rio Grande do Sul has the second-largest soy area, but its yield went from 3.3 tonnes a hectare in 2021 to 1.5 in 2022. In 2025 it got 2.0, about half of Mato Grosso's 3.9, and came fourth by harvest.
- **Rice and beans have shrunk.** Since 1990 the rice area has gone from 4.2 to 1.8 million hectares, and beans from 5.3 to 2.7 million.

Brazil is the world's largest soy producer, with 36% of the harvest in 2024 against 30% for the United States, by [FAO's figures](https://datahub.io/core/crop-yields).

## Data

- `data/brazil.csv`: soy in the whole country, one row per year since 1974.
- `data/states.csv`: the same for each of the 26 states and the Federal District, with its region.
- `data/states-summary.csv`: soy planted in each state in 1990 and in the newest year, with shares of the total.
- `data/crops.csv`: national figures for soy, maize, sugar cane, rice, beans and cotton.

Areas are in hectares, production in tonnes and yields in tonnes per harvested hectare. A year is the year of the harvest, so a crop planted late in 2024 and gathered in 2025 counts in 2025.

## Caveats

- **Don't add crops up as land used.** Many fields grow two crops a year. The US Department of Agriculture [says](https://www.ers.usda.gov/data-products/charts-of-note/79084) most of Brazil's maize is a second crop planted after soybeans.
- **These figures don't show what the land was before.** For forest clearing, see [Amazon deforestation](https://datahub.io/core/amazon-deforestation).
- **Planted area starts in 1988.** For a longer run, use harvested area. The two are close: less than 1% of the soy planted was lost in every year but 2005, when it was 2%.
- **Two states were split.** Mato Grosso do Sul starts in 1979 and is part of Mato Grosso before that. Tocantins starts in 1989 and is part of Goiás before that.
- **Zero means no soy; blank means no figure,** as for Roraima in 1993, or no harvest to work out a yield from.
- **The newest year is preliminary.** IBGE can revise older years too.

## Source and licence

Source: IBGE, [Produção Agrícola Municipal, table 1612](https://sidra.ibge.gov.br/tabela/1612), retrieved 23 December 2026 from its data API; [methods and symbols](https://biblioteca.ibge.gov.br/visualizacao/periodicos/66/pam_2025_v52_br_notas_tecnicas.pdf) (in Portuguese). The files as downloaded are in [`archive/`](https://github.com/datasets/brazil-soy/tree/main/archive). Spain's 506,000 square kilometres is from the [World Bank](https://data.worldbank.org/indicator/AG.SRF.TOTL.K2?locations=ES).

Licence: we read Brazil's open data decree as making these figures free to use, with credit to IBGE. Brazil's open data decree, [Decree 8.777 of 2016](https://www2.camara.leg.br/legin/fed/decret/2016/decreto-8777-11-maio-2016-783082-normaatualizada-pe.html), covers federal foundations such as IBGE. Article 4, as amended in 2019, says: "Os dados disponibilizados pelo Poder Executivo federal e as informações de transparência ativa são de livre utilização pelos Poderes Públicos e pela sociedade" (data made available by the federal executive, and information it publishes proactively, may be freely used by public authorities and by society). The decree defines open data as released under an open licence that asks at most for "creditar a autoria ou a fonte" (crediting the author or source). IBGE's technical notes carry a copyright mark, and we found no licence stated for this table. IBGE's own terms pages did not open to our script, so we have not read them. DataHub translated the names, turned kilograms into tonnes and worked out the shares.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/brazil-soy/blob/main/.github/workflows/update.yml) downloads the whole series on the 25th of September, October and November. IBGE published the 2025 figures, which are preliminary, in September 2026. The build stops if a unit, crop, state or symbol changes, or if the states don't add up to Brazil. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
