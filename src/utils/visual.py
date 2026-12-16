import trimesh

#########
# Mesh
#########


def as_mesh(scene_or_mesh):
    """Bake each scene node into a separate mesh, including shared instances."""
    if isinstance(scene_or_mesh, trimesh.Trimesh):
        return scene_or_mesh
    if not isinstance(scene_or_mesh, trimesh.Scene):
        raise TypeError("Expected a Trimesh or Scene")
    # dump() uses the full node-to-world transform and leaves the source intact.
    parts = [
        trimesh.Trimesh(vertices=part.vertices, faces=part.faces, process=False)
        for part in scene_or_mesh.dump()
    ]
    return trimesh.util.concatenate(parts) if parts else None
