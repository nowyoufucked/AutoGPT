from backend.integrations.providers import ProviderName
from backend.util.settings import Config

app_config = Config()


# TODO: add test to assert this matches the actual API route
def webhook_ingress_url(provider_name: ProviderName, webhook_id: str) -> str:
    base_url = app_config.platform_base_url.rstrip("/")
    return (
        f"{base_url}/api/integrations/{provider_name.value}"
        f"/webhooks/{webhook_id}/ingress"
    )
