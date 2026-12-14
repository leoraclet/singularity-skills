# Scholarly APIs: endpoints and calls

Limits checked December 2026 against each provider's docs; they change often, so check the
linked page before a large harvest. Store keys in environment variables, never in code.

| API | Base URL | Docs |
|---|---|---|
| OpenAlex | `https://api.openalex.org` | https://docs.openalex.org |
| Crossref | `https://api.crossref.org` | https://www.crossref.org/documentation/retrieve-metadata/rest-api/ |
| Semantic Scholar | `https://api.semanticscholar.org/graph/v1` | https://www.semanticscholar.org/product/api |
| NCBI E-utilities | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | https://www.ncbi.nlm.nih.gov/books/NBK25497/ |
| Unpaywall | `https://api.unpaywall.org/v2` | https://unpaywall.org/products/api |
| arXiv | `https://export.arxiv.org/api/query` | https://info.arxiv.org/help/api/ |
| HAL | `https://api.archives-ouvertes.fr/search` | https://api.archives-ouvertes.fr/docs |
| Europe PMC | `https://www.ebi.ac.uk/europepmc/webservices/rest` | https://europepmc.org/RestfulWebService |

## Example calls

```bash
# OpenAlex: works matching a title/abstract search, 2020+, with cursor paging
curl "https://api.openalex.org/works?filter=title_and_abstract.search:%22sleep%20deprivation%22,from_publication_date:2020-01-01&per_page=200&cursor=*&api_key=$OPENALEX_KEY"
# OpenAlex: forward citations of one work
curl "https://api.openalex.org/works?filter=cites:W2741809807&api_key=$OPENALEX_KEY"

# Crossref: resolve a DOI (polite pool via mailto)
curl "https://api.crossref.org/works/10.1038/nature12373?mailto=you@example.org"
# Crossref: retractions (publisher and Retraction Watch; check the 'source' field of each update)
curl "https://api.crossref.org/v1/works?filter=update-type:retraction&rows=100&mailto=you@example.org"

# Semantic Scholar: search, and references/citations of a paper
curl -H "x-api-key: $S2_KEY" "https://api.semanticscholar.org/graph/v1/paper/search?query=graph+neural+networks&fields=title,year,externalIds"
curl -H "x-api-key: $S2_KEY" "https://api.semanticscholar.org/graph/v1/paper/DOI:10.1038/nature14539/citations?fields=title,year"

# PubMed: search then fetch (history server for large sets)
curl "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=metformin[mh]+AND+dementia[tiab]&usehistory=y&retmax=0&tool=mytool&email=you@example.org&api_key=$NCBI_KEY"
curl "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&query_key=1&WebEnv=WEBENV&retmode=xml&retmax=500"

# Unpaywall: best legal OA location of a DOI
curl "https://api.unpaywall.org/v2/10.1038/nature12373?email=you@example.org"

# HAL: French open archive, Solr syntax
curl "https://api.archives-ouvertes.fr/search/?q=title_t:%22apprentissage%20profond%22&fl=title_s,doiId_s,uri_s&rows=50"
```

## Rules for harvesting code

- Respect the documented rate; add exponential backoff on 429/503 and honour `Retry-After`.
- Use cursor paging (OpenAlex `cursor=*`, Crossref `cursor=*`), not deep offsets.
- For more than ~1M records, use the bulk snapshots (OpenAlex S3 snapshot, Crossref annual
  public data file, Semantic Scholar Datasets API, PubMed baseline FTP) instead of the API.
- Log: endpoint, full query, date and time, record count, API version. Save raw JSON.
- Deduplicate on normalised DOI (lowercase, strip `https://doi.org/`), then title + year.
- Python clients: `pyalex` (OpenAlex), `habanero` (Crossref), `biopython` Entrez (NCBI),
  `semanticscholar`, `arxiv`. Check each is maintained before adding it (`tool-selection`).
