from typing import Literal
from web_scraper.adapters.jobs.base_job_adapter import BaseJobAdapter
from urllib.parse import urlencode, urljoin
from yarl import URL


class HimalayasJobAdapter(BaseJobAdapter):
    base_url = "https://himalayas.app/jobs/"

    experience_map = {
        "entry_level": "entry-level",
        "mid_level": "mid-level",
        "senior": "senior",
        "manager": "manager",
        "director": "director",
        "executive": "executive",
    }

    location_map = {
        "us": "united-states",
        "uk": "united-kingdom",
        "germany": "germany",
        "canada": "canada",
        "india": "india",
    }

    commitment_type_map = {
        "full_time": "full-time",
        "part_time": "part-time",
        "contract": "contractor",
        "intern": "intern",
        "temporary": "temporary",
        "volunteer": "volunteer",
        "freelance": "other",
        "other": "other",
    }

    def construct_crawl_url(
        self,
        location: str | Literal["global"] = "global",
        experience: list[
            Literal[
                "entry_level", "mid_level", "senior", "manager", "director", "executive"
            ]
        ] = ["entry_level", "mid_level"],
        salary_range: dict[Literal["min", "max"], int] = {"min": 0, "max": 200000},
        commitment_types: list[
            Literal[
                "full_time",
                "part_time",
                "contract",
                "intern",
                "temporary",
                "volunteer",
                "freelance",
                "other",
            ]
        ] = ["full_time", "part_time"],
    ):
        crawl_url = URL(self.base_url)
        query_params = {"experience": "", "salary": "", "type": ""}

        if location == "global":
            crawl_url = crawl_url.joinpath("worldwide/")
        elif location in self.location_map:
            crawl_url = crawl_url.joinpath(
                f"countries/{self.location_map.get(location)}/",
            )

        for i, item in enumerate(experience):
            query_params["experience"] = (
                f"{query_params['experience']}{',' if i > 0 else ''}{self.experience_map.get(item, '')}"
            )

        query_params["salary"] = (
            f"{salary_range.get('min', '0')},{salary_range.get('max', '200000')}"
        )

        for item in commitment_types:
            query_params["type"] = (
                f"{query_params['type']}{',' if i > 0 else ''}{self.commitment_type_map.get(item, '')}"
            )

        craw_url = crawl_url.update_query(query_params)  # noqa: F841

        return str(crawl_url)

    def export_job_fields(self, output_path: str):
        return {}
