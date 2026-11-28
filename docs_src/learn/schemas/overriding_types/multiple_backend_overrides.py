from typing import Annotated

import polars as pl
from pyspark.sql.types import ShortType, StructType

from data_joinery import Column, JoineryModel, Schema


class Score(JoineryModel):
    """Points scored by a team in a game."""

    points: Column[Annotated[int, pl.Int16, ShortType()]]


schema = Schema(Score)
print("Polars:", schema.native_schema(pl.Schema))
print("PySpark:", schema.native_schema(StructType).simpleString())
