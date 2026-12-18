import argparse

from src.modules.metadata_generation_pipeline import MetadataGenerationPipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a deterministic DCAT JSON-LD draft from a dataset file."
    )
    parser.add_argument(
        "dataset_path",
        help="Local path to the dataset file. This is used only to inspect the file.",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Optional path where the JSON-LD output will be saved",
    )
    parser.add_argument(
        "--dataset-url",
        "--dataset-link",
        dest="dataset_url",
        help=(
            "Optional public URL for the dataset. This URL is written in the JSON-LD "
            "as the dataset/access/download URL. If omitted, the local file URI is used."
        ),
    )
    parser.add_argument("--dataset-id", help="Dataset @id. If omitted, the dataset URL or local file URI is used.")
    parser.add_argument("--distribution-id", help="Distribution @id")
    parser.add_argument("--checksum-id", help="Checksum @id")
    parser.add_argument("--location-id", help="Location @id")
    parser.add_argument("--catalog-id", help="Catalog @id, for example urn:catalog:nap-transportes")
    parser.add_argument("--catalog-title", help="Catalog title in Spanish")
    parser.add_argument("--catalog-description", help="Catalog description in Spanish")
    parser.add_argument("--catalog-homepage", help="Catalog homepage URL")
    parser.add_argument("--publisher-id", help="Publisher @id, for example urn:org:ministerio-transportes")
    parser.add_argument("--publisher-name", help="Publisher name in Spanish")
    parser.add_argument("--publisher-homepage", help="Publisher homepage URL")
    parser.add_argument("--creator-id", help="Creator @id")
    parser.add_argument("--creator-name", help="Creator name")
    parser.add_argument("--creator-homepage", help="Creator homepage URL")
    parser.add_argument("--title", help="Dataset title")
    parser.add_argument("--description", help="Dataset description")
    parser.add_argument("--license", dest="license_uri", help="Dataset and distribution license URI")
    parser.add_argument("--access-rights", dest="access_rights_uri", help="Access rights URI")
    parser.add_argument("--source", dest="source_uri", help="Original source URI")
    parser.add_argument("--documentation", dest="documentation_uris", action="append", help="Documentation URI. Can be repeated.")
    parser.add_argument("--theme", dest="theme_uris", action="append", help="Theme URI. Can be repeated.")
    parser.add_argument("--spatial", dest="spatial_uris", action="append", help="Spatial URI. Can be repeated.")
    parser.add_argument("--language", dest="language_uris", action="append", help="Language URI. Can be repeated.")
    parser.add_argument("--keyword", dest="keywords", action="append", help="Keyword. Can be repeated.")
    parser.add_argument("--frequency", dest="frequency_uri", help="Accrual frequency URI")
    parser.add_argument("--record-id", help="Catalog record @id")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    pipeline = MetadataGenerationPipeline()
    manager, _ = pipeline.build_manager(
        args.dataset_path,
        dataset_url=args.dataset_url,
        dataset_id=args.dataset_id,
        distribution_id=args.distribution_id,
        checksum_id=args.checksum_id,
        location_id=args.location_id,
        catalog_id=args.catalog_id,
        catalog_title=args.catalog_title,
        catalog_description=args.catalog_description,
        catalog_homepage=args.catalog_homepage,
        publisher_id=args.publisher_id,
        publisher_name=args.publisher_name,
        publisher_homepage=args.publisher_homepage,
        creator_id=args.creator_id,
        creator_name=args.creator_name,
        creator_homepage=args.creator_homepage,
        title=args.title,
        description=args.description,
        license_uri=args.license_uri,
        access_rights_uri=args.access_rights_uri,
        source_uri=args.source_uri,
        documentation_uris=args.documentation_uris,
        theme_uris=args.theme_uris,
        spatial_uris=args.spatial_uris,
        language_uris=args.language_uris,
        keywords=args.keywords,
        frequency_uri=args.frequency_uri,
        record_id=args.record_id,
    )

    if args.output:
        manager.save_jsonld(args.output)
        return

    print(manager.generate_jsonld_text())


if __name__ == "__main__":
    main()
