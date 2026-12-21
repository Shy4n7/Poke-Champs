import sys

from PokemonVGC import RESET, YELLOW, run_simulator

if __name__ == '__main__':
    try:
        run_simulator()
    except KeyboardInterrupt:
        print(f"\n{YELLOW}[Exit] Emergency office exit activated. Goodbye!{RESET}")
        sys.exit(0)
