"""
render_map_route.py - Headless Blender Parchment Map & Animated Route Engine
Gece Lore YouTube Production - 0 Token / Local RTX 4070 OptiX Renderer

Creates a cinematic, tilted parchment map animation with a glowing golden/red route line
drawing between two points.

Usage:
  blender.exe -b -P render_map_route.py -- --map "world_map.jpg" --output "map_flight.mp4" --duration 6 --fps 30
"""

import sys
import os
import argparse
import bpy
import math

def parse_args():
    if "--" in sys.argv:
        args_idx = sys.argv.index("--") + 1
        script_args = sys.argv[args_idx:]
    else:
        script_args = []
    
    parser = argparse.ArgumentParser(description="Headless Map & Route Flight Renderer")
    parser.add_argument("--map", required=True, help="Path to parchment map image")
    parser.add_argument("--output", required=True, help="Path to output video file (.mp4)")
    parser.add_argument("--duration", type=int, default=6, help="Duration in seconds (default: 6)")
    parser.add_argument("--fps", type=int, default=30, help="FPS (default: 30)")
    parser.add_argument("--route-color", choices=["gold", "red", "cyan"], default="gold", help="Glowing route line color")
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

def create_map_scene(map_path, output_path, duration, fps, route_color):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    scene.render.engine = 'CYCLES'
    setup_optix(scene)
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.fps = fps
    total_frames = duration * fps
    scene.frame_start = 1
    scene.frame_end = total_frames

    scene.render.image_settings.file_format = 'FFMPEG'
    scene.render.ffmpeg.format = 'MPEG4'
    scene.render.ffmpeg.codec = 'H264'
    scene.render.ffmpeg.constant_rate_factor = 'HIGH'
    scene.render.filepath = os.path.abspath(output_path)

    # Map plane
    img = bpy.data.images.load(os.path.abspath(map_path))
    aspect = img.size[0] / max(1, img.size[1])
    width = 20.0
    height = width / aspect

    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, 0, 0))
    plane = bpy.context.active_object
    plane.name = "ParchmentMap"
    plane.scale = (width, height, 1.0)

    # Material
    mat = bpy.data.materials.new("MapMat")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    links = mat.node_tree.links
    nodes.clear()

    out_n = nodes.new('ShaderNodeOutputMaterial')
    emit_n = nodes.new('ShaderNodeEmission')
    tex_n = nodes.new('ShaderNodeTexImage')
    tex_n.image = img
    links.new(tex_n.outputs['Color'], emit_n.inputs['Color'])
    emit_n.inputs['Strength'].default_value = 0.9
    links.new(emit_n.outputs['Emission'], out_n.inputs['Surface'])
    plane.data.materials.append(mat)

    # Animated Curve Route
    curve_data = bpy.data.curves.new('RouteCurve', type='CURVE')
    curve_data.dimensions = '3D'
    curve_data.bevel_depth = 0.08
    curve_data.bevel_resolution = 4

    spline = curve_data.splines.new('BEZIER')
    spline.bezier_points.add(1)
    # Start Point -> End Point
    spline.bezier_points[0].co = (-width * 0.25, -height * 0.15, 0.05)
    spline.bezier_points[1].co = (width * 0.20, height * 0.15, 0.05)
    spline.bezier_points[0].handle_right = (-width * 0.05, -height * 0.10, 0.05)
    spline.bezier_points[1].handle_left = (width * 0.05, height * 0.10, 0.05)

    curve_obj = bpy.data.objects.new('RouteLine', curve_data)
    scene.collection.objects.link(curve_obj)

    # Glowing Route Material
    c_mat = bpy.data.materials.new("GlowMat")
    c_mat.use_nodes = True
    c_nodes = c_mat.node_tree.nodes
    c_nodes.clear()
    c_out = c_nodes.new('ShaderNodeOutputMaterial')
    c_emit = c_nodes.new('ShaderNodeEmission')
    
    # Colors
    color_map = {
        "gold": (0.77, 0.63, 0.35, 1.0),
        "red": (0.85, 0.12, 0.12, 1.0),
        "cyan": (0.0, 0.90, 1.0, 1.0)
    }
    c_emit.inputs['Color'].default_value = color_map.get(route_color, (0.77, 0.63, 0.35, 1.0))
    c_emit.inputs['Strength'].default_value = 4.0
    c_mat.node_tree.links.new(c_emit.outputs['Emission'], c_out.inputs['Surface'])
    curve_obj.data.materials.append(c_mat)

    # Animate Route Drawing (bevel_factor_end)
    curve_data.bevel_factor_end = 0.0
    curve_data.keyframe_insert(data_path="bevel_factor_end", frame=int(total_frames * 0.15))
    curve_data.bevel_factor_end = 1.0
    curve_data.keyframe_insert(data_path="bevel_factor_end", frame=int(total_frames * 0.85))

    # Camera with Cinematic Tilt (LEMmiNO Style)
    cam_data = bpy.data.cameras.new("MapCam")
    cam_data.lens = 35.0
    cam_obj = bpy.data.objects.new("MapCam", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj

    # Camera starts focused on point A with 45 degree tilt
    start_cam_x, start_cam_y, start_cam_z = -width * 0.20, -height * 0.25, 6.5
    end_cam_x, end_cam_y, end_cam_z = width * 0.15, height * 0.05, 5.5

    cam_obj.rotation_euler = (math.radians(35), 0, math.radians(-15))

    scene.frame_set(1)
    cam_obj.location = (start_cam_x, start_cam_y, start_cam_z)
    cam_obj.keyframe_insert(data_path="location", frame=1)

    scene.frame_set(total_frames)
    cam_obj.location = (end_cam_x, end_cam_y, end_cam_z)
    cam_obj.keyframe_insert(data_path="location", frame=total_frames)

    # Bezier easing
    if cam_obj.animation_data and cam_obj.animation_data.action:
        for fc in cam_obj.animation_data.action.fcurves:
            for kfp in fc.keyframe_points:
                kfp.interpolation = 'BEZIER'
                kfp.easing = 'EASE_IN_OUT'

    print(f"[MAP RENDER] Rendering route flight animation to {output_path}...")
    bpy.ops.render.render(animation=True)
    print(f"[MAP RENDER] Complete: {output_path}")

if __name__ == "__main__":
    args = parse_args()
    create_map_scene(args.map, args.output, args.duration, args.fps, args.route_color)
