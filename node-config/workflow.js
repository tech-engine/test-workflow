import { Workflow } from "@dagflows/sdk/authoring";

export const wf = new Workflow();

// A node's config reaches only that node, as ctx.config. An integer past
// Number.MAX_SAFE_INTEGER is written as a bigint and read back as one.
export const echoConfig = wf.node(
  function echoConfig({ ctx }) {
    const config = { ...ctx.config };
    const types = Object.fromEntries(
      Object.entries(config).map(([key, value]) => [key, typeof value]),
    );

    ctx.log.info(`config types ${JSON.stringify(types)}`);

    return { config, types };
  },
  {
    key: "echo_config_node",
    config: {
      channel_id: 1234567890123456789n,
      small: 2n,
      ratio: 0.5,
      nested: { ids: [9007199254740993n] },
    },
  },
);
