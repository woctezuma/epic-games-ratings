import os
from dataclasses import dataclass


@dataclass
class Config:
    graphql_subdomain: str = "graphql"
    country: str = "FR"
    locale: str = "en"
    category: str = "games/edition/base"
    num_games_per_query: int = 40
    save_every: int = 60
    request_delay: float = 0.5
    max_retries: int = 3
    retry_backoff_base: float = 2.0
    verbose: bool = True

    @classmethod
    def from_env(cls) -> "Config":
        return cls(
            graphql_subdomain=os.getenv("EGS_GRAPHQL_SUBDOMAIN", cls.graphql_subdomain),
            country=os.getenv("EGS_COUNTRY", cls.country),
            locale=os.getenv("EGS_LOCALE", cls.locale),
            category=os.getenv("EGS_CATEGORY", cls.category),
            num_games_per_query=int(os.getenv("EGS_NUM_GAMES_PER_QUERY", cls.num_games_per_query)),
            save_every=int(os.getenv("EGS_SAVE_EVERY", cls.save_every)),
            request_delay=float(os.getenv("EGS_REQUEST_DELAY", cls.request_delay)),
            max_retries=int(os.getenv("EGS_MAX_RETRIES", cls.max_retries)),
            retry_backoff_base=float(os.getenv("EGS_RETRY_BACKOFF_BASE", cls.retry_backoff_base)),
            verbose=os.getenv("EGS_VERBOSE", str(cls.verbose)).lower() in ("true", "1", "yes"),
        )


DEFAULT_CONFIG = Config.from_env()
