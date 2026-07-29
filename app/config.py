import os
import re
from pathlib import Path
from typing import Any, Optional

import yaml
from pydantic import BaseModel


class ServerConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000


class LoggingConfig(BaseModel):
    enabled: bool = True
    level: str = "INFO"
    path: str = "./logs"
    format: str = "json"


class ModelConfig(BaseModel):
    provider: str
    api_key: str
    base_url: str
    extra: dict[str, Any] = {}


class Config(BaseModel):
    server: ServerConfig = ServerConfig()
    models: dict[str, ModelConfig] = {}
    logging: LoggingConfig = LoggingConfig()


def substitute_env_vars(value: str) -> str:
    pattern = r'\$\{([^}]+)\}'
    
    def replacer(match):
        var_name = match.group(1)
        return os.environ.get(var_name, "")
    
    return re.sub(pattern, replacer, value)


def substitute_dict_env_vars(d: dict) -> dict:
    result = {}
    for key, value in d.items():
        if isinstance(value, str):
            result[key] = substitute_env_vars(value)
        elif isinstance(value, dict):
            result[key] = substitute_dict_env_vars(value)
        else:
            result[key] = value
    return result


_config: Optional[Config] = None


def load_config(config_path: Optional[str] = None) -> Config:
    global _config
    
    if config_path is None:
        config_path = os.environ.get("VLLM_PROXY_CONFIG", "config.yaml")
    
    path = Path(config_path)
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    with open(path, "r", encoding="utf-8") as f:
        raw_config = yaml.safe_load(f)
    
    raw_config = substitute_dict_env_vars(raw_config)
    
    models = {}
    for model_name, model_cfg in raw_config.get("models", {}).items():
        models[model_name] = ModelConfig(**model_cfg)
    
    _config = Config(
        server=ServerConfig(**raw_config.get("server", {})),
        models=models,
        logging=LoggingConfig(**raw_config.get("logging", {})),
    )
    
    return _config


def get_config() -> Config:
    global _config
    if _config is None:
        _config = load_config()
    return _config


def reload_config(config_path: Optional[str] = None) -> Config:
    global _config
    _config = None
    return load_config(config_path)