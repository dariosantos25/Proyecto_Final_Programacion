import subprocess
import sys

def main():
    #Ruta del archivo Streamlit a ejecutar
    streamlit_file = "Menu.py"
    #Comando: streamlit run Menu.py
    subprocess.run([sys.executable,"-m","streamlit","run",streamlit_file])
if __name__ == '__main__':
    main()
