from backend.integrations.providers import ProviderName
from backend.integrations.webhooks import utils


def test_webhook_ingress_url_uses_expected_route_format(monkeypatch):
    monkeypatch.setattr(utils.app_config, "platform_base_url", "https://platform.example")

    url = utils.webhook_ingress_url(ProviderName.GITHUB, "hook-123")

    assert url == "https://platform.example/api/integrations/github/webhooks/hook-123/ingress"


def test_webhook_ingress_url_strips_trailing_slash_from_base_url(monkeypatch):
    monkeypatch.setattr(utils.app_config, "platform_base_url", "https://platform.example/")

    url = utils.webhook_ingress_url(ProviderName.GITHUB, "hook-123")

    assert url == "https://platform.example/api/integrations/github/webhooks/hook-123/ingress"
