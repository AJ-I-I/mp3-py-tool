import base64
import os
import sys

def embed_mp3s(mp3_files, output_file="J.py"):
    with open(output_file, "w", encoding="utf-8") as out:
        out.write("# Auto-generated MP3 embed file\n\n")
        out.write("import base64\n\n")

        for mp3_path in mp3_files:
            var_name = os.path.splitext(os.path.basename(mp3_path))[0]
            with open(mp3_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode("ascii")
            
            out.write(f"# Embedded: {mp3_path}\n")
            out.write(f"{var_name} = base64.b64decode('''{encoded}''')\n\n")

        print(f"[+] Embedded {len(mp3_files)} MP3s into {output_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python embed_mp3s.py file1.mp3 file2.mp3 ...")
        sys.exit(1)
    
    embed_mp3s(sys.argv[1:])
