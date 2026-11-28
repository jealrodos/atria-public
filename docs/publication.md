# Publication policy

This repository is assembled as a separate public documentation project.
Its Git history begins with reviewed public material.

## Suitable content

- Project purpose, application roles and technology choices.
- Non-identifying host platform specifications and a curated service catalog.
- Logical architecture, integration patterns and generic trust boundaries.
- Public branding assets with appropriate notices.
- Diagram sources and generated graphics.
- Synthetic examples and catalog-based charts.
- Links to public application source and upstream documentation.

## Material kept outside this repository

Personal and household records, real screenshots, account details, production
domains, network addresses, serial numbers, raw infrastructure inventory,
deployment paths, credentials, runtime configuration, databases, backups and
operational receipts remain outside the public publication.

Generic labels such as *application service*, *private store* and *identity
gateway* describe responsibilities without identifying an installation.
The public GitHub account and public repository links are intentional project
references.

The host profile describes a hardware class, CPU, usable memory and OS family.
The service catalog identifies software and dependencies. Neither includes
machine identifiers, addresses, credentials, live measurements or user data.

## Updating the project guide

1. Author public-facing text directly in this repository.
2. Keep examples synthetic and describe logical components.
3. Regenerate charts from the public catalog and diagrams from their sources.
4. Review every selected text and binary asset.
5. Run `python tools/validate_docs.py` and `python tools/check_secrets.py`.
6. Commit the explicit publication set and review the committed history.

The validator checks local links, diagram pairs, chart/catalog consistency,
unexpected file types and patterns associated with personal deployment data.
The source scanner adds credential detection. Human review remains necessary
for names, context and the content of any proposed image.

Rendered architecture graphics should be generated from their public sources.
Avoid adding real application screenshots when an illustration or a logical
diagram can explain the same behavior.
