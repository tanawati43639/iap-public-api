from functools import lru_cache

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    key_vault_name: str = "kv-temporal-01"
    api_id_secret_name: str = "apikey-iap-iam-usr"
    api_key_secret_name: str = "apisecret-iap-iam-pass"

    api_id: str = ""
    api_key: str = ""

    # MS Graph / Azure AD
    azure_tenant_id: str = "eeb63b70-b62b-41f4-bbf2-c3544a35fd5c"
    azure_client_id: str = ""
    azure_client_secret_name: str = "apisecret-iap-app-reg"
    azure_client_secret: str = ""
    graph_app_object_id: str = "de84a0e7-0ec4-4205-9abf-155082fde1ca"
    app_code: str = Field(default="", validation_alias="APP_CODE")

    class Config:
        env_prefix = "IAP_"
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    return Settings()


def load_secrets_from_key_vault(settings: Settings) -> None:
    vault_url = f"https://{settings.key_vault_name}.vault.azure.net"
    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)

    settings.api_id = client.get_secret(settings.api_id_secret_name).value
    settings.api_key = client.get_secret(settings.api_key_secret_name).value
    settings.azure_client_secret = client.get_secret(settings.azure_client_secret_name).value
