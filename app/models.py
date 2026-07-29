from dataclasses import dataclass
from typing import Optional

from app.config import Config, ModelConfig, get_config


@dataclass
class RegisteredModel:
    name: str
    provider: str
    api_key: str
    base_url: str
    extra: dict


class ModelRegistry:
    def __init__(self):
        self._models: dict[str, RegisteredModel] = {}
        self._load_from_config()
    
    def _load_from_config(self) -> None:
        config = get_config()
        for name, cfg in config.models.items():
            self._models[name] = RegisteredModel(
                name=name,
                provider=cfg.provider,
                api_key=cfg.api_key,
                base_url=cfg.base_url,
                extra=cfg.extra,
            )
    
    def get_model(self, model_name: str) -> Optional[RegisteredModel]:
        return self._models.get(model_name)
    
    def list_models(self) -> list[RegisteredModel]:
        return list(self._models.values())
    
    def model_exists(self, model_name: str) -> bool:
        return model_name in self._models
    
    def reload(self) -> None:
        from app.config import reload_config
        reload_config()
        self._models.clear()
        self._load_from_config()


_registry: Optional[ModelRegistry] = None


def get_registry() -> ModelRegistry:
    global _registry
    if _registry is None:
        _registry = ModelRegistry()
    return _registry