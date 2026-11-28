# Pipelines

Pipelines allow you to chain together multiple transformations. The pipeline will validate
that the output of each transformation is compatible with the input of the next one.
After running a pipeline, see [Inspecting Pipeline Runs](inspecting_pipeline_runs.md)
to read a step's result. See [Side effects](side_effects.md) to mark steps that
a pipeline can skip during a run.

## Defining a pipeline

Once you've defined your transformations and their input and output schemas, create a pipeline
with `Pipeline()`. Call `add_step()` for each transformation. Use the returned steps in
`connect(upstream, downstream)` to pass the output of one step to the next. The pipeline checks
that their contracts are compatible when you connect them. Call `run()` to execute the pipeline.

=== "Polars"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_happy_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_happy_polars_stdout.log"
    ```

=== "PySpark"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_happy_spark.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_happy_spark_stdout.log"
    ```

??? Info "Reusing a transformation"

    Each step needs a unique name within the pipeline. By default, `add_step()` uses the
    function name. To use the same transformation again, add another step and give it a
    different name, for example `second_read = order_metrics.add_step(read_data, name="second_read")`.
    You can then connect each step separately.

??? Info "Connecting steps"

    You can also connect steps with `upstream >> downstream` or `downstream << upstream`.
    For multiple steps, use `upstream >> [first, second]` to send one result to both steps,
    or `[first, second] >> downstream` to provide two inputs to one step. Use
    `connect_many([first, second], downstream)` for the method form, or
    `connect(..., param="input_name")` when a match is ambiguous.

    Each grouped call or shift applies its connections only if all of them succeed.
    In a chain of shifts, each shift applies its own group of connections.

## Validating the pipeline

The pipeline will validate itself as you connect transformations. If there is a schema or type
incompatibility then you will see a `PipelineConnectionError`. An example of this is shown below:

=== "Polars"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_mismatch_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_mismatch_polars_stdout.log"
    ```

=== "PySpark"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_mismatch_spark.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_mismatch_spark_stdout.log"
    ```

??? question "Why won’t these steps connect if their columns match?"

    Suppose the reader and writer each define a model for the same order columns:

    ``` python
    class Order(JoineryModel):
        order_id: Column[int]
        total: Column[float]

    class WriterOrder(JoineryModel):
        order_id: Column[int]
        total: Column[float]
    ```

    If the reader returns `Strict(Order)` and the writer expects `Strict(WriterOrder)`,
    `connect()` raises `PipelineConnectionError`. The columns match, but the contracts use
    different model classes. Import `Order` in the writer and change its input contract
    to `Strict(Order)` so both steps use the same class.

The pipeline will also fail to run if you have left a transformation 'dangling', meaning that it
is missing a connection for one of it's upstream dependencies:

=== "Polars"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_dangling_transformation_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_dangling_transformation_polars_stdout.log"
    ```

=== "PySpark"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_dangling_transformation_spark.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_dangling_transformation_spark_stdout.log"
    ```

## Detecting cycles

The pipeline will automatically detect cycles as you build it to ensure that the end result is
runnable. The below example shows how the error is raised as you are connecting transformations:

=== "Polars"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_cycle_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_cycle_polars_stdout.log"
    ```

=== "PySpark"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_cycle_spark.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_cycle_spark_stdout.log"
    ```

## Instance inputs/outputs

Pipeline steps can link transformations that accept and produce instance values. This allows you to pass around
typed objects such as machine learning models, pandas DataFrames or any general Python object
between steps in the pipeline. For instance contracts, the pipeline only validates that the runtime class is
compatible between the input and output; it does not perform schema coercion.

This PySpark example reads data, engineers features, and trains an ML model.
The trained model is passed as an instance value:

``` python
--8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_output_spark.py"
```

:fontawesome-solid-code: Outputs:

``` md
--8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_output_spark_stdout.log"
```

Generic type annotations such as `list[str]` are not supported for instance
values. Instance contracts validate runtime classes and do not inspect the contents of
generic containers. An unsupported annotation fails when the transform is defined:

``` python
--8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_output_generic_type_failure.py"
```

:fontawesome-solid-code: Outputs:

``` md
--8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_output_generic_type_failure_stdout.log"
```

Wrap structured values in a named class when their internal types are important to the
pipeline contract. In this example, `CollectedStats` gives each of the two counts a name.

=== "Polars"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_good_practice_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_good_practice_polars_stdout.log"
    ```

=== "PySpark"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_good_practice_spark.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_connect_instance_good_practice_spark_stdout.log"
    ```

!!! warning "Don't crash your driver node!"

    Instance values are held in the process running the pipeline. In PySpark, collecting
    a large DataFrame into an instance value uses driver memory.

## Mixing backends

A pipeline can connect transformations that use different DataFrame backends.
This example aggregates customer activity in Spark, collects the results into Polars,
and trains a model with scikit-learn. The aggregated results must fit in driver memory.
See [Mixing Backends](../transform/mixing_backends.md) for more about converting
DataFrames between backends.

``` python
--8<-- "docs_src/learn/pipelines/index/pipeline_mixing_backends.py"
```

:fontawesome-solid-code: Outputs:

``` text
--8<-- "docs_src/learn/pipelines/index/pipeline_mixing_backends_stdout.log"
```

## Visualizing data flow

You can visualize a pipeline to see how data flows from one step to another. Install
`data-joinery[vis]`, then call
[`pipeline.visualize()`][data_joinery.Pipeline.visualize] to open a Matplotlib figure to show a diagram of the pipeline.

[Context dependencies](context.md) appear as rounded grey inputs labelled with their dependency
type. In this example, **read orders** uses `order_date` (`OrderDate · Ctx`) to select the orders for
the report.

![Read orders has a grey order_date input. Read orders and read customers feed join orders, which feeds print orders.](../../images/pipeline-data-flow.svg)

Open the [full-size figure](../../images/pipeline-data-flow.svg) to inspect each input and output.

??? example "Pipeline used in the figure"

    ``` python
    --8<-- "docs_src/learn/pipelines/index/pipeline_visualisation_polars.py"
    ```

    :fontawesome-solid-code: Outputs:

    ``` text
    --8<-- "docs_src/learn/pipelines/index/pipeline_visualisation_polars_stdout.log"
    ```

Pass `show=False` to `visualize()` to get the Matplotlib figure without opening a window.
Use the returned figure's `savefig()` method to save a PNG or SVG. SVG works well for
large pipelines because you can zoom in without losing detail.
