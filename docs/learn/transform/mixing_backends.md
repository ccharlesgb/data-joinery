# Mixing Backends

A transformation can take a DataFrame from one backend and return a DataFrame in another.
The example moves records from Polars to Spark and back. The `Record` model declares
`record_id` as `UInt32` in Polars and `LongType` in Spark. On the way back,
the `ProjectCast(Record)` return contract casts `record_id` to Polars `UInt32` again.

In `spark_to_polars`, `records.toArrow()` collects the entire Spark result into driver memory
before Polars calls `.lazy()`. If you only need an aggregate, compute it in Spark first so
that only the aggregate needs to fit in driver memory.

``` python
--8<-- "docs_src/learn/transform/mixing_backends/mixing_backends.py"
```

:fontawesome-solid-code: Outputs:

``` text
--8<-- "docs_src/learn/transform/mixing_backends/mixing_backends_stdout.log"
```
