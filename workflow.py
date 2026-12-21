from dagflows.authoring import Workflow

wf = Workflow("exact-numbers")


@wf.node()
def emit(ctx):
    # A 64-bit id and an integer far past 64 bits.
    return {"id": 1234567890123456789, "big": 123456789012345678901234567890}


@wf.node(depends=[emit])
def echo(found: dict, ctx):
    ctx.log.info("read id %d", found["id"])
    return {"id": found["id"], "big": found["big"], "id_plus_one": found["id"] + 1}
