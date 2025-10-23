import trimesh
import sys

def convert_stl_to_gltf(stl_path, gltf_path):
    """
    Convert an STL file to GLTF format.
    
    Args:
        stl_path: Path to input STL file
        gltf_path: Path to output GLTF file
    """
    try:
        # Load the STL file
        print(f"Loading STL file: {stl_path}")
        mesh = trimesh.load_mesh(stl_path)
        
        # Export as GLTF
        print(f"Converting to GLTF format...")
        mesh.export(gltf_path)
        
        print(f"Successfully converted to: {gltf_path}")
        return True
        
    except FileNotFoundError:
        print(f"Error: File '{stl_path}' not found.")
        return False
    except Exception as e:
        print(f"Error during conversion: {str(e)}")
        return False

if __name__ == "__main__":
    # Example usage
    if len(sys.argv) == 3:
        # Use command line arguments
        stl_file = sys.argv[1]
        gltf_file = sys.argv[2]
    else:
        # Use default paths in the stl and gltf folders
        stl_file = "./stl/stltest.stl"
        gltf_file = "./gltf/output.gltf"
    
    convert_stl_to_gltf(stl_file, gltf_file)