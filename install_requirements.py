import subprocess
import sys

def install(package):
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
    except subprocess.CalledProcessError:
        print(f"No se pudo instalar {package}")

if __name__ == "__main__":
    with open("requirements.txt", "r") as f:
        for line in f:
            package = line.strip()
            if package and not package.startswith("#"):
                install(package)