import argparse

import dlt
from dlt.sources.helpers.rest_client.paginators import JSONLinkPaginator
from dlt.sources.rest_api import rest_api_source
from dlt.sources.rest_api.typing import (
    IncrementalParamConfig,
    ResolveParamConfig,
    RESTAPIConfig,
)


def load_traffic(page_size: int, road_name: str) -> None:
    pipeline = dlt.pipeline(
        pipeline_name="road_traffic_dft",
        destination='duckdb',
        dataset_name="road_traffic_data",
    )

    params: dict[str, IncrementalParamConfig | ResolveParamConfig | object] = {
        "page[size]": page_size,
    }
    if road_name is not None:
        params["filter[road_name]"] = road_name

    config: RESTAPIConfig = {
        "client": {
            "base_url": "https://roadtraffic.dft.gov.uk/api/",
            "paginator": JSONLinkPaginator(next_url_path="next_page_url"),
        },
        "resource_defaults": {
            "endpoint": {
                "params": params,
            },
        },
        "resources": [
            "average-annual-daily-flow",
            "average-annual-daily-flow-by-direction",
            "count-points",
        ],
    }

    traffic_source = rest_api_source(config=config, name="road_traffic")

    load_info = pipeline.run(traffic_source)
    print(load_info)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--page_size",
        default=100,
        help="Number of items to be returned per page by the API.",
    )
    parser.add_argument(
        "--road_name",
        type=str,
        help="Load only results for this specific road.",
    )
    args = parser.parse_args()

    load_traffic(page_size=args.page_size, road_name=args.road_name)
