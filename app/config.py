from functools import lru_cache

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    key_vault_name: str = "kv-temporal-01"
    api_id_secret_name: str = "apikey-iap-iam-usr"
    api_key_secret_name: str = "apisecret-iap-iam-pass"

    api_id: str = ""
    api_key: str = ""

    class Config:
        env_prefix = "IAP_"


@lru_cache
def get_settings() -> Settings:
    return Settings()


def load_secrets_from_key_vault(settings: Settings) -> None:
    vault_url = f"https://{settings.key_vault_name}.vault.azure.net"
    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)

    settings.api_id = client.get_secret(settings.api_id_secret_name).value
    settings.api_key = client.get_secret(settings.api_key_secret_name).value
