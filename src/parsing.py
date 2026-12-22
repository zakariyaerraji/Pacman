from pydantic import BaseModel, Field


class LevelConfiguration(BaseModel):
    width: Field(gt=0)
    height: Field(gt=0)


class ConfigurationValidation(BaseModel):
    highscore_filename: str
    level: list[LevelConfiguration]

    lives: int = Field(default=3, gt=0)
    pacgum: int = Field(default=42, gt=0)

    points_per_pacgum: int = Field(default=10, gt=0)
    points_per_super_pacgum: int = Field(default=50, gt=0)
    points_per_ghost: int = Field(default=200, gt=0)

    seed: int = Field(default=42, gt=0)
    level_max_time: int = Field(default=90, gt=0)