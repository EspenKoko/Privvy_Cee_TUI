from __future__ import annotations

from typing import Any, TypeVar

from pydantic import BaseModel as PydanticBaseModel

try:
    from pydantic import ConfigDict
except ImportError:
    ConfigDict = dict

PYDANTIC_V2 = hasattr(PydanticBaseModel, "model_validate")
ModelT = TypeVar("ModelT", bound="CompatBaseModel")


class CompatBaseModel(PydanticBaseModel):
    if PYDANTIC_V2:
        model_config = ConfigDict()
    else:
        class Config:
            pass

    @classmethod
    def model_validate(cls: type[ModelT], value: Any) -> ModelT:
        validator = getattr(super(), "model_validate", None)
        if validator is not None:
            return validator(value)
        return cls.parse_obj(value)

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        dumper = getattr(super(), "model_dump", None)
        if dumper is not None:
            return dumper(**kwargs)
        kwargs.pop("mode", None)
        return self.dict(**kwargs)


class IgnoreExtraModel(CompatBaseModel):
    if PYDANTIC_V2:
        model_config = ConfigDict(extra="ignore")
    else:
        class Config(CompatBaseModel.Config):
            extra = "ignore"


class PopulateByNameModel(CompatBaseModel):
    if PYDANTIC_V2:
        model_config = ConfigDict(populate_by_name=True)
    else:
        class Config(CompatBaseModel.Config):
            allow_population_by_field_name = True


class IgnoreExtraPopulateByNameModel(IgnoreExtraModel):
    if PYDANTIC_V2:
        model_config = ConfigDict(extra="ignore", populate_by_name=True)
    else:
        class Config(IgnoreExtraModel.Config):
            allow_population_by_field_name = True
