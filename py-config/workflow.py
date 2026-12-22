from dagflows.authoring import Workflow

wf = Workflow("config-numbers")


# A node's config reaches only that node, as ctx.config.
@wf.node(
    config={
        "channel_id": 1234567890123456789,
        "ratio": 5.0,
        "huge": 10**30,
        "tiny": 1e-7,
        "nested": {"ids": [9007199254740993]},
    }
)
def echo_config_py(ctx):
    config = dict(ctx.config)
    types = {key: type(value).__name__ for key, value in config.items()}

    ctx.log.info("config %r", config)

    return {"config": config, "types": types}
