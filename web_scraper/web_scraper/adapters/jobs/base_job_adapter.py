from typing import Literal


class BaseJobAdapter:
    base_url = ""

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
    ) -> str:
        return self.base_url

    def export_job_fields(self, output_path: str):
        return {}
