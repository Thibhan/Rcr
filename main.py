import sys

def main():

    if len(sys.argv) < 5:
        print("Usage : python program.py -p MODE -f FILE [-a ARG]")
        sys.exit(1)

    try:
        mode_index = sys.argv.index("-p") + 1
        file_index = sys.argv.index("-f") + 1
        mode = sys.argv[mode_index]
        file = sys.argv[file_index]

        if "-a" in sys.argv:
            arg_index = sys.argv.index("-a") + 1
            arg = sys.argv[arg_index]
        else:
            arg = None

        #if mode=="SE-CO":



        #if mode=="SE-ST":


        if mode.startswith("DC-") or mode.startswith("DS-"):
            print("Erreur : L'option -a est requise pour ce mode.")
            sys.exit(1)

        #if mode=="DC-CO":

        #if mode=="DC-ST":

        #if mode=="DS-CO":

        #if mode=="DS-ST":

    except (ValueError, IndexError):
        print("Erreur : Syntaxe des arguments invalide.")
        sys.exit(1)


if __name__ == "__main__":
    main()