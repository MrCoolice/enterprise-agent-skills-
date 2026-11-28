"""
render_parallax.py - Headless Blender 2.5D Camera Parallax Engine
Gece Lore YouTube Channel - 0 Token / Local RTX 4070 OptiX Renderer

Usage:
  blender.exe -b -P render_parallax.py -- --image "input.jpg" --output "output.mp4" --duration 8 --fps 30 --depth 0.8 --motion push-in
"""

import sys
import os
import argparse
import bpy

def parse_args():
    # Everything after '--' is for our script
    if "--" in sys.argv:
        args_idx = sys.argv.index("--") + 1
        script_args = sys.argv[args_idx:]
    else:
        script_args = []
    
    parser = argparse.ArgumentParser(description="Headless 2.5D Parallax Renderer")
    parser.add_argument("--image", required=True, help="Path to input 2D image")
    parser.add_argument("--output", required=True, help="Path to output video file (.mp4)")
    parser.add_argument("--duration", type=int, default=8, help="Duration in seconds (default: 8)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--motion", choices=["push-in", "pull-out", "pan-left", "pan-right", "drift-up"], default="push-in", help="Camera motion type")
    parser.add_argument("--res-x", type=int, default=1920, help="Resolution X (default: 1920)")
    parser.add_argument("--res-y", type=int, default=1080, help="Resolution Y (default: 1080)")
    return parser.parse_args(script_args)

def setup_optix(scene):
    cycles = scene.cycles
    cycles.device = 'GPU'
    prefs = bpy.context.preferences.addons.get('cycles')
    if prefs:
        cprefs = prefs.preferences
        cprefs.compute_device_type = 'OPTIX'
        cprefs.get_devices()
        for device in cprefs.devices:
            if device.type == 'OPTIX':
                device.use = True
                print(f"[OPTIX] Enabled GPU: {device.name}")

def create_parallax_scene(image_path, output_path, duration, fps, motion, res_x, res_y):
    # Clear default scene
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    # Render settings
    scene.render.engine = 'CYCLES'
    setup_optix(scene)
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.fps = fps
    total_frames = duration * fps
    scene.frame_start = 1
    scene.frame_end = total_frames

    # Video output settings
    scene.render.image_settings.file_format = 'FFMPEG'
    scene.render.ffmpeg.format = 'MPEG4'
    scene.render.ffmpeg.codec = 'H264'
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'
    scene.render.ffmpeg.ffmpeg_preset = 'REALTIME'
    scene.render.filepath = os.path.abspath(output_path)

    # World lighting
    world = bpy.data.worlds.new("DarkWorld")
    scene.world = world
    world.use_nodes = True
    bg_node = world.node_tree.nodes.get("Background")
    if bg_node:
        bg_node.inputs[0].default_value = (0.01, 0.01, 0.01, 1.0)
        bg_node.inputs[1].default_value = 0.5

    # Load Image
    img = bpy.data.images.load(os.path.abspath(image_path))
    aspect = img.size[0] / max(1, img.size[1])

    # Create Plane for Image
    plane_width = 16.0
    plane_height = plane_width / aspect
    bpy.ops.mesh.primitive_plane_add(size=1.0, enter_editmode=False, align='WORLD', location=(0, 0, 0))
    plane = bpy.context.active_object
    plane.name = "ArtPlane"
    plane.scale = (plane_width, plane_height, 1.0)

    # Material
    mat = bpy.data.materials.new(name="ArtMaterial")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()

    output_node = nodes.new(type='ShaderNodeOutputMaterial')
    emission_node = nodes.new(type='ShaderNodeEmission')
    tex_node = nodes.new(type='ShaderNodeTexImage')
    tex_node.image = img

    links.new(tex_node.outputs['Color'], emission_node.inputs['Color'])
    emission_node.inputs['Strength'].default_value = 1.0
    links.new(emission_node.outputs['Emission'], output_node.inputs['Surface'])
    plane.data.materials.append(mat)

    # Camera Setup
    cam_data = bpy.data.cameras.new("ParallaxCam")
    cam_data.lens = 50.0
    cam_data.sensor_width = 36.0
    cam_obj = bpy.data.objects.new("ParallaxCam", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    # Calculate base camera distance to fit plane exactly
    # FOV calculation
    import math
    fov = 2 * math.atan((cam_data.sensor_width / 2) / cam_data.lens)
    base_dist = (plane_width / 2) / math.tan(fov / 2)

    # Camera Animation
    cam_obj.location = (0, 0, base_dist)
    cam_obj.rotation_euler = (0, 0, 0)

    start_loc = list(cam_obj.location)
    end_loc = list(cam_obj.location)

    if motion == "push-in":
        start_loc[2] = base_dist * 1.15
        end_loc[2] = base_dist * 0.85
    elif motion == "pull-out":
        start_loc[2] = base_dist * 0.85
        end_loc[2] = base_dist * 1.15
    elif motion == "pan-left":
        start_loc[0] = plane_width * 0.08
        end_loc[0] = -plane_width * 0.08
    elif motion == "pan-right":
        start_loc[0] = -plane_width * 0.08
        end_loc[0] = plane_width * 0.08
    elif motion == "drift-up":
        start_loc[1] = -plane_height * 0.06
        end_loc[1] = plane_height * 0.06

    # Insert Keyframes
    scene.frame_set(1)
    cam_obj.location = tuple(start_loc)
    cam_obj.keyframe_insert(data_path="location", frame=1)

    scene.frame_set(total_frames)
    cam_obj.location = tuple(end_loc)
    cam_obj.keyframe_insert(data_path="location", frame=total_frames)

    # Set Smooth Bezier Easing
    if cam_obj.animation_data and cam_obj.animation_data.action:
        for fcurve in cam_obj.animation_data.action.fcurves:
            for kfp in fcurve.keyframe_points:
                kfp.interpolation = 'BEZIER'
                kfp.easing = 'EASE_IN_OUT'

    print(f"[RENDER] Starting render: {output_path} ({duration}s @ {fps}fps, motion={motion})")
    bpy.ops.render.render(animation=True)
    print(f"[RENDER] Complete: {output_path}")

if __name__ == "__main__":
    args = parse_args()
    create_parallax_scene(
        image_path=args.image,
        output_path=args.output,
        duration=args.duration,
        fps=args.fps,
        motion=args.motion,
        res_x=args.res_x,
        res_y=args.res_y
    )
