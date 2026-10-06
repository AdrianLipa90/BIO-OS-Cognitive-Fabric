# Local component projections

This directory is intentionally not a vendored source tree.

Run:

```bash
python runtime/bootstrap/link_components.py --workspace-root /path/to/parent/of/component/checkouts
```

Generated symlinks are local conveniences. `STACK_MANIFEST.json` remains authoritative.
