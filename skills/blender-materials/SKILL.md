---
name: blender-materials
description: "PBR procedural materials, shaders, glass, metals, and emission lighting setup in Blender via Python."
allowed-tools: Read Bash mcp__blender__execute_blender_code mcp__blender__get_scene_info mcp__blender__get_object_info mcp__blender__get_objects_summary mcp__blender__get_object_detail_summary mcp__blender__render_viewport_to_path mcp__blender__search_api_docs mcp__blender_official__execute_blender_code mcp__blender_official__get_objects_summary mcp__blender_official__get_object_detail_summary mcp__blender_official__render_viewport_to_path mcp__blender_official__search_api_docs
---

# Blender Materials Quick-Reference

## MCP Backend
- **Use When**: Material assignment, PBR setup, shader work, or look-dev.
- **Before First Call**: Read [../text-to-blender/references/mcp-backends.md](../text-to-blender/references/mcp-backends.md).
- **Tool Names**: Map client/legacy examples through the reference and agent-host guide.

## Principled BSDF
- **Only Shader**: Use Principled BSDF for clean glTF export and compatibility with other DCC tools.

## Metallic Switch
- **Rule**: Metallic is a switch, not a slider.
  - `0.0` for dielectrics (plastic, wood, glass, skin).
  - `1.0` for metals (steel, gold, copper).
  - Values between `0.2` and `0.8` are incorrect and produce "plasticky" renders.
  - **Exception**: Dark mirror lenses (sunglasses) use ~0.8 for strong reflection with slight tint.

## Decision Tree
```plaintext
What is it made of?
├── Raw metal
│   → Metallic=1.0, Base Color = F0 reflectance from physicallybased.info
│   → Roughness controls polish (0.05 mirror → 0.4 brushed → 0.7+ weathered)
│
├── Glass / clear / refractive
│   → Metallic=0, Transmission=1.0, IOR=1.5 (glass), Roughness=0.0
│   → Add Volume Absorption for thick tinted glass
│
├── Plastic / wood / stone (dielectric, opaque)
│   → Metallic=0, IOR=1.45 (plastic) or 1.5 (most others)
│   → Roughness per finish (0.15 glossy / 0.6 matte)
│   → Coat Weight 0.5+ for varnished/lacquered surfaces
│
├── Skin / wax / marble (subsurface scattering)
│   → Metallic=0, Subsurface Weight=1.0
│   → Subsurface Radius RGB tuned per material (skin: red scatters deepest)
│
├── Cloth / fabric (sheen)
│   → Metallic=0, Sheen Weight 0.2-0.5
│   → Roughness 0.6+, Sheen Roughness 0.5
│
└── Mirror / chrome (special metal)
    → Metallic=1.0, Roughness=0.02-0.05, near-white base
```

## Reference-Look Handoff
- **Use**: To match an original/reference image.
- **Process**: Chain-load `reference-look-calibration` to measure hue/saturation/value, object extent, glow/aura color, and before/after look metrics.

## Recipes

### `set_input` Helper
- **Purpose**: Required for Blender 5.x BSDF inputs that are flagged `enabled=False`.
- **Usage**: Use this helper for inputs that might be in the disabled state.

```python
def set_input(node, name, value):
    for inp in node.inputs:
        if inp.name == name:
            inp.default_value = value
            return True
    return False
```

### Recipe 1 — Brushed Steel
```python
import bpy
mat = bpy.data.materials.new('MAT-steel_brushed')
mat.use_nodes = True
bsdf = mat.node_tree.nodes['Principled BSDF']
bsdf.inputs['Base Color'].default_value = (0.56, 0.57, 0.58, 1.0)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.25
obj = bpy.data.objects['GEO-target']
if obj.data.materials:
    obj.data.materials[0] = mat
else:
    obj.data.materials.append(mat)
print(f"material:MAT-steel_brushed→{obj.name}")
```

### Recipe 2 — Polished Gold
```python
import bpy
mat = bpy.data.materials.new('MAT-gold_polished')
mat.use_nodes = True
bsdf = mat.node_tree.nodes['Principled BSDF']
bsdf.inputs['Base Color'].default_value = (1.022, 0.782, 0.344, 1.0)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.05
bpy.data.objects['GEO-target'].data.materials.append(mat)
print('material:gold_polished')
```

### Recipe 3 — Polished Copper
```python
import bpy
mat = bpy.data.materials.new('MAT-copper_polished')
mat.use_nodes = True
bsdf = mat.node_tree.nodes['Principled BSDF']
bsdf.inputs['Base Color'].default_value = (0.926, 0.721, 0.504, 1.0)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.05
bpy.data.objects['GEO-target'].data.materials.append(mat)
print('material:copper_polished')
```

### Recipe 4 — Clear Glass
```python
import bpy
mat = bpy.data.materials.new('MAT-glass_clear')
mat.use_nodes = True
bsdf = mat.node_tree.nodes['Principled BSDF']
bsdf.inputs['Metal

> For complete details and examples, read `references/full_reference.md`.

