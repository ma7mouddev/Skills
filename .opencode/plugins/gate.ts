import { spawnSync } from "node:child_process"
import path from "node:path"

export const Gate = async ({ directory }: { directory: string }) => ({
  "tool.execute.before": async (input: any, output: any) => {
    const r = spawnSync("python", [path.join(directory, ".gate", "gate.py"), "hook"], {
      input: JSON.stringify({ tool_name: input.tool, tool_input: output.args }),
      encoding: "utf8",
    })
    if (r.status !== 0) throw new Error((r.stderr || r.stdout || "GATE BLOCK: gate unavailable").trim())
  },
})
